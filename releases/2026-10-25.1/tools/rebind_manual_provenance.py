"""Retain unchanged rendered editions with an explicit reference-only amendment.

Original BUILD/review/export/page bytes are never rewritten. Source text,
converter, physical/device code and every rendered asset must still match.
The frozen formatter is dry-run with its write intercepted, proving each
prepared input still equals the one actually converted. A changed edition
must be exported and reviewed normally.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import re
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location('manual_library_rebind',ROOT/'tools/build_manual_library.py')
library=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(library)
GENERATORS={'tools/manual_content.py','tools/build_docs.py','tools/build_more_examples.py'}


def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def record_digest(record):
    return hashlib.sha256(json.dumps(record,sort_keys=True,ensure_ascii=False).encode()).hexdigest()


def reference_only(path,record):
    if path in GENERATORS or path=='manuals/CATALOGUE.json':return True
    return path not in record['sources'] and Path(path).suffix.lower() in ('.html','.md','.json')


def check(record,language,records):
    identity=record['id']+'_'+language.upper()
    folder=ROOT/'evidence/manual-library/editions'/identity
    build_path=folder/'BUILD.json';build=json.loads(build_path.read_text())
    assert build['id']==record['id'] and build['kind']==record['kind'] and build['language']==language
    assert set(build['formats'])==set(library.FORMATS)
    source=ROOT/record['source_'+language]
    source_sha=digest(source)
    assert source_sha==record['source_hashes'][language]==build['inputs'][str(source.relative_to(ROOT))], 'Manuscript changed'
    assert source.read_text().splitlines()[0]=='# '+record['title_'+language], 'Title identity changed'
    assert build['inputs']['tools/build_manual_library.py']==digest(ROOT/'tools/build_manual_library.py'),'Converter changed'
    changes={}
    for name,before in build['inputs'].items():
        after=digest(ROOT/name)
        if before!=after:
            assert reference_only(name,record),'Rendering/device/source input changed: '+name
            changes[name]={'before':before,'current':after,'scope':'reference/source-generator only; exact prepared input unchanged'}
    assert len(build['outputs'])==5
    for name,item in build['outputs'].items():assert digest(ROOT/name)==item['sha256'],'Export changed: '+name
    for kind,rendered in build['rendered'].items():
        assert rendered['pages']==len(rendered['images'])
        for name,value in rendered['images'].items():assert digest(ROOT/name)==value,'Page image changed'
    prepared={}
    for kind in library.FORMATS:
        target=folder/f'prepared-{kind}.md';captured=[]
        def intercept(path,text,*args,**kwargs):
            assert path==target,'Unexpected formatter write: '+str(path)
            captured.append(text);return len(text)
        with patch.object(Path,'write_text',intercept),patch.object(library,'run',side_effect=RuntimeError('A new rendered asset requires a real export')):
            library.prepare(source,source.read_text(),kind,records,folder,{})
        assert len(captured)==1
        text=captured[0]
        if kind!='md':text=re.sub(r'\A# [^\n]*\n\s*','',text,count=1)
        assert text==target.read_text(),'Prepared '+kind+' input changed'
        prepared[kind]=digest(target)
    return {'schema':1,'status':'PASS','scope':'retained original rendering; reference provenance revalidated, no rebuild asserted',
            'id':record['id'],'language':language,'original_build_sha256':digest(build_path),
            'current_record_sha256':record_digest(record),'source_sha256':source_sha,
            'reference_input_changes':changes,'prepared_sha256':prepared,
            'verifier_sha256':digest(__file__),'outputs_unchanged':True,'rendered_pages_unchanged':True}


def validate(record,language,records):
    folder=ROOT/'evidence/manual-library/editions'/(record['id']+'_'+language.upper())
    stored=json.loads((folder/'CURRENT_PROVENANCE.json').read_text())
    assert stored==check(record,language,records),'Provenance amendment is stale'
    return stored


def main():
    records=json.loads((ROOT/'manuals/CATALOGUE.json').read_text())
    plan={'retained':[],'export':[],'reasons':{}}
    for row in records:
        for language in ('en','zh'):
            identity=row['id']+'_'+language.upper()
            try:
                proof=check(row,language,records)
                folder=ROOT/'evidence/manual-library/editions'/identity
                (folder/'CURRENT_PROVENANCE.json').write_text(json.dumps(proof,indent=2)+'\n')
                plan['retained'].append(identity)
            except (AssertionError,OSError,KeyError,ValueError,RuntimeError) as error:
                plan['export'].append(identity);plan['reasons'][identity]=str(error)
    (ROOT/'evidence/manual-library/FINAL_EXPORT_PLAN.json').write_text(json.dumps(plan,indent=2)+'\n')
    print(json.dumps({'retained':len(plan['retained']),'need_actual_export':len(plan['export'])}))


if __name__=='__main__':main()
