## Hello!
Hello! My name is Danila, and I am the creator of this very bad pseudo Python OS.

# Release 3.1 "Holy Bug Destroy"!

### Prerequisites

* `Only standard Python libraries (tk, os, pathlib, etc.)`

### Installation

A step-by-step guide to get the environment running:

1. Clone the repo:
   ```bash
   git clone https://github.com/LozkaDani/QuickPyre.git
   ```
2. Go to the project directory:
   ```bash
   cd QuickPyre
   ```
3. Run `shell.py` (works from the root folder or inside `kernel/`):
   ```bash
   python kernel/shell.py
   ```

### ChangeLog
Full changelog for **Release 3.1 "Holy Bug Destroy"**:

**Fixed & Improved:**
- **Directory-independent startup (`users.py`, `kernel.py`, `quick.py`):** Migrated all paths for config files (`hostname.quick`, `version.quick`, `history.quickhist`), user database (`usrs.json`), `apps/`, and `home/` to `pathlib.Path(__file__).resolve().parent`. The OS can now be launched from any working directory without `FileNotFoundError`.
- **User Management (`kernel/users.py`):**
  - Added automatic creation of `kernel/usrs/` and `home/<username>/` directories during user registration.
  - Fixed missing `return True` on successful registration and removed redundant file reads on empty user databases during login.
  - Standardized the superuser permission key (`is_root` with backward compatibility for legacy `isroot`).
- **Kernel (`kernel/kernel.py`):**
  - Replaced slow recursive `rglob` filesystem scanning in `_load_hostname()` with a direct path lookup and a safe `"QuickPyre"` fallback.
  - Fixed a boolean logic bug (`elif "-s" or "--search" in flags:`) that caused any unknown flag to trigger package search.
  - Removed unused dead code (`load_program_aliases()`).
- **Package Manager (`kernel/commands/quick.py`):**
  - Fixed package removal (`quick -R`): replaced broken `"r+"` file rewriting with separate `"r"` and `"w"` operations, ensuring the last remaining package in `.program_aliases` is properly removed from disk.
  - Fixed `downloaded_count` tracking and duplicate blank lines when writing aliases in `quick -S`.
  - Removed the empty `find_apps_dir()` method.
- **Shell (`kernel/shell.py`):**
  - Added safe prompt path handling when navigating outside the `QuickPyre` root directory and fixed `path` variable scoping for Windows.

## Screenshots

<img src="screenshots/console_1.png"/>
<img src="screenshots/console_2.png"/>
<img src="screenshots/console_3.jpg"/>
