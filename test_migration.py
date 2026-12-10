import json
from pathlib import Path
import tempfile
import unittest
from import_settings import migrate

class MigrationTest(unittest.TestCase):
    def test_copy_backup_retry(self):
        with tempfile.TemporaryDirectory() as folder:
            source=Path(folder)/"旧 设置.json"
            destination=Path(folder)/"public"/"settings.json"
            original={"stocks":["SPY"],"reminders":[],"memo":"中文便签","auto_start":True}
            source.write_text(json.dumps(original),encoding="utf-8")
            destination.parent.mkdir()
            destination.write_text('{"memo":"first"}',encoding="utf-8")
            for _ in range(2): migrate(source,destination)
            self.assertEqual(json.loads(source.read_text(encoding="utf-8")),original)
            self.assertEqual(json.loads(destination.read_text(encoding="utf-8")),dict(original,auto_start=False))
            backups=list(destination.parent.glob("*.backup"))
            self.assertEqual(len(backups),1)
            self.assertEqual(json.loads(backups[0].read_text(encoding="utf-8")),{"memo":"first"})
