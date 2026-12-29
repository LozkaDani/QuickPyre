import json
from pathlib import Path

KERNEL_DIR = Path(__file__).resolve().parent
ROOT_DIR = KERNEL_DIR.parent
USERS_DIR = KERNEL_DIR / "usrs"
USERS_FILE = USERS_DIR / "usrs.json"
HOME_DIR = ROOT_DIR / "home"

usr_now = None


class User:
    def __init__(self, username, password=None, is_root=False):
        self.username = username
        self.password = password
        self.is_root = is_root

    def login(self):
        if not USERS_FILE.exists():
            print(f"ERROR: NO usrs.json FILE at {USERS_FILE}.")
            return False

        users = self._load_users(USERS_FILE)
        if not users:
            print("Login error: no users registered.")
            return False

        user_found = next((u for u in users if u.get("username") == self.username), None)
        if user_found is None:
            print("Login error: this user does NOT exist.")
            return False

        if user_found.get("password") == self.password:
            global usr_now
            usr_now = self.username
            self.is_root = user_found.get("is_root", user_found.get("isroot", False))
            print(f"Welcome, {self.username}!")
            print("\nType <help> for list of commands.\n")
            return True

        print("Login error: incorrect password.")
        return False

    def registration(self):
        USERS_DIR.mkdir(parents=True, exist_ok=True)
        users = self._load_users(USERS_FILE)

        if any(u.get("username") == self.username for u in users):
            print("Registration error: there is already a user with this name.")
            return False

        users.append({
            "username": self.username,
            "password": self.password,
            "is_root": self.is_root,
        })
        self._save_users(USERS_FILE, users)

        user_home = HOME_DIR / self.username
        user_home.mkdir(parents=True, exist_ok=True)
        wallpapers = user_home / "wallpapers"
        wallpapers.mkdir(parents=True, exist_ok=True)

        print(f"User {self.username} registered successfully.")
        return True

    def _load_users(self, file_path: Path):
        if not file_path.exists():
            return []
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            print(f"Error reading users file: {e}")
            return []

    def _save_users(self, file_path: Path, users):
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(users, f, indent=4, ensure_ascii=False)
