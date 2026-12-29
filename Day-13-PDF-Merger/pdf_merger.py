
import os

try:
    from importlib import import_module

    PdfWriter = import_module("pypdf").PdfWriter
except ModuleNotFoundError:
    try:
        PdfWriter = import_module("PyPDF2").PdfWriter
    except ModuleNotFoundError:
        raise ImportError(
            "Missing PDF library. Install it using: "
            "python -m pip install pypdf"
        )

writer = PdfWriter()

folder = os.path.dirname(os.path.abspath(__file__))

files = input(
    "Enter PDF file names separated by commas: "
).split(",")

for file in files:
    filename = file.strip()
    path = os.path.join(folder, filename)

    if os.path.exists(path):
        writer.append(path)
    else:
        print("File not found:", filename)
        raise SystemExit

output_path = os.path.join(folder, "merged.pdf")

writer.write(output_path)
writer.close()

print("\nPDF files merged successfully!")
print("Saved as merged.pdf")
