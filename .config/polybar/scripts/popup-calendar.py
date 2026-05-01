#!/usr/bin/env python3
# ══════════════════════════════════════════════════════════════════
#  popup-calendar.py — ~/.config/polybar/scripts/popup-calendar.py
# ══════════════════════════════════════════════════════════════════

import tkinter as tk
import calendar
import datetime
import locale
import sys
import os
import re
import subprocess

os.environ.setdefault("DISPLAY", ":0")
os.environ.setdefault("XAUTHORITY", os.path.expanduser("~/.Xauthority"))

# ── Paleta ────────────────────────────────────────────────────────
BG        = "#111111"
BG_HOV    = "#242424"
BG_HEADER = "#1e1e1e"
FG        = "#d0d0d0"
FG_DIM    = "#333333"
FG_HEAD   = "#666666"
CYAN      = "#8aabac"
TODAY_FG  = "#f0f0f0"
TODAY_BG  = "#8a3030"
WEEKEND   = "#8aabac"
BORDER    = "#2a2a2a"
ARROW_FG  = "#8aabac"
ARROW_HOV = "#f0f0f0"
FONT      = "JetBrains Mono"

try:
    locale.setlocale(locale.LC_TIME, "pt_BR.UTF-8")
except Exception:
    pass

PIDFILE = "/tmp/polybar-calendar.pid"
BAR_H   = 26
WIN_W   = 224
WIN_H   = 212

# ── Toggle ────────────────────────────────────────────────────────
if "--toggle" in sys.argv:
    if os.path.exists(PIDFILE):
        try:
            with open(PIDFILE) as f:
                pid = int(f.read().strip())
            os.kill(pid, 9)
            os.remove(PIDFILE)
            sys.exit(0)
        except Exception:
            try:
                os.remove(PIDFILE)
            except Exception:
                pass

with open(PIDFILE, "w") as f:
    f.write(str(os.getpid()))


# ── Detectar monitor pelo cursor e centralizar ───────────────────
def get_popup_position():
    """
    1. Pega posição do cursor via xdotool
    2. Descobre qual monitor o cursor está
    3. Retorna X centralizado no monitor, Y logo abaixo da barra
    """
    try:
        # Posição do cursor
        out = subprocess.check_output(
            ["xdotool", "getmouselocation"], env=os.environ
        ).decode()
        mx = int(re.search(r"x:(\d+)", out).group(1))
        my = int(re.search(r"y:(\d+)", out).group(1))
    except Exception:
        mx, my = 0, 0

    try:
        xr = subprocess.check_output(
            ["xrandr", "--query"], env=os.environ
        ).decode()
        # Exemplo: "DP-1 connected primary 1920x1080+0+0"
        for line in xr.splitlines():
            if " connected" not in line:
                continue
            m = re.search(r"(\d+)x(\d+)\+(\d+)\+(\d+)", line)
            if not m:
                continue
            mw = int(m.group(1))
            mh = int(m.group(2))
            ox = int(m.group(3))
            oy = int(m.group(4))
            # Cursor dentro deste monitor?
            if ox <= mx < ox + mw and oy <= my < oy + mh:
                pos_x = ox + (mw - WIN_W) // 2
                pos_y = oy + BAR_H
                return pos_x, pos_y
    except Exception:
        pass

    # Fallback: centro da tela primária
    return (1920 - WIN_W) // 2, BAR_H


POS_X, POS_Y = get_popup_position()


# ── Classe do calendário ─────────────────────────────────────────
class CalendarPopup(tk.Tk):
    def __init__(self):
        super().__init__()

        today      = datetime.date.today()
        self.year  = today.year
        self.month = today.month
        self.today = today

        self.overrideredirect(True)
        self.wm_attributes("-topmost", True)
        self.configure(bg=BORDER)
        self.geometry(f"{WIN_W}x{WIN_H}+{POS_X}+{POS_Y}")
        self.resizable(False, False)

        self.bind("<Escape>", lambda e: self._quit())

        self.main = tk.Frame(self, bg=BG)
        self.main.pack(fill="both", expand=True, padx=1, pady=1)

        self._build()
        self.after(150, self._grab_focus)

    def _grab_focus(self):
        self.focus_force()
        self.grab_set_global()
        self.bind("<ButtonPress>", self._on_click_outside)

    def _on_click_outside(self, event):
        # Clique dentro da janela: deixar passar
        wx = self.winfo_rootx()
        wy = self.winfo_rooty()
        ww = self.winfo_width()
        wh = self.winfo_height()
        if wx <= event.x_root <= wx + ww and wy <= event.y_root <= wy + wh:
            return
        self._quit()

    def _quit(self):
        try:
            os.remove(PIDFILE)
        except Exception:
            pass
        self.destroy()

    def _build(self):
        for w in self.main.winfo_children():
            w.destroy()

        # ── Header: ◄ Mês ► | ◄ Ano ► ───────────────────────────
        hdr = tk.Frame(self.main, bg=BG_HEADER)
        hdr.pack(fill="x")

        def arrow(parent, text, cmd):
            b = tk.Label(parent, text=text, bg=BG_HEADER, fg=ARROW_FG,
                         font=(FONT, 9), cursor="hand2", padx=6, pady=5)
            b.pack(side="left")
            b.bind("<Button-1>", lambda e: cmd())
            b.bind("<Enter>",    lambda e: b.config(fg=ARROW_HOV))
            b.bind("<Leave>",    lambda e: b.config(fg=ARROW_FG))
            return b

        arrow(hdr, "◄", lambda: self._nav(-1))

        month_name = datetime.date(self.year, self.month, 1).strftime("%B").capitalize()
        tk.Label(hdr, text=month_name, bg=BG_HEADER, fg=FG,
                 font=(FONT, 9, "bold"), pady=5).pack(side="left", expand=True)

        arrow(hdr, "►", lambda: self._nav(1))

        tk.Label(hdr, text="|", bg=BG_HEADER, fg=BORDER,
                 font=(FONT, 9), pady=5).pack(side="left")

        arrow(hdr, "◄", lambda: self._nav_year(-1))

        tk.Label(hdr, text=str(self.year), bg=BG_HEADER, fg=FG,
                 font=(FONT, 9, "bold"), padx=3, pady=5).pack(side="left")

        arrow(hdr, "►", lambda: self._nav_year(1))

        # ── Divisória ────────────────────────────────────────────
        tk.Frame(self.main, bg=BORDER, height=1).pack(fill="x")

        # ── Grid de dias ─────────────────────────────────────────
        grid = tk.Frame(self.main, bg=BG, padx=5, pady=4)
        grid.pack(fill="both", expand=True)

        DAYS = ["se", "te", "qr", "qi", "sx", "sá", "do"]
        for col, d in enumerate(DAYS):
            tk.Label(grid, text=d, bg=BG,
                     fg=WEEKEND if col >= 5 else FG_HEAD,
                     font=(FONT, 8), width=3, anchor="center"
                     ).grid(row=0, column=col, padx=1, pady=(0, 2))

        tk.Frame(grid, bg=BORDER, height=1
                 ).grid(row=1, column=0, columnspan=7,
                        sticky="ew", pady=(0, 3), padx=2)

        calendar.setfirstweekday(0)
        weeks = calendar.monthcalendar(self.year, self.month)

        for row, week in enumerate(weeks, start=2):
            for col, day in enumerate(week):
                is_today   = (day == self.today.day
                              and self.month == self.today.month
                              and self.year  == self.today.year)
                is_weekend = col >= 5
                is_empty   = day == 0

                if is_empty:
                    txt, fg, bg, fw = "", FG_DIM, BG, (FONT, 9)
                elif is_today:
                    txt, fg, bg, fw = str(day), TODAY_FG, TODAY_BG, (FONT, 9, "bold")
                elif is_weekend:
                    txt, fg, bg, fw = str(day), WEEKEND, BG, (FONT, 9)
                else:
                    txt, fg, bg, fw = str(day), FG, BG, (FONT, 9)

                cell = tk.Label(grid, text=txt, bg=bg, fg=fg,
                                font=fw, width=3, anchor="center", pady=3)
                cell.grid(row=row, column=col, padx=1, pady=1)

                if not is_empty and not is_today:
                    orig = bg
                    cell.bind("<Enter>", lambda e, c=cell: c.config(bg=BG_HOV))
                    cell.bind("<Leave>", lambda e, c=cell, b=orig: c.config(bg=b))

    def _nav(self, d):
        self.month += d
        if self.month > 12:
            self.month, self.year = 1, self.year + 1
        elif self.month < 1:
            self.month, self.year = 12, self.year - 1
        self._build()

    def _nav_year(self, d):
        self.year += d
        self._build()


if __name__ == "__main__":
    app = CalendarPopup()
    app.mainloop()
    try:
        os.remove(PIDFILE)
    except Exception:
        pass
