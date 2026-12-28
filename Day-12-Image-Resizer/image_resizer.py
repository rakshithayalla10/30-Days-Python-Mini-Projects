
from PIL import Image

image_path = input("Enter image path: ").strip().strip('"')
width = int(input("Enter new width: "))
height = int(input("Enter new height: "))

image = Image.open(image_path)
resized_image = image.resize((width, height))

resized_image.save("resized_image.jpg")

print("Image resized successfully!")
print("Saved as resized_image.jpg")
