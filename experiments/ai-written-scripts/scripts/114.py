# packages: qrcode pillow
# task: generate QR codes
import io

import qrcode
from PIL import Image
from qrcode.constants import ERROR_CORRECT_H
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer
from qrcode.image.svg import SvgPathImage

simple = qrcode.make("https://example.com")
simple.save("simple.png")

qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_H, box_size=10, border=4)
qr.add_data("WIFI:T:WPA;S:HomeNet;P:password123;;")
qr.make(fit=True)
colored = qr.make_image(fill_color="darkblue", back_color="white").convert("RGB")

logo = Image.new("RGB", (60, 60), "orange")
pos = ((colored.width - logo.width) // 2, (colored.height - logo.height) // 2)
colored.paste(logo, pos)
colored.save("wifi.png")

rounded = qr.make_image(image_factory=StyledPilImage, module_drawer=RoundedModuleDrawer())
rounded.save("rounded.png")

svg = qrcode.make("hello svg", image_factory=SvgPathImage)
svg.save("code.svg")

buffer = io.StringIO()
qr.print_ascii(out=buffer)
print(buffer.getvalue())
print("version:", qr.version, "size:", colored.size)
