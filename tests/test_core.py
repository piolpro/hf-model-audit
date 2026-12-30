import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from hf_model_audit.core import audit_files

class HfTests(unittest.TestCase):
    def test_missing_license_and_pickle(self):
        report = audit_files(["pytorch_model.bin", "config.json"])
        rules = {x["rule"] for x in report["findings"]}
        self.assertIn("HF001", rules)
        self.assertIn("HF003", rules)

    def test_clean_safetensors(self):
        report = audit_files(["LICENSE", "model.safetensors", "config.json"])
        self.assertNotIn("HF001", {x["rule"] for x in report["findings"]})
        self.assertEqual(report["file_count"], 3)

    def test_executable_warning(self):
        self.assertTrue(any(x["path"] == "setup.exe" for x in audit_files(["setup.exe"])["findings"]))

    def test_extensionless_filename_is_not_a_weight(self):
        report = audit_files(["README.md", "bin", "pt", "LICENSE"])
        self.assertEqual(report["weight_files"], [])
        self.assertIn("HF002", {x["rule"] for x in report["findings"]})

if __name__ == "__main__":
    unittest.main()
