import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import shutil
from PIL import Image, ImageTk

file_extensions = {
    "images": ["png", "jpg", "jpeg", "gif", "bmp", "tiff", "tif", "webp", "svg", "ico", "heic", "heif", "raw", "arw", "cr2", "nef", "orf", "psd", "ai", "eps"],
    "videos": ["mp4", "mkv", "avi", "mov", "wmv", "flv", "webm", "m4v", "mpeg", "mpg", "3gp", "ts", "mts", "vob"],
    "audio": ["mp3", "wav", "flac", "aac", "ogg", "wma", "m4a", "aiff", "alac", "opus", "amr", "mid", "midi"],
    "documents": ["pdf", "doc", "docx", "txt", "rtf", "odt", "xls", "xlsx", "ppt", "pptx", "csv", "html", "htm", "xml", "json", "yaml", "yml"],
    "archives": ["zip", "rar", "7z", "tar", "gz", "bz2", "xz", "iso", "dmg", "pkg", "deb", "rpm"],
    "executables": ["exe", "msi", "bat", "sh", "cmd", "app", "apk", "jar", "msu"],
    "code": ["py", "js", "html", "css", "java", "c", "cpp", "h", "hpp", "cs", "php", "rb", "go", "rs", "swift", "kt", "ts", "jsx", "tsx", "sql", "bash"],
    "fonts": ["ttf", "otf", "woff", "woff2", "eot", "dfont"],
    "3d_models": ["obj", "fbx", "stl", "dae", "blend", "max", "c4d", "3ds", "gltf", "glb"]
}

def check_extension(extension):
    for category, extensions in file_extensions.items():
        if extension.lower() in extensions:
            return category
    return "others"

def organize_files(source_path, dest_path, log_text, filter_ext="All Files ✿"):
    source = Path(source_path)
    dest = Path(dest_path)
    if not source.exists():
        messagebox.showerror("Oops!", "Source folder doesn't exist~ (✿◕‿◕)")
        return

    allowed_exts = None if filter_ext == "All Files ✿" else {filter_ext.lower()}

    count = 0
    skipped = 0
    for file in source.iterdir():
        if file.is_file():
            extension = file.suffix.replace(".", "").lower()
            if allowed_exts and extension not in allowed_exts:
                skipped += 1
                continue
            category = check_extension(extension)
            new_folder = dest / category.title() / extension.upper()
            new_folder.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file), str(new_folder / file.name))
            log_text.config(state="normal")
            log_text.insert("end", f"✿ {file.name} → {category.title()}/{extension.upper()}/\n")
            log_text.config(state="disabled")
            log_text.see("end")
            count += 1

    log_text.config(state="normal")
    if count == 0:
        log_text.insert("end", "No matching files found to organize~ ♡\n")
    else:
        if skipped:
            log_text.insert("end", f"   ({skipped} file(s) skipped by filter)\n")
        log_text.insert("end", f"\n✨ Done! {count} files organized~ ♡\n")
        messagebox.showinfo("All Done!", f"✨ {count} files organized successfully~ ♡")
    log_text.config(state="disabled")

# ── Colors ───────────────────────────────────────────────────────────────────
BG      = "#FFF0F5"
PANEL   = "#FFE4EF"
ACCENT  = "#FF6FA8"
ACCENT2 = "#FF9EC4"
DARK    = "#CC4477"
TEXT    = "#5A2040"
MUTED   = "#C987A8"
WHITE   = "#FFFFFF"

# ── Fonts ────────────────────────────────────────────────────────────────────
FONT_LABEL = ("Helvetica Rounded", 10, "bold")
FONT_ENTRY = ("Helvetica", 11)
FONT_BTN   = ("Helvetica Rounded", 10, "bold")
FONT_LOG   = ("Courier New", 9)
FONT_SMALL = ("Helvetica", 9)

win = tk.Tk()
win.title("✿ File Organizer ✿")
win.configure(bg=BG)
win.geometry("520x620")
win.resizable(False, False)

# ── Load Hello Kitty image ────────────────────────────────────────────────────
IMG_PATH = Path(__file__).parent / "kitty.png"
try:
    pil_img = Image.open(IMG_PATH).convert("RGBA")
    icon_tk = ImageTk.PhotoImage(pil_img.resize((32, 32), Image.LANCZOS))
    win.iconphoto(True, icon_tk)
    kitty_resized = pil_img.resize((120, 120), Image.LANCZOS)
    bg_layer = Image.new("RGBA", (120, 120), (255, 111, 168, 255))
    bg_layer.paste(kitty_resized, (0, 0), kitty_resized)
    kitty_photo = ImageTk.PhotoImage(bg_layer)
    has_image = True
except Exception:
    has_image = False

# ── Header ────────────────────────────────────────────────────────────────────
header_canvas = tk.Canvas(win, width=520, height=160, bg=ACCENT, highlightthickness=0)
header_canvas.pack()
for x in range(0, 520, 40):
    for y in range(0, 160, 40):
        header_canvas.create_oval(x, y, x+12, y+12, fill=ACCENT2, outline="")
if has_image:
    header_canvas.create_image(260, 75, image=kitty_photo, anchor="center")
    header_canvas.kitty_photo = kitty_photo
else:
    header_canvas.create_text(260, 75, text="🐱", font=("Helvetica", 48), fill=WHITE)
header_canvas.create_text(260, 148, text="✿ File Organizer ✿",
                           font=("Helvetica Rounded", 13, "bold"), fill=WHITE)

# ── Body ──────────────────────────────────────────────────────────────────────
body = tk.Frame(win, bg=BG, padx=24, pady=16)
body.pack(fill="both", expand=True)

all_exts = sorted({ext.upper() for exts in file_extensions.values() for ext in exts})
filter_options = ["All Files ✿"] + all_exts

def browse(entry_widget):
    path = filedialog.askdirectory()
    if path:
        entry_widget.delete(0, "end")
        entry_widget.insert(0, path)

def make_entry_row(parent):
    row = tk.Frame(parent, bg=BG)
    row.pack(fill="x")
    entry = tk.Entry(row, font=FONT_ENTRY, bg=WHITE, fg=TEXT, insertbackground=ACCENT,
                     relief="flat", bd=0, highlightthickness=2,
                     highlightcolor=ACCENT, highlightbackground=PANEL)
    entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))
    tk.Button(row, text="Browse ♡", font=FONT_BTN, bg=ACCENT2, fg=WHITE,
              relief="flat", bd=0, cursor="hand2", padx=10, pady=4,
              activebackground=ACCENT, activeforeground=WHITE,
              command=lambda e=entry: browse(e)).pack(side="right")
    return entry

# ── Source folder ─────────────────────────────────────────────────────────────
tk.Label(body, text="✿  Source Folder", font=FONT_LABEL, bg=BG, fg=DARK).pack(anchor="w", pady=(8, 2))
entry_source = make_entry_row(body)

# ── Filter row ────────────────────────────────────────────────────────────────
filter_row = tk.Frame(body, bg=BG)
filter_row.pack(fill="x", pady=(6, 2))

tk.Label(filter_row, text="Filter by extension:", font=FONT_SMALL, bg=BG, fg=MUTED).pack(side="left", padx=(0, 6))

filter_var = tk.StringVar(value="All Files ✿")

filter_display = tk.Label(
    filter_row, textvariable=filter_var,
    font=("Helvetica", 9), bg=PANEL, fg=DARK,
    padx=8, pady=3, width=12, anchor="w",
    relief="flat", highlightthickness=1, highlightbackground=ACCENT2,
    cursor="hand2"
)
filter_display.pack(side="left", padx=(0, 2))

filter_btn = tk.Button(
    filter_row, text="✿ ▾", font=("Helvetica", 9, "bold"),
    bg=ACCENT2, fg=WHITE, relief="flat", bd=0,
    cursor="hand2", padx=6, pady=3,
    activebackground=ACCENT, activeforeground=WHITE
)
filter_btn.pack(side="left")

# ── Custom scrollable dropdown ─────────────────────────────────────────────────
_popup = [None]
_outside_bind = [None]

def close_dropdown():
    if _popup[0] and _popup[0].winfo_exists():
        _popup[0].destroy()
    _popup[0] = None
    # Remove the global click binding
    if _outside_bind[0]:
        try:
            win.unbind("<Button-1>", _outside_bind[0])
        except Exception:
            pass
        _outside_bind[0] = None

def open_dropdown():
    # Toggle: close if already open
    if _popup[0] and _popup[0].winfo_exists():
        close_dropdown()
        return

    popup = tk.Toplevel(win)
    popup.overrideredirect(True)
    popup.configure(bg=ACCENT2)
    _popup[0] = popup

    # Position below the display label
    wx = filter_display.winfo_rootx()
    wy = filter_display.winfo_rooty() + filter_display.winfo_height() + 2
    popup.geometry(f"170x190+{wx}+{wy}")
    popup.lift()
    popup.attributes("-topmost", True)

    outer = tk.Frame(popup, bg=ACCENT2, padx=1, pady=1)
    outer.pack(fill="both", expand=True)

    inner = tk.Frame(outer, bg=WHITE)
    inner.pack(fill="both", expand=True)

    scrollbar = tk.Scrollbar(inner, orient="vertical", width=10)
    listbox = tk.Listbox(
        inner, yscrollcommand=scrollbar.set,
        font=("Helvetica", 9), bg=WHITE, fg=TEXT,
        selectbackground=ACCENT, selectforeground=WHITE,
        relief="flat", bd=0, activestyle="none",
        highlightthickness=0, exportselection=False
    )
    scrollbar.config(command=listbox.yview)
    scrollbar.pack(side="right", fill="y")
    listbox.pack(side="left", fill="both", expand=True)

    for opt in filter_options:
        listbox.insert("end", opt)

    # Pre-highlight current selection
    cur = filter_var.get()
    try:
        idx = filter_options.index(cur)
        listbox.selection_set(idx)
        listbox.activate(idx)
        listbox.see(idx)
    except ValueError:
        pass

    def on_select(event=None):
        sel = listbox.curselection()
        if sel:
            filter_var.set(filter_options[sel[0]])
        # Delay close slightly so value is committed first
        win.after(80, close_dropdown)

    listbox.bind("<ButtonRelease-1>", on_select)
    listbox.bind("<Return>", on_select)

    # Close when clicking anywhere outside the popup
    def on_click_outside(event):
        if not (_popup[0] and _popup[0].winfo_exists()):
            return
        px = popup.winfo_rootx()
        py = popup.winfo_rooty()
        pw = popup.winfo_width()
        ph = popup.winfo_height()
        # Also ignore clicks on the toggle button/label (they handle their own open/close)
        bx = filter_btn.winfo_rootx()
        by = filter_btn.winfo_rooty()
        bw = filter_btn.winfo_width() + filter_display.winfo_width() + 4
        bh = filter_btn.winfo_height()
        in_popup  = px <= event.x_root <= px + pw and py <= event.y_root <= py + ph
        in_toggle = bx <= event.x_root <= bx + bw and by <= event.y_root <= by + bh
        if not in_popup and not in_toggle:
            close_dropdown()

    _outside_bind[0] = win.bind("<Button-1>", on_click_outside, add="+")

filter_btn.config(command=open_dropdown)
filter_display.bind("<Button-1>", lambda e: open_dropdown())

# ── Destination folder ────────────────────────────────────────────────────────
tk.Label(body, text="✿  Destination Folder", font=FONT_LABEL, bg=BG, fg=DARK).pack(anchor="w", pady=(10, 2))
entry_dest = make_entry_row(body)

def fill_same():
    entry_dest.delete(0, "end")
    entry_dest.insert(0, entry_source.get())

tk.Button(body, text="Same as source ♡", font=FONT_SMALL, bg=PANEL, fg=DARK,
          relief="flat", bd=0, cursor="hand2", padx=8, pady=3,
          activebackground=ACCENT2, activeforeground=WHITE,
          command=fill_same).pack(anchor="e", pady=(4, 0))

# ── Divider ───────────────────────────────────────────────────────────────────
tk.Frame(body, height=1, bg=ACCENT2).pack(fill="x", pady=12)

# ── Activity log ──────────────────────────────────────────────────────────────
tk.Label(body, text="✿  Activity Log", font=FONT_LABEL, bg=BG, fg=DARK).pack(anchor="w")
log_frame = tk.Frame(body, bg=ACCENT2, bd=0)
log_frame.pack(fill="both", expand=True, pady=(4, 12))
log_text = tk.Text(log_frame, font=FONT_LOG, bg=WHITE, fg=TEXT, relief="flat",
                   bd=0, state="disabled", wrap="none",
                   highlightthickness=2, highlightcolor=ACCENT, highlightbackground=ACCENT2,
                   height=7)
log_scroll = tk.Scrollbar(log_frame, command=log_text.yview)
log_text.configure(yscrollcommand=log_scroll.set)
log_scroll.pack(side="right", fill="y")
log_text.pack(fill="both", expand=True, padx=2, pady=2)

# ── Organize button ───────────────────────────────────────────────────────────
def on_organize():
    close_dropdown()
    log_text.config(state="normal")
    log_text.delete("1.0", "end")
    log_text.config(state="disabled")
    src = entry_source.get().strip()
    dst = entry_dest.get().strip() or src
    if not src:
        messagebox.showwarning("Oops!", "Please enter a source folder~ ♡")
        return
    organize_files(src, dst, log_text, filter_var.get())

tk.Button(body, text="✨  Organize Files!  ✨", font=("Helvetica Rounded", 13, "bold"),
          bg=ACCENT, fg=WHITE, relief="flat", bd=0, cursor="hand2",
          padx=20, pady=10, activebackground=DARK, activeforeground=WHITE,
          command=on_organize).pack(fill="x")

tk.Label(win, text="Made with ♡ by Hello Kitty Organizer", font=("Helvetica", 8),
         bg=BG, fg=MUTED).pack(pady=(0, 8))

win.mainloop()