
import sys

try:
    import qrcode  # pyright: ignore[reportMissingModuleSource]
except ModuleNotFoundError:
    print("Missing dependency: install it with 'python -m pip install qrcode[pil]'")
    sys.exit(1)

text = input("Enter a website URL or text: ")

qr = qrcode.make(text)
qr.save("my_qr.png")

print("QR Code generated successfully!")
print("Saved as my_qr.png")
