import os
import webbrowser
import sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

# -------------------------------------------------
# PORTABLE BASE DIRECTORY
# -------------------------------------------------
BASE_DIR = Path(sys.executable).parent if getattr(sys, "frozen", False) else Path(__file__).parent


PDF_FOLDER = BASE_DIR / "pdfs"
ICON_PATH = BASE_DIR / "icon.ico"

PDF_FOLDER.mkdir(exist_ok=True)

# ---------------- ORIGINAL LOGIC (UNCHANGED) ----------------
def show_pdf(folder):
    pdf_files = []
    for root, _, files in os.walk(folder):
        for file in files:
            if file.lower().endswith(".pdf"):
                pdf_files.append(os.path.join(root, file))
    return pdf_files


def open_pdf(pdf_path):
    pdf_path = Path(pdf_path)

    if pdf_path.exists():
        webbrowser.open(pdf_path.resolve().as_uri())
    else:
        messagebox.showerror("Error", "PDF not found")


def rename_pdf(old_name, new_name):
    old_path = PDF_FOLDER / old_name
    new_path = PDF_FOLDER / new_name
    if old_path.exists():
        os.rename(old_path, new_path)
        messagebox.showinfo("Success", "PDF renamed successfully")
    else:
        messagebox.showerror("Error", "PDF not found")

def merge_pdf(pdf_list, output_name):
    writer = PdfWriter()
    for pdf in pdf_list:
        reader = PdfReader(pdf)
        for page in reader.pages:
            writer.add_page(page)

    output_file = PDF_FOLDER / output_name
    with open(output_file, "wb") as f:
        writer.write(f)

def delete_pdf(pdf_name):
    pdf_path = PDF_FOLDER / pdf_name
    if pdf_path.exists():
        pdf_path.unlink()
        messagebox.showinfo("Deleted", "PDF deleted successfully")
    else:
        messagebox.showerror("Error", "PDF not found")

# ---------------- GUI FUNCTIONS ----------------
def gui_show_pdfs():
    folder = filedialog.askdirectory(title="Select Folder to Search PDFs")
    if not folder:
        return

    pdfs = show_pdf(folder)

    if not pdfs:
        messagebox.showinfo("PDFs", "No PDFs found in selected folder")
    else:
        messagebox.showinfo(
            "PDFs Found",
            "\n".join(pdfs)
        )


def gui_open_pdf():
    pdf = filedialog.askopenfilename(
        title="Select PDF",
        filetypes=[("PDF Files", "*.pdf")]
    )
    if pdf:
        open_pdf(pdf)


def gui_rename_pdf():
    # Step 1: Select PDF file
    pdf_path = filedialog.askopenfilename(
        title="Select PDF to Rename",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if not pdf_path:
        return

    pdf_path = Path(pdf_path)

    # Step 2: Ask for new name
    new_name = simpledialog.askstring(
        "Rename PDF",
        "Enter new PDF name (with .pdf):",
        parent=root
    )

    if not new_name:
        return

    new_path = pdf_path.parent / new_name

    try:
        os.rename(pdf_path, new_path)
        messagebox.showinfo("Success", "PDF renamed successfully")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def gui_merge_pdf():
    files = filedialog.askopenfilenames(
        title="Select PDFs to merge",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if len(files) < 2:
        messagebox.showerror("Error", "Select at least 2 PDFs")
        return

    output = filedialog.asksaveasfilename(
        title="Save merged PDF",
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if not output:
        return

    try:
        writer = PdfWriter()
        for pdf in files:
            reader = PdfReader(pdf)
            for page in reader.pages:
                writer.add_page(page)

        with open(output, "wb") as f:
            writer.write(f)

        messagebox.showinfo("Success", "PDFs merged successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))

def gui_delete_pdf():
    pdf = simpledialog.askstring("Delete PDF", "Enter PDF name to delete:")
    if pdf and messagebox.askyesno("Confirm", "Are you sure?"):
        delete_pdf(pdf)

# ---------------- GUI WINDOW ----------------
root = tk.Tk()
root.title("PDF Management System")
root.geometry("520x420")
root.resizable(False, False)
root.configure(bg="#f4f6f8")

if ICON_PATH.exists():
    root.iconbitmap(ICON_PATH)

FONT_TITLE = ("Segoe UI", 16, "bold")
FONT_BTN = ("Segoe UI", 11, "bold")

tk.Label(root, text="PDF Management System", font=FONT_TITLE, bg="#f4f6f8").pack(pady=20)

frame = tk.Frame(root, bg="#f4f6f8")
frame.pack()

btn_style = dict(width=25, pady=8, font=FONT_BTN)

tk.Button(frame, text="Show PDFs", command=gui_show_pdfs, **btn_style).pack(pady=5)
tk.Button(frame, text="Open PDF", command=gui_open_pdf, **btn_style).pack(pady=5)
tk.Button(frame, text="Rename PDF", command=gui_rename_pdf, **btn_style).pack(pady=5)
tk.Button(frame, text="Merge PDFs", command=gui_merge_pdf, **btn_style).pack(pady=5)
tk.Button(frame, text="Delete PDF", command=gui_delete_pdf, **btn_style).pack(pady=5)

tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    bg="#d9534f",
    fg="white",
    font=("Segoe UI", 10),
    padx=20
).pack(pady=25)

tk.Label(
    root,
    text="Portable Professional PDF Tool",
    font=("Segoe UI", 9),
    bg="#f4f6f8",
    fg="#666"
).pack(side="bottom", pady=10)

root.mainloop()
