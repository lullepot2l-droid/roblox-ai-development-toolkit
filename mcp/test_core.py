import os, tempfile, unittest, importlib
from pathlib import Path

class CoreTest(unittest.TestCase):
    def test_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["ROBLOX_PROJECT_ROOT"] = tmp
            core = importlib.import_module("core")
            core = importlib.reload(core)
            Path(tmp,"sample.luau").write_text("while true do\nend")
            Path(tmp,"sample.png").write_bytes(b"test")
            self.assertEqual(core.scan()["files"],2)
            self.assertEqual(len(core.assets()["assets"]),1)
            self.assertEqual(len(core.analyze()["findings"]),1)

if __name__ == "__main__": unittest.main()
