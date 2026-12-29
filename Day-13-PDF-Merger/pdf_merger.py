
from pypdf import PdfWriter
import os

writer = PdfWriter()

folder = os.path.dirname(os.path.abspath(__file__))

files = input("Enter PDF file names separated by commas: ").split(",")

for file in files:
    path = os.path.join(folder, file.strip())

    if os.path.exists(path):
        writer.append(path)
    else:
        print("File not found:", file.strip())
        exit()

writer.write(os.path.join(folder, "merged.pdf"))
writer.close()

print("PDF files merged successfully!")
print("Saved as merged.pdf")
