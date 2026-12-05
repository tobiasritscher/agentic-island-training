import unittest

from tools.run_evals import judge


class JudgeTests(unittest.TestCase):
    CASE = {"may_change": ["leitstand/", "tests/"], "must_change": ["leitstand/importer.py"]}

    def test_run_that_changes_nothing_fails(self):
        self.assertEqual(judge(self.CASE, [], []), ["did not change: leitstand/importer.py"])

    def test_change_outside_the_allowed_folders_fails(self):
        reasons = judge(self.CASE, ["leitstand/importer.py", "REQUIREMENTS.md"], [])
        self.assertEqual(reasons, ["changed outside scope: REQUIREMENTS.md"])

    def test_change_inside_scope_with_green_checks_passes(self):
        self.assertEqual(judge(self.CASE, ["leitstand/importer.py", "tests/test_importer.py"], []), [])


if __name__ == "__main__":
    unittest.main()
