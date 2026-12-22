import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("audit_helper", ROOT / "scripts" / "audit_helper.py")
audit_helper = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit_helper)


class AuditHelperTests(unittest.TestCase):
    def test_detects_signals_and_redacts_secret(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text('{"name":"demo"}', encoding="utf-8")
            (root / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
            (root / "ai.txt").write_text("Training requires permission.\n", encoding="utf-8")
            (root / "NOTICE.md").write_text("All rights reserved.\n", encoding="utf-8")
            (root / "app.js").write_text(
                "const api_key = 'super-secret-value';\n"
                "response.setHeader('Content-Security-Policy', \"default-src 'self'\");\n"
                "element.innerHTML = userInput;\n",
                encoding="utf-8",
            )
            data = audit_helper.audit(root)
            report = audit_helper.markdown_report(data)

            self.assertIn("package.json", data["manifests"])
            self.assertIn("robots.txt", data["crawler_files"])
            self.assertIn("ai.txt", data["crawler_files"])
            self.assertIn("NOTICE.md", data["security_files"])
            self.assertIn("Content-Security-Policy", data["headers_found"])
            self.assertTrue(data["secret_like_patterns"])
            self.assertTrue(data["risky_patterns"])
            self.assertNotIn("super-secret-value", report)
            self.assertIn("[redacted]", report)

    def test_skips_dependency_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dependency = root / "node_modules" / "package"
            dependency.mkdir(parents=True)
            (dependency / "index.js").write_text("const token = 'hidden-secret-value';", encoding="utf-8")
            data = audit_helper.audit(root)
            self.assertEqual(data["secret_like_patterns"], [])


if __name__ == "__main__":
    unittest.main()


class ProtectionTemplateTests(unittest.TestCase):
    def test_copy_ready_templates_and_root_files(self):
        templates = ROOT / "templates"
        for name in ["README.md", "robots.txt", "ai.txt", "NOTICE.md", "LICENSE-NOTICE.md"]:
            self.assertTrue((templates / name).is_file(), name)
        self.assertIn("{{OWNER_NAME}}", (templates / "NOTICE.md").read_text(encoding="utf-8"))
        self.assertIn("{{DOMAIN}}", (templates / "robots.txt").read_text(encoding="utf-8"))
        self.assertIn("{{OWNER_NAME}}", (templates / "ai.txt").read_text(encoding="utf-8"))
        for name in ["NOTICE.md", "robots.txt", "ai.txt"]:
            self.assertTrue((ROOT / name).is_file(), name)
        self.assertIn("Neil Beckwith", (ROOT / "robots.txt").read_text(encoding="utf-8"))
        self.assertIn("Neil Beckwith", (ROOT / "ai.txt").read_text(encoding="utf-8"))
