## Hello!
Hello! My name is Danila, and i am a creator of this very bad pseudo python os.

# Release 3.1 "Holy Bug Destroy".!

### Prerequisites

*   `only base python libraries(tk, os, Path, etc.)`

### Installation

A step-by-step series of examples that tell you how to get a development environment running.

1.  Clone the repo:
    ```bash
    git clone https://github.com/LozkaDani/QuickPyre.git
    ```
2. Cd to project's path:
   ```bash
   cd QuickPyre
   ```

3. Cd to kernel:
    ```bash
    cd kernel
    ```
4. Run shell.py:
   ```bash
   python shell.py
   ```   

### ChangeLog
Full changelog for release 3.1 "Holy Bug Destroy".

**Fixed & Improved:**
• Directory-independent startup (users.py, kernel.py, quick.py): Migrated all paths for config files (hostname.quick, version.quick, history.quickhist), user database (usrs.json), apps/, and home/ to pathlib.Path(__file__).resolve().parent. The OS can now be launched from any working directory without FileNotFoundError.
• User Management (kernel/users.py):
	• Added automatic creation of kernel/usrs/ and home/<username>/ directories during user registration.
	• Fixed missing return True on successful registration and removed redundant file reads on empty user databases during login.
	• Standardized the superuser permission key (is_root with backward compatibility for legacy isroot).
• Kernel (kernel/kernel.py):
	• Replaced slow recursive rglob filesystem scanning in _load_hostname() with a direct path lookup and a safe "QuickPyre" fallback.
	• Fixed a boolean logic bug (elif "-s" or "--search" in flags:) that caused any unknown flag to trigger package search.
	• Removed unused dead code (load_program_aliases()).
• Package Manager (kernel/commands/quick.py):
	• Fixed package removal (quick -R): replaced broken "r+" file rewriting with separate "r" and "w" operations, ensuring the last remaining package in .program_aliases is properly removed from disk.
	• Fixed downloaded_count tracking and duplicate blank lines when writing aliases in quick -S.
	• Removed the empty find_apps_dir() method.
• Shell (kernel/shell.py):
	• Added safe prompt path handling when navigating outside the QuickPyre root directory and fixed path variable scoping for Windows.
    

## Screenshots

<html><img src="screenshots/console_1.png"/></html>
<html><img src="screenshots/console_2.png"/></html>
<html><img src="screenshots/console_3.jpg"/></html>
