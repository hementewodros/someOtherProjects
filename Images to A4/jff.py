import os
from pathlib import Path
from PIL import Image
from reportlab.lib.pagesizes import landscape, A4
from reportlab.pdfgen import canvas

# === CONFIGURATION ===
desktop_path = Path.home() / "Desktop"
INPUT_FOLDER = desktop_path / "images"
OUTPUT_FOLDER = desktop_path / "output"
OUTPUT_PDF_NAME = "combined_images.pdf"

# Switch to landscape A4 (instead of portrait)
A4_WIDTH, A4_HEIGHT = landscape(A4)  # Landscape orientation

def get_image_files(folder):
    return sorted([
        f for f in os.listdir(folder)
        if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))
    ])

def resize_image_to_fit(image, max_width, max_height):
    # Resize while keeping aspect ratio within max bounds
    original_width, original_height = image.size
    ratio = min(max_width / original_width, max_height / original_height)
    new_size = (int(original_width * ratio), int(original_height * ratio))
    return image.resize(new_size, Image.Resampling.LANCZOS)

def draw_centered_image(c, img, box_x, box_y, box_w, box_h):
    """Draws an image centered in the given box on the canvas."""
    resized = resize_image_to_fit(img, box_w, box_h)
    x = box_x + (box_w - resized.width) / 2
    y = box_y + (box_h - resized.height) / 2
    c.drawInlineImage(resized, x, y, resized.width, resized.height)

def combine_images_to_pdf(image_paths, output_pdf_path):
    c = canvas.Canvas(str(output_pdf_path), pagesize=landscape(A4))

    for i in range(0, len(image_paths), 2):
        c.setPageSize(landscape(A4))

        # Left image box (half of the A4 width)
        box1_x = 0
        box1_y = 0
        box1_w = A4_WIDTH / 2
        box1_h = A4_HEIGHT

        # Right image box (half of the A4 width)
        box2_x = A4_WIDTH / 2
        box2_y = 0
        box2_w = A4_WIDTH / 2
        box2_h = A4_HEIGHT

        # Load and draw left image
        img1_path = INPUT_FOLDER / image_paths[i]
        img1 = Image.open(img1_path)
        draw_centered_image(c, img1, box1_x, box1_y, box1_w, box1_h)

        # Load and draw right image, if exists
        if i + 1 < len(image_paths):
            img2_path = INPUT_FOLDER / image_paths[i + 1]
            img2 = Image.open(img2_path)
            draw_centered_image(c, img2, box2_x, box2_y, box2_w, box2_h)

        c.showPage()

    c.save()

def main():
    OUTPUT_FOLDER.mkdir(exist_ok=True)

    images = get_image_files(INPUT_FOLDER)
    if not images:
        print("No images found in input folder.")
        return

    combine_images_to_pdf(images, OUTPUT_FOLDER / OUTPUT_PDF_NAME)
    print(f"✅ PDF created: {OUTPUT_FOLDER / OUTPUT_PDF_NAME}")

if __name__ == "__main__":
    main()
