import os
import shutil
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


# -------------------- File extensions --------------------

# Images
images = [
    "jpg", "jpeg", "png", "gif", "bmp", "webp",
    "tiff", "tif", "heic", "heif", "svg", "ico",
    "raw", "cr2", "nef", "arw"
]

# Videos
videos = [
    "mp4", "mkv", "avi", "mov", "wmv",
    "flv", "webm", "mpeg", "mpg", "3gp", "m4v"
]

# Audio
audioes = [
    "mp3", "wav", "aac", "ogg", "flac",
    "wma", "m4a", "aiff", "alac", "mid", "midi"
]

# Documents (text & office)
documents = [
    "txt", "pdf", "rtf", "odt",
    "doc", "docx", "dot", "dotx"
]

# Excel / tabular data
excel_files = [
    "xls", "xlsx", "xlsm", "csv", "ods"
]

# PowerPoint
powerpoints = [
    "ppt", "pptx", "pptm", "odp"
]

# Email files
emails = [
    "eml", "msg"
]

# Data / structured files
data_files = [
    "json", "xml", "yaml", "yml",
    "log", "ini", "cfg", "conf"
]

# Archives / compressed files
archives = [
    "zip", "rar", "7z", "tar", "gz",
    "bz2", "xz", "iso", "cab"
]

# Executables / installers (Windows)
executables = [
    "exe", "msi", "msix", "appx",
    "bat", "cmd", "ps1", "vbs"
]

# Shortcuts
shortcuts = [
    "lnk", "url"
]

# System files
system_files = [
    "dll", "sys", "drv", "dat", "tmp"
]

# Games
games = [
    "sav", "game", "pak", "rom"
]

# Programming files
programming = [
    "py", "js", "html", "css", "php",
    "java", "c", "cpp", "cs", "go", "rs"
]

# Design & graphics
design = [
    "psd", "ai", "xd", "fig", "sketch", "blend"
]

# Mobile / backup
mobile_backups = [
    "apk", "ipa", "obb", "ab", "backup"
]

# Database / projects / diagrams
databases = ["accdb", "mdb"]
projects = ["mpp"]
diagrams = ["vsdx"]


# -------------------- Original sorting logic --------------------

def sort_folder(folder):
    os.chdir(folder)
    files = [
        f for f in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, f))
    ]

    for i in files:
        if i.split(".")[-1] in images:
            if os.path.isdir("images"):
                shutil.move(i, "images")
            else:
                os.mkdir("images")
                shutil.move(i, "images")
        elif i.split(".")[-1] in videos:
            if os.path.isdir("videos"):
                shutil.move(i, "videos")
            else:
                os.mkdir("videos")
                shutil.move(i, "videos")
        elif i.split(".")[-1] in audioes:
            if os.path.isdir("audioes"):
                shutil.move(i, "audioes")
            else:
                os.mkdir("audioes")
                shutil.move(i, "audioes")
        elif i.split(".")[-1] in documents:
            if os.path.isdir("documents"):
                shutil.move(i, "documents")
            else:
                os.mkdir("documents")
                shutil.move(i, "documents")
        elif i.split(".")[-1] in excel_files:
            if os.path.isdir("excel_files"):
                shutil.move(i, "excel_files")
            else:
                os.mkdir("excel_files")
                shutil.move(i, "excel_files")
        elif i.split(".")[-1] in powerpoints:
            if os.path.isdir("powerpoints"):
                shutil.move(i, "powerpoints")
            else:
                os.mkdir("powerpoints")
                shutil.move(i, "powerpoints")
        elif i.split(".")[-1] in emails:
            if os.path.isdir("emails"):
                shutil.move(i, "emails")
            else:
                os.mkdir("emails")
                shutil.move(i, "emails")
        elif i.split(".")[-1] in data_files:
            if os.path.isdir("data_files"):
                shutil.move(i, "data_files")
            else:
                os.mkdir("data_files")
                shutil.move(i, "data_files")
        elif i.split(".")[-1] in archives:
            if os.path.isdir("archives"):
                shutil.move(i, "archives")
            else:
                os.mkdir("archives")
                shutil.move(i, "archives")
        elif i.split(".")[-1] in executables:
            if os.path.isdir("executables"):
                shutil.move(i, "executables")
            else:
                os.mkdir("executables")
                shutil.move(i, "executables")
        elif i.split(".")[-1] in shortcuts:
            if os.path.isdir("shortcuts"):
                shutil.move(i, "shortcuts")
            else:
                os.mkdir("shortcuts")
                shutil.move(i, "shortcuts")
        elif i.split(".")[-1] in system_files:
            if os.path.isdir("system_files"):
                shutil.move(i, "system_files")
            else:
                os.mkdir("system_files")
                shutil.move(i, "system_files")
        elif i.split(".")[-1] in games:
            if os.path.isdir("games"):
                shutil.move(i, "games")
            else:
                os.mkdir("games")
                shutil.move(i, "games")
        elif i.split(".")[-1] in programming:
            if os.path.isdir("programming"):
                shutil.move(i, "programming")
            else:
                os.mkdir("programming")
                shutil.move(i, "programming")
        elif i.split(".")[-1] in design:
            if os.path.isdir("design"):
                shutil.move(i, "design")
            else:
                os.mkdir("design")
                shutil.move(i, "design")
        elif i.split(".")[-1] in mobile_backups:
            if os.path.isdir("mobile_backups"):
                shutil.move(i, "mobile_backups")
            else:
                os.mkdir("mobile_backups")
                shutil.move(i, "mobile_backups")
        elif i.split(".")[-1] in databases:
            if os.path.isdir("databases"):
                shutil.move(i, "databases")
            else:
                os.mkdir("databases")
                shutil.move(i, "databases")
        elif i.split(".")[-1] in projects:
            if os.path.isdir("projects"):
                shutil.move(i, "projects")
            else:
                os.mkdir("projects")
                shutil.move(i, "projects")
        elif i.split(".")[-1] in diagrams:
            if os.path.isdir("diagrams"):
                shutil.move(i, "diagrams")
            else:
                os.mkdir("diagrams")
                shutil.move(i, "diagrams")

    return len(files)


# -------------------- GUI --------------------

BG = "#101827"
PANEL = "#182438"
ACCENT = "#6C8CFF"
TEXT = "#F3F6FC"
MUTED = "#9AA9C0"
GREEN = "#39D98A"


class SorterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SORTER  |  File Organizer")
        self.root.geometry("650x430")
        self.root.minsize(570, 400)
        self.root.configure(bg=BG)

        self.folder_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Choose a folder to get started.")
        self._build_ui()

    def _build_ui(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Sort.Horizontal.TProgressbar",
            troughcolor="#26364D",
            background=ACCENT,
            bordercolor="#26364D",
            lightcolor=ACCENT,
            darkcolor=ACCENT,
        )

        main = tk.Frame(self.root, bg=BG, padx=38, pady=30)
        main.pack(fill="both", expand=True)

        header = tk.Frame(main, bg=BG)
        header.pack(fill="x")

        tk.Label(
            header, text="SORTER", bg=BG, fg=TEXT,
            font=("Segoe UI", 25, "bold")
        ).pack(anchor="w")

        tk.Label(
            header, text="A cleaner space starts with organized files.",
            bg=BG, fg=MUTED, font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(3, 0))

        card = tk.Frame(
            main, bg=PANEL, padx=24, pady=23,
            highlightthickness=1, highlightbackground="#293A53"
        )
        card.pack(fill="x", pady=(28, 0))

        tk.Label(
            card, text="DESTINATION FOLDER", bg=PANEL, fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        path_row = tk.Frame(card, bg=PANEL)
        path_row.pack(fill="x", pady=(10, 0))

        self.path_entry = tk.Entry(
            path_row, textvariable=self.folder_var,
            bg="#111C2D", fg=TEXT, insertbackground=TEXT,
            relief="flat", font=("Segoe UI", 10),
            highlightthickness=1, highlightbackground="#344762",
            highlightcolor=ACCENT
        )
        self.path_entry.pack(side="left", fill="x", expand=True, ipady=11, padx=(0, 10))

        self.browse_btn = tk.Button(
            path_row, text="Browse", command=self.browse_folder,
            bg="#2A3B58", fg=TEXT, activebackground="#3A5075",
            activeforeground=TEXT, relief="flat", bd=0,
            font=("Segoe UI", 9, "bold"), cursor="hand2",
            padx=17, pady=10
        )
        self.browse_btn.pack(side="right")

        self.start_btn = tk.Button(
            main, text="  ORGANIZE FILES  ➜",
            command=self.start_sorting,
            bg=ACCENT, fg="#FFFFFF", activebackground="#5578F0",
            activeforeground="#FFFFFF", relief="flat", bd=0,
            font=("Segoe UI", 10, "bold"), cursor="hand2",
            pady=14
        )
        self.start_btn.pack(fill="x", pady=(20, 0))

        self.progress = ttk.Progressbar(
            main, mode="indeterminate", style="Sort.Horizontal.TProgressbar"
        )
        self.progress.pack(fill="x", pady=(22, 0))

        status_panel = tk.Frame(main, bg=BG)
        status_panel.pack(fill="x", pady=(15, 0))

        self.status_label = tk.Label(
            status_panel, textvariable=self.status_var,
            bg=BG, fg=MUTED, font=("Segoe UI", 10)
        )
        self.status_label.pack(side="left")

        tk.Label(
            status_panel, text="POWERED BY PYTHON",
            bg=BG, fg="#60718B", font=("Segoe UI", 8, "bold")
        ).pack(side="right")

        tk.Label(
            main,
            text="Files are sorted into folders by their file extensions.",
            bg=BG, fg="#71819A", font=("Segoe UI", 8)
        ).pack(anchor="w", side="bottom", pady=(18, 0))

    def browse_folder(self):
        folder = filedialog.askdirectory(title="Select destination folder")
        if folder:
            self.folder_var.set(folder)
            self.status_var.set("Folder selected. Ready to organize.")

    def start_sorting(self):
        folder = self.folder_var.get().strip()

        if not folder:
            messagebox.showwarning("Folder required", "Please choose a folder first.")
            return

        if not os.path.isdir(folder):
            messagebox.showerror("Invalid folder", "The selected folder does not exist.")
            return

        self.start_btn.config(state="disabled", text="  ORGANIZING...")
        self.browse_btn.config(state="disabled")
        self.path_entry.config(state="disabled")
        self.status_var.set("Organizing your files...")
        self.status_label.config(fg=MUTED)
        self.progress.start(12)

        threading.Thread(
            target=self._sort_worker, args=(folder,), daemon=True
        ).start()

    def _sort_worker(self, folder):
        try:
            count = sort_folder(folder)
            self.root.after(0, self._sort_finished, count, None)
        except Exception as error:
            self.root.after(0, self._sort_finished, 0, str(error))

    def _sort_finished(self, count, error):
        self.progress.stop()
        self.start_btn.config(state="normal", text="  ORGANIZE FILES  ➜")
        self.browse_btn.config(state="normal")
        self.path_entry.config(state="normal")

        if error:
            self.status_var.set("Something went wrong.")
            self.status_label.config(fg="#FF7777")
            messagebox.showerror("Sorting failed", error)
        else:
            self.status_var.set(f"DONE  •  {count} file(s) checked")
            self.status_label.config(fg=GREEN)
            messagebox.showinfo("Completed", "DONE")


if __name__ == "__main__":
    root = tk.Tk()
    app = SorterApp(root)
    root.mainloop()
