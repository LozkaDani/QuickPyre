import os
from pathlib import Path
import subprocess
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
ALIASES_FILE = ROOT_DIR / "config" / ".program_aliases"
APPS_DIR = ROOT_DIR / "apps"


class run_app:
    def __init__(self, usr_now, cmd):
        self.usr_now = usr_now
        self.check_aliases_path()
        self.config = self.parse_config(ALIASES_FILE)
        needed_to_launch = self.what_need_to_launch(cmd)
        self.run_app_func(needed_to_launch)

    def check_aliases_path(self):
        if not ALIASES_FILE.exists():
            try:
                ALIASES_FILE.parent.mkdir(parents=True, exist_ok=True)
                ALIASES_FILE.touch()
            except Exception as e:
                print(f"Error in creating empty config file on path {ALIASES_FILE}: {e}")

    def parse_config(self, file_path: Path):
        config = []
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue

                if "=" in line:
                    key, value = line.split("=", 1)
                    if key.strip() == "programm_alias":
                        app_name = value.strip()
                        config.append({
                            "name": app_name,
                            "path": str(APPS_DIR / f"{app_name}.py"),
                        })
        return config

    def what_need_to_launch(self, cmd):
        for item in self.config:
            if item["name"] == cmd:
                return item["path"]
        print("This program is not installed/does not exist.")
        return None

    def run_app_func(self, path):
        if path is None:
            return
        try:
            env = os.environ.copy()
            env["QUICKPYRE_USER"] = str(self.usr_now)
            subprocess.run([sys.executable, path], env=env)
        except Exception as e:
            print(e)
