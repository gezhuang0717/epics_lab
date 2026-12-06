"""Reuse bounded native kit evidence only when its current sources still match."""
import hashlib
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from epics_lab.recipes import RECIPES
from epics_lab.recording import reopen


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    previous=ROOT.parent/'2026-10-23.3'
    path=previous/'evidence/KIT_CURRENT_RECEIPT.json'
    receipt=json.loads(path.read_text())
    assert receipt['status']=='pass' and set(receipt['cases'])==set(RECIPES)
    assert all(sha(ROOT/name)==value for name,value in receipt['source_hashes'].items())
    for name,value in receipt['parent_receipts'].items():
        assert sha(previous/name)==value
        parent=json.loads((previous/name).read_text())
        assert parent['status']=='pass' and not parent['qt_slot_exceptions']
        assert parent['save_reopen_no_replay']=='pass'
    amendment=json.loads((previous/receipt['unit_caption_amendment']).read_text())
    assert amendment['caption_only'] and amendment['status']=='pass'
    old=(previous/amendment['before_source_path']).read_text()
    assert old.replace('"quarter-mm fixture"','"fixture unit (4 mm)"')==(ROOT/'epics_lab/recipes.py').read_text()
    assert sha(ROOT/'epics_lab/recipes.py')==amendment['new_sha256']
    bundles={}
    for identifier,case in receipt['cases'].items():
        assert case['example']['status']=='pass'
        assert receipt['case_receipts'][identifier] in receipt['parent_receipts']
        manifest,snapshots=reopen(previous/case['bundle'])
        assert snapshots
        bundles[identifier]={'parent_receipt':receipt['case_receipts'][identifier],
                             'bundle':case['bundle'],'manifest_sha256':sha(previous/case['bundle']/'manifest.json'),
                             'samples':manifest['samples'],'scope':'one named synthetic scenario, inherited native localCA/UI evidence'}
    result={'status':'PASS','scope':'41 inherited native kit scenarios; production source equality and saved raw bundles rechecked, no native rerun',
            'cases':41,'parent_release':'../2026-10-23.3','parent_receipt':'evidence/KIT_CURRENT_RECEIPT.json',
            'parent_receipt_sha256':sha(path),'source_hashes':receipt['source_hashes'],'bundles':bundles,
            'caption_amendment_sha256':sha(previous/receipt['unit_caption_amendment']),
            'generator_sha256':sha(__file__),'physical_hardware':'not_used','fresh_user':'not_measured'}
    (ROOT/'evidence/INHERITED_KIT_CHECK.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ('status','scope','cases')}))


if __name__=='__main__':main()
