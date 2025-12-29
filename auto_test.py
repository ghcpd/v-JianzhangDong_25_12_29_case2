import os
import platform
import subprocess
import datetime
from pathlib import Path

LOGDIR = Path("logs")
LOGDIR.mkdir(exist_ok=True)
LOGFILE = LOGDIR / "test_run.log"


def run_cmd(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return p.returncode, p.stdout


def main():
    # Detect environment and pick script
    if os.path.exists("/.dockerenv"):
        script = ["bash", "run_test.sh"]
    elif platform.system() == "Windows":
        script = ["run_test.bat"]
    else:
        script = ["bash", "run_test.sh"]

    ts = datetime.datetime.utcnow().isoformat() + "Z"
    rc, out = run_cmd(script)

    with open(LOGFILE, "a", encoding="utf-8") as f:
        f.write(f"{ts} - Running: {' '.join(script)}\n")
        f.write(out + "\n")
        if rc == 0:
            f.write(f"{ts} - TEST PASSED\n")
        else:
            f.write(f"{ts} - TEST FAILED\n")

    return 0 if rc == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())