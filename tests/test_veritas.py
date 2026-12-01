import unittest, tempfile
from pathlib import Path
from veritas import analyze
class QualityTests(unittest.TestCase):
    def report(self, body, minimum=95):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'report.xml'; p.write_text(body); return analyze(p,minimum)
    def test_pass(self): self.assertTrue(self.report('<testsuite><testcase/></testsuite>')['gate'])
    def test_failure(self): self.assertFalse(self.report('<testsuite><testcase><failure/></testcase></testsuite>')['gate'])
    def test_skipped(self): self.assertIsNone(self.report('<testsuite><testcase><skipped/></testcase></testsuite>')['pass_rate'])
    def test_empty(self): self.assertFalse(self.report('<testsuite/>')['gate'])
    def test_error_blocks(self): self.assertFalse(self.report('<testsuite><testcase><error/></testcase></testsuite>',0)['gate'])
    def test_nested(self): self.assertEqual(self.report('<testsuites><testsuite><testcase/></testsuite></testsuites>')['total'],1)
    def test_invalid_time(self):
        with self.assertRaises(ValueError): self.report('<testsuite><testcase time="NaN"/></testsuite>')
    def test_threshold(self):
        with self.assertRaises(ValueError): self.report('<testsuite/>',101)
