import os
from PIL import Image, ImageDraw, ImageFont

# Lähdekansio, jossa alkuperäiset kuvakaappaukset ovat:
SRC_DIR = r"E:\Theme studio\Kuva ohjeet"

# Kohdekansio, johon valmiit tekstitetyt ohjekuvat tallennetaan:
DEST_DIR = r"E:\Theme studio\Kuvaohjeet"
os.makedirs(DEST_DIR, exist_ok=True)

GUIDES = [
    (
        "Ekasivu.png",
        "01_Theme_and_Taskbar.png",
        "1. Theme, Taskbar & Explorer  |  Teema, tehtäväpalkki & Resurssienhallinta",
        "Live Win32 Taskbar Glass (Clear/Blur/Acrylic) • Explorer Dark/Light Mode • 5-Shade Auto Palette • Font Preview • CSS/Tailwind Export"
    ),
    (
        "Kuva Galleria.png",
        "02_Image_Gallery.png",
        "2. Interactive Image Gallery  |  Interaktiivinen kuvagalleria",
        "Subfolder Support • High-Res Lightbox Preview • Extract Color Palette Without Changing Wallpaper • Send to Cursor Creator"
    ),
    (
        "folder.png",
        "03_System_Icons.png",
        "3. System Icons & Packs  |  Järjestelmäkuvakkeet & Kuvakepaketit",
        "Customize This PC, Recycle Bin & User Folder (CLSID) • Auto PNG-to-ICO Conversion • Import & Export .ZIP Icon Packs"
    ),
    (
        "kursori.png",
        "04_Cursors_and_Creator.png",
        "4. Mouse Pointers & Cursor Creator  |  Hiiriosoittimet & Kursorinluonti",
        "Apply .CUR / .ANI Pointers • Convert Any PNG/JPG into a Native .CUR Cursor (32x32–64x64) • Interactive Hotspot (X, Y) Crosshair"
    ),
    (
        "kuvakkeet folderiin.png",
        "05_Folder_Icons.png",
        "5. Custom Folder Icons (Drag & Drop)  |  Kansioiden kuvakkeet",
        "Drag & Drop Any Folder and PNG/ICO Image • Automatic Multi-Size .ICO Generation & Hidden desktop.ini Configuration"
    ),
    (
        "kuvan formaatti.png",
        "06_Batch_Image_Processing.png",
        "6. Batch Image Processing Studio  |  Kuvien massakäsittely",
        "Batch Convert Folders (PNG, JPEG, WEBP, BMP, Multi-Size ICO) • Resize & Center Crop • Auto EXIF Orientation Fix & Metadata Strip"
    ),
    (
        "profiili.png",
        "07_Profiles_and_Scheduler.png",
        "7. Theme Profiles, .ZIP Packs & Scheduler  |  Teemaprofiilit & Ajastin",
        "One-Click JSON Profiles • Export Self-Contained .ZIP Theme Packs • Automatic Day / Night Theme Switching"
    ),
]

try:
    font_title = ImageFont.truetype("segoeuib.ttf", 20)
    font_sub = ImageFont.truetype("segoeui.ttf", 14)
except Exception:
    font_title = ImageFont.load_default()
    font_sub = ImageFont.load_default()

banner_h = 74

for src_name, dst_name, title_text, sub_text in GUIDES:
    src_path = os.path.join(SRC_DIR, src_name)
    if not os.path.exists(src_path):
        print(f"⚠️ Ohitettiin (ei löytynyt): {src_path}")
        continue

    with Image.open(src_path) as im:
        im = im.convert("RGB")
        w, h = im.size

        canvas = Image.new("RGB", (w, h + banner_h), (18, 20, 28))
        canvas.paste(im, (0, banner_h))

        draw = ImageDraw.Draw(canvas)
        draw.rectangle([0, banner_h - 3, w, banner_h], fill=(0, 210, 255))
        draw.rectangle([0, 0, 6, banner_h], fill=(0, 210, 255))

        draw.text((22, 12), title_text, fill=(255, 255, 255), font=font_title)
        draw.text((22, 42), sub_text, fill=(180, 215, 230), font=font_sub)

        out_path = os.path.join(DEST_DIR, dst_name)
        canvas.save(out_path, format="PNG", optimize=True)
        print(f"✅ Valmis kuvaohje tallennettu: {out_path}")

print("\n🎉 Kaikki kuvaohjeet ovat nyt valmiina kansiossa E:\\Theme studio\\Kuvaohjeet!")