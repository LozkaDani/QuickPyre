import contextlib
import datetime
import io
import os
import sys
import tkinter as tk
from pathlib import Path
import subprocess
import threading
import re
try:
    from PIL import Image, ImageTk
    HAS_PIL = True
except ImportError:
    HAS_PIL = False


ROOT_DIR = Path(__file__).resolve().parent.parent
KERNEL_DIR = ROOT_DIR / "kernel"
if str(KERNEL_DIR) not in sys.path:
    sys.path.insert(0, str(KERNEL_DIR))

from kernel import Kernel

class QuickDE:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("QuickDE")
        self.kernel = Kernel()
        self.kernel.usr_now = os.environ.get("QUICKPYRE_USER", "root")
        #base
        self.desktop = tk.Frame(self.root, bg="#181825")
        self.taskbar = tk.Frame(self.root, bg="#11111b", height=36)
        self.start = tk.Button(self.taskbar, text="Pyre", bg="#313244", fg="#cdd6f4", relief="flat", padx=12, command=self.open_close_start)
        self.bg = tk.Label(self.desktop, bg="#181825")
        self.bg_img = None
        self._last_wp_state = None
        #taskbar
        self.usr_lbl = tk.Label(
            self.taskbar,
            text=f"{self.kernel.usr_now}@{self.kernel.hostname}",
            bg="#313244",
            fg="#cdd6f4",
            padx=12,
        )
        self.time_lbl = tk.Label(
            self.taskbar,
            text="",
            bg="#313244",
            fg="#cdd6f4",
            padx=12,
        )
        self.start_menu = tk.Frame(self.desktop, bg="#11111b", bd=1, relief="solid")
        self.is_start_menu_on = False
        tk.Button(
            self.start_menu,
            text="Calculator",
            bg="#313244",
            fg="#cdd6f4",
            relief="flat",
            width=18,
            anchor="w",
            padx=10,
            pady=4,
            command=self.calc_open_close,).pack(fill="x", padx=6, pady=(9, 3))
        tk.Button(
            self.start_menu,
            text="Terminal",
            bg="#313244",
            fg="#cdd6f4",
            relief="flat",
            width=18,
            anchor="w",
            padx=10,
            pady=4,
            command=self.terminal_open_close,).pack(fill="x", padx=6, pady=(6, 3))
        tk.Button(
            self.start_menu,
            text="Exit DE",
            bg="#f38ba8",
            fg="#11111b",
            relief="flat",
            width=18,
            anchor="w",
            padx=10,
            pady=4,
            command=self.root.destroy,).pack(fill="x", padx=6, pady=(3, 6))
        #taskbar end
        #calc
        self.calc_f = tk.Frame(self.desktop, bg="#11111b")
        self.is_win_c = False
        self.title_bar_c = tk.Frame(self.calc_f,
            bg="#313244",
            height=28,)
        self.label_c  = tk.Label(self.title_bar_c,
            text="Calculator",
            bg="#313244",
            fg="#cdd6f4",
            padx=12,)
        self.close_c = tk.Button(self.title_bar_c, text="X", bg="#313244", fg="#cdd6f4", command=self.calc_open_close)

        self.entry_result = tk.Entry(self.calc_f, font=("Consolas", 18), justify="right", state="readonly", readonlybackground="#181825", fg="#cdd6f4",)
        
        #calc end

        self._ansi_buf = "" # [AI] Буфер для склейки многосимвольных ANSI-кодов цвета

        
        #terminal
        self.win_t = tk.Frame(self.desktop, bg="#11111b") 
        self.is_win_t = False
        self.title_bar_t = tk.Frame(self.win_t,
            bg="#313244",
            height=28,)
        self.label_t  = tk.Label(self.title_bar_t,
            text="Terminal",
            bg="#313244",
            fg="#cdd6f4",
            padx=12,)

        self.close_t = tk.Button(self.title_bar_t, text="X", bg="#313244", fg="#cdd6f4", command=self.terminal_open_close)

        self.t_out = tk.Text(self.win_t, bg="#181825", fg="#cdd6f4", state="disabled")
        self.t_in = tk.Entry(self.win_t, bg="#313244", fg="#cdd6f4")
        #terminal end


        self.init_de()

    def init_de(self):
        self.root.geometry("1280x720")
        self.taskbar.pack(side="bottom", fill="x")
        self.taskbar.pack_propagate(False)
        self.desktop.pack(side="top", fill="both", expand=True)
        self.bg.place(x=0, y=0, relwidth=1, relheight=1)
        self.bg.lower()
        #terminal
        self.title_bar_t.pack(fill="x")
        self.title_bar_t.pack_propagate(False)
        self.t_out.pack(fill="both", expand=True)
        self.t_in.pack(side="bottom", fill="x")
        self.t_in.bind("<Return>", self.run_cmd)
        self.label_t.pack(side="left")
        self.close_t.pack(side="right")
        #terminal end
        #calc
        self.title_bar_c.pack(fill="x")
        self.title_bar_c.pack_propagate(False)
        self.label_c.pack(side="left")
        self.close_c.pack(side="right")
        self.entry_result.pack(ipady=50, fill="x")
        numbers_operators = ["789/", "456*", "123-", "C0=+"]
        for row_keys in numbers_operators:
            row_frame = tk.Frame(self.calc_f, bg="#11111b")
            row_frame.pack(fill="both", expand=True, padx=4, pady=2)
            for char in row_keys:
                tk.Button(row_frame,text=char,bg="#313244",fg="#cdd6f4",activebackground="#45475a",activeforeground="#cdd6f4",relief="flat",font=("Consolas", 14),command=lambda ch=char: self.calc_click(ch),).pack(side="left", expand=True, fill="both", padx=2)

        #calc end
        self.start.pack(side="left", padx=6, pady=4)
        self.time_lbl.pack(side="right", padx=(0, 6), pady=4)
        self.usr_lbl.pack(side="right", padx=6, pady=4)
        self.update_updatable_widgets()
        self.root.mainloop()

    def open_close_start(self):
        if self.is_start_menu_on == False:
            self.start_menu.lift()
            self.start_menu.place(x=6, rely=1.0, y=-6, anchor="sw")
            self.is_start_menu_on = True
            print(self.is_start_menu_on)
        else:
            self.start_menu.place_forget()
            self.is_start_menu_on = False
            print(self.is_start_menu_on)

    def terminal_open_close(self):
        if self.is_win_t == False:
            self.win_t.pack(fill="both", expand=True)
            self.is_win_t = True
            self.start_menu.place_forget()
            self.is_start_menu_on = False
            # --- [AI START]: запуск shell.py как дочернего процесса и потока чтения ---
            self.shell_proc = subprocess.Popen(
                [sys.executable, "-u", str(KERNEL_DIR / "shell.py")],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
            )
            threading.Thread(target=self.read_shell_output, daemon=True).start()
            # --- [AI END] ---

        else:
            self.win_t.pack_forget()
            self.is_win_t = False
            if hasattr(self, "shell_proc") and self.shell_proc: #AI, как я понял - отключает процесс shell.py при закрытии терминала в de
                self.shell_proc.terminate()
            self.t_out["state"] = "normal"
            self.t_out.delete("1.0", "end")
            self.t_out["state"] = "disabled"

    def calc_open_close(self):
        if self.is_win_c == False:
            self.calc_f.place(x=100, y=60, width=280, height=380)
            self.calc_f.lift()
            #self.calc_f.pack(fill="both", expand=True)   - full screen
            self.is_win_c = True
            self.start_menu.place_forget()
            self.is_start_menu_on = False
        else:
            self.calc_f.place_forget()
            self.is_win_c = False
    
    def calc_click(self, char):
        current = self.entry_result.get()
        self.entry_result["state"] = "normal"
        self.entry_result.delete(0, "end")

        if char == "C":
            pass
        elif char == "=":
            allowed = set("0123456789+-*/. ")
            if current and set(current) <= allowed:
                try:
                    self.entry_result.insert(0, str(eval(current)))
                except Exception:
                    self.entry_result.insert(0, "Error")
        else:
            self.entry_result.insert(0, current + char)

        self.entry_result["state"] = "readonly"

    def run_cmd(self, event=None):
        cmd = self.t_in.get()
        self.t_in.delete(0, "end")
        # --- [AI START]: отправка введённой строки в stdin процесса shell.py ---
        self.append_terminal(cmd + "\n")
        if self.shell_proc and self.shell_proc.poll() is None:
            if cmd.strip() == "clear":
                self.t_out["state"] = "normal"
                self.t_out.delete("1.0", "end")
                self.t_out["state"] = "disabled"
                self.shell_proc.stdin.write("\n")
            else:
                self.shell_proc.stdin.write(cmd + "\n")
            self.shell_proc.stdin.flush()
        # --- [AI END] ---

    # --- [AI START]: фоновое чтение вывода shell.py и очистка ANSI-кодов цвета ---
    def read_shell_output(self):
        while self.shell_proc and self.shell_proc.poll() is None:
            chunk = self.shell_proc.stdout.read(1)
            if not chunk:
                break
            self.root.after(0, self.append_terminal, chunk)

    def append_terminal(self, text):
        self._ansi_buf += text
        if "\x1b" in self._ansi_buf:
            last_esc = self._ansi_buf.rfind("\x1b")
            tail = self._ansi_buf[last_esc:]
            if not re.match(r"^\x1b\[[0-9;]*[A-Za-z]", tail):
                ready = self._ansi_buf[:last_esc]
                self._ansi_buf = tail
            else:
                ready = self._ansi_buf
                self._ansi_buf = ""
        else:
            ready = self._ansi_buf
            self._ansi_buf = ""

        clean = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", ready)
        if clean:
            self.t_out["state"] = "normal"
            self.t_out.insert("end", clean)
            self.t_out["state"] = "disabled"
            self.t_out.see("end")

            last_line = self.t_out.get("end-2l", "end-1c")
            match = re.search(r"([a-zA-Z0-9_-]+)@" + re.escape(self.kernel.hostname) + r"\s+\S+:", last_line)
            if match:
                self.kernel.usr_now = match.group(1)
    # --- [AI END] ---

    def update_updatable_widgets(self):
        now = datetime.datetime.now().strftime("%H:%M:%S")
        self.time_lbl.config(text=now)
        hostname = (ROOT_DIR / "config" / "hostname.quick").read_text(encoding="utf-8").strip()
        self.usr_lbl.config(text=f"{self.kernel.usr_now}@{hostname}")

        w = self.desktop.winfo_width()
        h = self.desktop.winfo_height()
        if w <= 1 or h <= 1:
            w = 1280
            h = 684 #684 потому что 720-34(высота таскбара)
        
        wp_cfg = ROOT_DIR / "config" / "wallpaper.quick"
        if wp_cfg.exists():
            wp_name = wp_cfg.read_text(encoding="utf-8").strip()
            wp_path = ROOT_DIR / "home" / self.kernel.usr_now / "wallpapers" / wp_name
            current_state = (wp_path, w, h)
            if wp_path.exists():
                if not self._last_wp_state == current_state:
                    if not HAS_PIL:
                        self.bg_img = tk.PhotoImage(file=str(wp_path))
                        self.bg.config(image=self.bg_img)
                        self._last_wp_state = current_state
                    else:
                        img = Image.open(wp_path)
                        img = img.resize((w, h), Image.Resampling.LANCZOS)
                        self.bg_img = ImageTk.PhotoImage(img)
                        self.bg.config(image=self.bg_img)
                        self._last_wp_state = current_state
            else:
                self.bg_img = None
                self.bg.config(image="", bg="#181825")
                self._last_wp_state = None

        self.root.after(1000, self.update_updatable_widgets)

if __name__ == "__main__":
    de = QuickDE()
