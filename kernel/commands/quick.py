import os
from pathlib import Path
import urllib
import urllib.error
import urllib.request
import shutil
import json

class QuickManager:
    def __init__(self, path_to_apps_dir, usr_now):
        self.usr_now = usr_now
        self.path_to_apps_dir = Path(path_to_apps_dir).resolve()
        self.config_dir = self.path_to_apps_dir.parent / "config"
        self.alias_file = self.config_dir / ".program_aliases"

    def _ensure_alias_file(self):
        self.config_dir.mkdir(parents=True, exist_ok=True)
        if not self.alias_file.exists():
            self.alias_file.touch()

    def download_file(self, url, destination):
        try:
            os.makedirs(os.path.dirname(destination), exist_ok=True)
            with urllib.request.urlopen(url) as response:
                with open(destination, 'wb') as out_file:
                    shutil.copyfileobj(response, out_file)
            return True
        except urllib.error.URLError as e:
            print(f"Download error: {e}")
            return False
        except Exception as e:
            print(f"Error: {e}")
            return False

    def download_required_files(self, app_for_install):
        apps = self.list_apps("apps")
        base_url = "https://raw.githubusercontent.com/LozkaDani/QuickPyre-quick-apps/main/"
        files = [app["name"] for app in apps if app["type"] == "file"]

        if app_for_install in files:
            files_to_download = [
                {
                    "url": base_url + f"apps/{app_for_install}.py",
                    "destination": self.path_to_apps_dir / f"{app_for_install}.py",
                    "name": f"{app_for_install}"
                }
            ]
        else:
            print(f"quick: error: target not found: {app_for_install}")
            return

        downloaded_count = 0
        total_files = len(files_to_download)
        for file_info in files_to_download:
            if Path(file_info["destination"]).exists():
                print(f"warning: {app_for_install} is existing on pc -- reinstalling")
                confirm = input("Proceed with installation [Y/n]: ")
                if confirm != "" and confirm.lower() != "y":
                    return

            if self.download_file(file_info["url"], file_info["destination"]):
                print(f"Successfully downloaded: {file_info['name']}")
                downloaded_count += 1

                self._ensure_alias_file()
                target_entry = f"programm_alias={file_info['name']}"
                with open(self.alias_file, "r", encoding="utf-8") as f:
                    content = f.read()

                existing_lines = [line.strip() for line in content.splitlines()]
                if target_entry not in existing_lines:
                    prefix = "\n" if content and not content.endswith("\n") else ""
                    with open(self.alias_file, "a", encoding="utf-8") as f:
                        f.write(f"{prefix}{target_entry}\n")
            else:
                print(f"Failed to download: {file_info['name']}")

        return downloaded_count == total_files

    def remove_files(self, app_for_rem):
        files_to_remove = [
            {
                "destination": self.path_to_apps_dir / f"{app_for_rem}.py",
                "name": f"{app_for_rem}"
            }
        ]
        for file_info in files_to_remove:
            if Path(file_info["destination"]).exists():
                confirm = input("Are you sure? [Y/n]: ")
                if confirm != "" and confirm.lower() != "y":
                    return
            else:
                print(f"quick: package {file_info['name']} not found.")
                return

            if self.alias_file.exists():
                with open(self.alias_file, "r", encoding="utf-8") as f:
                    aliases = f.readlines()

                target_entry = f"programm_alias={file_info['name']}"
                new_aliases = [line for line in aliases if line.strip() != target_entry]

                with open(self.alias_file, "w", encoding="utf-8") as f:
                    f.writelines(new_aliases)

            os.remove(file_info["destination"])

    def list_apps(self, path):
        """получает список всех приложений в папке apps"""
        contents = self.get_repo_contents(path)
        if contents is None:
            print("Не удалось получить список приложений")
            return []

        apps = []
        for item in contents:
            if item['type'] == 'file' and item['name'].endswith('.py'):
                app_name = item['name'][:-3]
                apps.append({
                    'name': app_name,
                    'type': 'file',
                    'size': item['size']
                })
            elif item['type'] == 'dir':
                apps.append({
                    'name': item['name'],
                    'type': 'folder',
                    'size': 'idk'
                })
        return apps

    def display_apps_info(self):
        """Отображает информацию о всех доступных приложениях"""
        apps = self.list_apps("apps")
        print(f"{len(apps)} apps found:")
        print("-" * 50)

        files_in_apps = [app for app in apps if app['type'] == 'file']
        folders_in_apps = [app for app in apps if app['type'] == 'folder']

        print("apps/")
        if files_in_apps:
            print(f"  Files ({len(files_in_apps)}):")
            for app in files_in_apps:
                size_str = f"{app['size']} bytes" if app['size'] > 0 else "N/A"
                print(f"        {app['name']} ({size_str})")

        if folders_in_apps:
            print(f"\nFolders ({len(folders_in_apps)}):")
            for app in folders_in_apps:
                print(f"        {app['name']}")
        return apps

    def get_repo_contents(self, path=""):
        api_url = f"https://api.github.com/repos/LozkaDani/QuickPyre-quick-apps/contents/{path}"
        try:
            req = urllib.request.Request(api_url)
            req.add_header('User-Agent', 'Mozilla/5.0')
            with urllib.request.urlopen(req) as response:
                data = response.read()
                items = json.loads(data)
                result = []
                for item in items:
                    result.append({
                        'name': item['name'],
                        'type': item['type'],
                        'path': item['path'],
                        'download_url': item.get('download_url'),
                        'size': item.get('size', 0)
                    })
                return result
        except urllib.error.HTTPError as e:
            print(f"HTTP Error: {e.code} - {e.reason}")
            return None
        except urllib.error.URLError as e:
            print(f"URL Error: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"JSON Decode Error: {e}")
            return None
        except Exception as e:
            print(f"Error getting repo contents: {e}")
            return None
