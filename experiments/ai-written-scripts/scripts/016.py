# packages: pillow
# task: resize, filter and annotate an image
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

img = Image.new("RGB", (600, 400), "navy")
draw = ImageDraw.Draw(img)
for i in range(0, 600, 40):
    draw.line([(i, 0), (600 - i, 400)], fill="gold", width=3)
draw.ellipse((200, 100, 400, 300), fill="crimson", outline="white", width=5)

font = ImageFont.load_default(size=32)
text = "Sample"
left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
draw.text(((600 - (right - left)) / 2, 20), text, font=font, fill="white")
img.save("original.png")

thumb = img.copy()
thumb.thumbnail((200, 200), Image.Resampling.LANCZOS)
thumb.save("thumb.jpg", quality=85)

blurred = img.filter(ImageFilter.GaussianBlur(4))
gray = ImageOps.grayscale(img)
bright = ImageEnhance.Brightness(img).enhance(1.4)
rotated = img.rotate(30, expand=True, fillcolor="black")

sheet = Image.new("RGB", (1200, 800))
for i, part in enumerate([img, blurred, gray.convert("RGB"), bright]):
    sheet.paste(part, ((i % 2) * 600, (i // 2) * 400))
sheet.save("sheet.png")

print(thumb.size, rotated.size, sheet.size)
