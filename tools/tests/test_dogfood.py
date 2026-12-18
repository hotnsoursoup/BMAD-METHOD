"""Exercise the development install against the real setup and module records without fetching skills."""

import shutil
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dogfood


class DogfoodTests(unittest.TestCase):
    def test_fresh_install_forwards_explicit_answers_and_installs_recovery_roles(self):
        def install(root, source, skills, agents):
            for name in skills:
                folder = next((Path(dogfood.__file__).resolve().parents[1] / "skills").glob(f"*/{name}"))
                shutil.copytree(folder, root / ".agents" / "skills" / name)

        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp).resolve() / "project"
            project.mkdir()
            answers = project.parent / "team answers.toml"
            answers.write_text(
                '[modules.core-tools]\ndesign_system = ""\n[modules.method]\nrepo_topology = "polyrepo"\n',
                encoding="utf-8",
            )
            argv = ["dogfood.py", "--project-root", str(project), "--module-answers", str(answers)]
            with (
                patch.object(sys, "argv", argv),
                patch.object(dogfood, "main_checkout", return_value=None),
                patch.object(dogfood, "install_skills", side_effect=install),
            ):
                self.assertEqual(dogfood.main(), 0)

            config = tomllib.loads((project / "_bmad/config.toml").read_text(encoding="utf-8"))
            self.assertEqual(config["modules"]["method"]["repo_topology"], "polyrepo")
            self.assertTrue((project / "_bmad/method/scripts/tickets.py").is_file())
            for name in ("bmad-agent-dev", "bmad-agent-po", "bmad-agent-architect", "bmad-build", "bmad-build-auto"):
                self.assertTrue((project / ".agents/skills" / name / "SKILL.md").is_file(), name)

    def test_missing_answers_fail_before_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "missing.toml"
            with (
                patch.object(sys, "argv", ["dogfood.py", "--project-root", tmp, "--module-answers", str(missing)]),
                patch.object(dogfood, "main_checkout", return_value=None),
                patch.object(dogfood, "install_skills") as install,
            ):
                with self.assertRaises(SystemExit) as failure:
                    dogfood.main()
                self.assertEqual(failure.exception.code, 1)
                install.assert_not_called()
