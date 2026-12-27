
import qrcode

text = input("Enter a website URL or text: ")

qr = qrcode.make(text)
qr.save("my_qr.png")

print("QR Code generated successfully!")
print("Saved as my_qr.png")
