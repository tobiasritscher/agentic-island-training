import os
import unittest
from unittest.mock import patch

from tools.run_evals import eval_environment, judge


class JudgeTests(unittest.TestCase):
    CASE = {"may_change": ["leitstand/", "tests/"], "must_change": ["leitstand/importer.py"]}

    def test_run_that_changes_nothing_fails(self):
        self.assertEqual(judge(self.CASE, [], []), ["did not change: leitstand/importer.py"])

    def test_change_outside_the_allowed_folders_fails(self):
        reasons = judge(self.CASE, ["leitstand/importer.py", "REQUIREMENTS.md"], [])
        self.assertEqual(reasons, ["changed outside scope: REQUIREMENTS.md"])

    def test_change_inside_scope_with_green_checks_passes(self):
        self.assertEqual(judge(self.CASE, ["leitstand/importer.py", "tests/test_importer.py"], []), [])


class EvalEnvironmentTests(unittest.TestCase):
    def test_only_required_settings_reach_agent_and_checks(self):
        settings = {"PATH": "/bin", "DEPLOY_TOKEN": "dummy", "SSH_AUTH_SOCK": "dummy", "NEURON_API_KEY": "training"}
        with patch.dict(os.environ, settings, clear=True):
            base = {"PATH": "/bin", "PWD": "/practice"}
            self.assertEqual(eval_environment("/practice"), base)
            self.assertEqual(eval_environment("/practice", agent=True), {**base, "NEURON_API_KEY": "training"})


if __name__ == "__main__":
    unittest.main()
