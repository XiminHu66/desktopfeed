"""Copy legacy settings after both applications have exited (Python 3.11+)."""
import argparse
import json
import os
from pathlib import Path
import tempfile
import time

def migrate(source, destination):
    raw=source.read_bytes()
    data=json.loads(raw)
    if len(raw)>3_000_000 or not isinstance(data,dict):
        raise ValueError("Invalid settings")
    if not all(isinstance(data.get(key,[]),list) for key in ("stocks","reminders")):
        raise ValueError("Invalid settings lists")
    data["auto_start"]=False
    new=json.dumps(data,ensure_ascii=False,indent=2).encode()
    destination.parent.mkdir(parents=True,exist_ok=True)
    if destination.exists():
        existing=destination.read_bytes()
        if existing==new:
            return
        backup=destination.with_suffix(f".{time.time_ns()}.backup")
        backup.write_bytes(existing)
    with tempfile.NamedTemporaryFile(dir=destination.parent,delete=False) as file:
        file.write(new)
        file.flush()
        os.fsync(file.fileno())
    try:
        os.replace(file.name,destination)
    finally:
        Path(file.name).unlink(missing_ok=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("settings",type=Path)
    args=parser.parse_args()
    migrate(args.settings,Path(os.environ["LOCALAPPDATA"])/"DesktopFeedPublic"/"settings-v1.json")
