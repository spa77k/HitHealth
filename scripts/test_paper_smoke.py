"""Tests for paper_smoke.py. Run: python3 -m unittest discover -s scripts -p 'test_paper_smoke.py'"""
from pathlib import Path
import os
import stat
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paper_smoke  # noqa: E402

# Stands in for java: with -Dpaperclip.patchonly=true it writes the runtime folders
# Paper creates on first start and exits; otherwise it behaves like a server that never
# reports a result.
FAKE_JAVA = """#!/bin/sh
for arg in "$@"; do
  if [ "$arg" = "-Dpaperclip.patchonly=true" ]; then
    mkdir -p libraries/com/example versions/26.2 cache
    echo lib > libraries/com/example/lib.jar
    echo server > versions/26.2/paper-26.2.jar
    echo mojang > cache/mojang_26.2.jar
    exit 0
  fi
done
echo "Starting server"
exec sleep 600
"""


class PaperTestTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.root = self.base / "plugin"
        self.source = self.base / "server-data"
        self.source.mkdir(parents=True)
        (self.source / "paper-26.2-1.jar").write_text("jar")
        java = self.base / "java"
        java.write_text(FAKE_JAVA)
        java.chmod(java.stat().st_mode | stat.S_IXUSR)
        patcher = mock.patch.dict(os.environ, {"JAVA_BIN": str(java)})
        patcher.start()
        self.addCleanup(patcher.stop)

    def make_test(self):
        return paper_smoke.PaperTest(self.root, "demo", "paper-26.2-1.jar",
                                     server_data=self.source)

    def test_prepare_keeps_runtime_in_server_data_before_the_server_runs(self):
        self.make_test().prepare()
        self.assertEqual((self.source / "libraries/com/example/lib.jar").read_text(), "lib\n")
        self.assertEqual((self.source / "versions/26.2/paper-26.2.jar").read_text(), "server\n")
        self.assertEqual((self.source / "cache/mojang_26.2.jar").read_text(), "mojang\n")

    def test_prepare_adds_new_runtime_files_to_existing_server_data(self):
        (self.source / "libraries/org/old").mkdir(parents=True)
        (self.source / "libraries/org/old/old.jar").write_text("old")
        test = self.make_test().prepare()
        self.assertTrue((self.source / "libraries/com/example/lib.jar").exists())
        self.assertTrue((test.work / "libraries/org/old/old.jar").exists())

    def test_runtime_survives_a_run_that_times_out(self):
        test = self.make_test().prepare()
        with self.assertRaises(SystemExit):
            test.run_until_marker(("PASS",), timeout=1, stop_timeout=1)
        self.assertTrue((self.source / "libraries/com/example/lib.jar").exists())

    def test_timeout_stops_the_server_without_waiting_for_stop_timeout(self):
        test = self.make_test().prepare()
        started = time.monotonic()
        with self.assertRaises(SystemExit):
            test.run_until_marker(("PASS",), timeout=1, stop_timeout=30)
        self.assertLess(time.monotonic() - started, 10)


if __name__ == "__main__":
    unittest.main()
