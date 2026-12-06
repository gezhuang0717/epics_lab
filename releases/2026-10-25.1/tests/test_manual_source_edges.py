"""Source formatting must preserve the novice STOP instruction and units."""
import json
from pathlib import Path
import subprocess
import unittest
from tools.build_more_examples import kit_page, show
from tools.manual_content import normalize
from epics_lab.recipes import RECIPES


class ManualSourceTests(unittest.TestCase):
    def test_empty_lcd_observation_keeps_stop_in_a_separate_table_row(self):
        self.assertEqual(show(''), '""')
        for lang in ('en','zh'):
            text = kit_page('29',RECIPES['29'],lang)
            parsed = json.loads(subprocess.check_output(['pandoc','--from=markdown','--to=json'],input=text,text=True))
            table = next(block for block in parsed['blocks'] if block['t']=='Table')
            # Pandoc's first practice table must have all four distinct rows.
            rows = table['c'][4][0][3]
            self.assertEqual(len(rows),4)
            self.assertIn('STOP',json.dumps(rows[-1]))
            self.assertNotIn('``;',text)

    def test_celsius_unit_is_renderable_without_changing_temperature(self):
        result = normalize('参考25℃，35℃',Path(__file__).resolve().parents[1]/'site')
        self.assertEqual(result,'参考25°C，35°C')


if __name__=='__main__':unittest.main()
