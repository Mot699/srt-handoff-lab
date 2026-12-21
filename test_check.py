from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from check import check

class Handoff(unittest.TestCase):
    def test_grade(self):
        good = Path('solution.srt').read_text()
        with TemporaryDirectory() as d:
            p = Path(d)/'edited.srt'
            p.write_bytes(('\ufeff'+good.replace('\n','\r\n')).encode())
            self.assertEqual(check(p), [])
            for bad, expected in [(good.replace('second take','Second Take'),'Cue 3 text'),
                                  (good.replace('08,800','08,850'),'Cue 4 timing'),
                                  (good.replace('crew\nhad','crew had'),'Cue 5 text'),
                                  (good.replace('\n6\n','\n7\n'),'Cue 6 has'),
                                  (good.split('\n\n6\n')[0], 'Expected 6')]:
                p.write_text(bad)
                self.assertEqual(len(check(p)),1)
                self.assertIn(expected,check(p)[0])
        self.assertEqual(len(check('rough.srt')),2)

if __name__ == '__main__':
    unittest.main()
