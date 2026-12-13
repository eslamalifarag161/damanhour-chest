"""Extract the hospital logo embedded in app.py and build the gateway icons."""
import base64, io, re, pathlib
from PIL import Image

APP = pathlib.Path(r"C:\Users\PC\Desktop\HOSPITAL SYSTEM\Hospital_System\app.py")
OUT = pathlib.Path(__file__).resolve().parent.parent

src = APP.read_text(encoding="utf-8")
m = re.search(r'"logo\.png":\s*"([A-Za-z0-9+/=]+)"', src)
logo = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert("RGBA")
print("logo size:", logo.size)


def icon(size, pad_ratio, path):
    # white rounded tile + logo centred (works for "maskable" too)
    canvas = Image.new("RGBA", (size, size), (255, 255, 255, 255))
    inner = int(size * (1 - 2 * pad_ratio))
    lg = logo.resize((inner, inner), Image.LANCZOS)
    off = (size - inner) // 2
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    layer.paste(lg, (off, off), lg)  # negative offset = crop the logo's own margin
    canvas.alpha_composite(layer)
    canvas.convert("RGB").save(OUT / path, optimize=True)


# the logo already has a white margin of its own, so little extra padding is needed
icon(192, 0.03, "icon-192.png")
icon(512, 0.03, "icon-512.png")
icon(512, 0.12, "icon-maskable-512.png")
icon(180, 0.03, "apple-touch-icon.png")
icon(48, 0.0, "favicon.png")
print("icons written to", OUT)
