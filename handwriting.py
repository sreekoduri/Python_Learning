from PIL import Image, ImageDraw

text = "Hello Saisree"

img = Image.new("RGB", (600, 200), color="white")

draw = ImageDraw.Draw(img)

draw.text((50, 80), text, fill="black")

img.save("handwriting.png")

print("Image created successfully!")