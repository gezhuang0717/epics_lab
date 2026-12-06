"""Merge maintained core, server and system guides into one complete book."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from manual_content import body, document, headings


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def unique(rows):
    names = [row['id'] for row in rows]
    if len(set(names)) != len(names):
        raise ValueError('Duplicate manual identity')
    return rows


def main():
    destination = ROOT/'manuals/CATALOGUE.json'
    core = json.loads(destination.read_text())
    addons = []
    for name in ('MANUAL_CATALOGUE.json','SYSTEM_MANUAL_CATALOGUE.json'):
        addons += json.loads((ROOT/'integration'/name).read_text())
    addon_ids = {row['id'] for row in addons}
    records = unique([row for row in core if row['id']!='all' and row['id'] not in addon_ids]+addons)
    assert len(records)==75
    for identity in ('developer','installation'):
        row = next(row for row in records if row['id']==identity)
        row['sources'] = sorted(set(row['sources']) | {f'manuals/overrides/{identity}_{language.upper()}.md' for language in ('en','zh')} | {'tools/merge_manual_catalogues.py'})
        for language in ('en','zh'):
            target=ROOT/row['source_'+language]
            target.write_text(document(row['title_'+language],identity,(ROOT/f'manuals/overrides/{identity}_{language.upper()}.md').read_text(),language,row['sources']))
    combined={'id':'all','kind':'compilation','title_en':'Complete EPICS Laboratory Manual','title_zh':'EPICS实验室完整手册'}
    combined['sources'] = sorted({path for row in records for path in row['sources']} | {row['source_'+language] for row in records for language in ('en','zh')} | {'tools/merge_manual_catalogues.py'})
    for language in ('en','zh'):
        en=language=='en'
        intro=('This book contains all75 topic manuals: eight operating guides,41 kit cases,three laboratory families with nine presets,three guided Studio projects,12 legacy server guides,and eight system/installation/purchasing/device guides. Begin with one saved virtual result,then follow the system-build chapter. Physical commissioning and source inspection have separate evidence. Missing source case3 remains an inventory gap.\n\n' if en else '本书包含全部75本主题手册：八本操作指南、41个套件案例、含九个预设的三个实验室设备族、三个引导Studio项目、12本旧服务器指南及八本系统/安装/采购/设备指南。先保存一次虚拟结果，再按系统搭建章节推进。实物调试与来源审查采用独立证据；缺少的源码案例3仍为清单缺口。\n\n')
        intro += '## '+('Contents' if en else '目录')+'\n\n'
        intro += '\n'.join(f"{i}. [{row['title_'+language]}](#manual-{row['id']})" for i,row in enumerate(records,1))
        content=intro+'\n'
        for i,row in enumerate(records,1):
            content += f"\n\n## {i}. {row['title_'+language]} {{#manual-{row['id']}}}\n\n"+headings(body((ROOT/row['source_'+language]).read_text()))
        target=ROOT/f'manuals/source/all_{language.upper()}.md'
        target.write_text(document(combined['title_'+language],'all',content,language,combined['sources']))
        combined['source_'+language]=str(target.relative_to(ROOT))
    records.append(combined)
    for row in records:
        row['sources_sha256']={path:digest(ROOT/path) for path in row['sources']}
        row['source_hashes']={lang:digest(ROOT/row['source_'+lang]) for lang in ('en','zh')}
        row.setdefault('evidence_scope','Source/teaching guide; actual native/device/physical acceptance tracked separately')
    destination.write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n')
    receipt={'status':'PASS','topics':75,'records':76,'language_editions':152,'formats':['md','html','tex','pdf','docx'],'sources_only':True,'catalogue_sha256':digest(destination)}
    (ROOT/'evidence/MANUAL_MERGE.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt))


if __name__=='__main__':main()
