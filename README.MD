## Hello!
Hi! I'm Danila, the developer behind this Python pseudo-OS.

# Release 3.2 "QuickDE Update"

### Prerequisites

* `Standard Python libraries (tkinter, os, pathlib, subprocess, json, etc.)`
* `Pillow (optional)` — the very first third-party dependency added in a year of development! Used strictly for smooth desktop wallpaper scaling in `QuickDE`. Everything still works out of the box without it (falling back to native `tk.PhotoImage`).

### Installation

Follow these steps to run QuickPyre locally:

1. Clone the repository:
   ```bash
   git clone https://github.com/LozkaDani/QuickPyre.git
   ```
2. Open the project folder:
   ```bash
   cd QuickPyre
   ```
3. Start the shell (works from any directory):
   ```bash
   python kernel/shell.py
   ```

### ChangeLog
What's new in **Release 3.2 "QuickDE Update"**:

**New Features & Improvements:**
- **QuickDE Desktop Environment (`apps/quickde.py`):**
  - **Built-in Calculator:** Added a compact, Catppuccin-styled Calculator window accessible directly from the `Pyre` start menu (`calc_open_close`), supporting basic arithmetic with input validation.
  - **Live User & Wallpaper Sync:** Switching users via `su` inside the embedded DE terminal now automatically updates the `user@hostname` taskbar badge and reloads that user's desktop wallpaper on the fly. *(Note: the active wallpaper filename config at `config/wallpaper.quick` is currently shared across all users, while the image files themselves are loaded from each user's `home/<username>/wallpapers/` directory.)*
  - **Optional Pillow Scaling:** Added `Pillow` (`PIL`) integration for clean wallpaper resizing to fit the desktop window, with a safe fallback when `Pillow` is not installed.
- **Global Program Aliases (`run_app.py`, `quick.py`):**
  - Moved `.program_aliases` from individual user home folders (`home/<user>/`) to a single shared system config at `config/.program_aliases`.
  - Updated `quick -S` and `quick -R` in `QuickManager` to safely read, append, and remove entries in `config/.program_aliases` without newline or missing-file errors.
  - Fixed an `IndexError` crash in `run_app.py` (`what_need_to_launch`) when attempting to run an uninstalled command, and migrated path handling to `pathlib.Path`.
- **User Registration (`kernel/users.py`):**
  - Automatically creates a personal `wallpapers/` folder inside `home/<username>/` whenever a new user is registered.

## Screenshots

<img src="screenshots/console_1.png"/>
<img src="screenshots/console_2.png"/>
<img src="screenshots/console_3.jpg"/>
<img src="screenshots/quickde_1.png"/>
<img src="screenshots/quickde_2.png"/>
<img src="screenshots/quickde_2.png"/>
