from PIL import Image
import os
import glob
import math

# ── Configuration ──────────────────────────────────────────────
IMAGE_FOLDER = r"C:\Users\sadra\Downloads"          # Folder containing your images
OUTPUT_FILE  = "merge.jpg" # Output filename
COLS, ROWS   = 7, 7        # Grid size (50 cells total, 0 will be blank)
CELL_W       = 1000          # Width of each cell in pixels
CELL_H       = 1000          # Height of each cell in pixels
PADDING      = 10            # Gap between images (pixels)
BG_COLOR     = (255, 255, 255)  # Background/empty cell color (white)
# ───────────────────────────────────────────────────────────────

def best_grid(n):
    """Find the most square grid that fits exactly n images (no empty cells)."""
    best_cols, best_rows = n, 1
    best_diff = n - 1  # difference between cols and rows

    for cols in range(1, n + 1):
        rows = math.ceil(n / cols)
        if cols * rows >= n:
            diff = abs(cols - rows)
            if diff < best_diff:
                best_diff = diff
                best_cols = cols
                best_rows = rows

    return best_cols, best_rows

# 1. Collect image paths
extensions = ["*.jpg", "*.jpeg", "*.png", "*.webp", "*.bmp", "*.gif"]
image_paths = []
for ext in extensions:
    image_paths.extend(glob.glob(os.path.join(IMAGE_FOLDER, ext)))
    image_paths.extend(glob.glob(os.path.join(IMAGE_FOLDER, ext.upper())))

# Remove duplicates and sort
image_paths = sorted(set(image_paths))
total = len(image_paths)
print(f"Found {total} images")

if not image_paths:
    print("No images found! Check IMAGE_FOLDER path.")
    exit()

# 2. Auto-calculate best grid
COLS, ROWS = best_grid(total)
cells = COLS * ROWS
empty = cells - total
print(f"Grid: {COLS} columns × {ROWS} rows = {cells} cells ({empty} empty)")

# 3. Create blank canvas
canvas_w = COLS * CELL_W + (COLS + 1) * PADDING
canvas_h = ROWS * CELL_H + (ROWS + 1) * PADDING
canvas = Image.new("RGB", (canvas_w, canvas_h), BG_COLOR)

# 4. Paste each image exactly once
for index, path in enumerate(image_paths):
    row = index // COLS
    col = index % COLS

    x = PADDING + col * (CELL_W + PADDING)
    y = PADDING + row * (CELL_H + PADDING)

    try:
        img = Image.open(path).convert("RGB")
        img = img.resize((CELL_W, CELL_H), Image.LANCZOS)
        canvas.paste(img, (x, y))
        print(f"  [{index + 1:02d}/{total}] {os.path.basename(path)}")
    except Exception as e:
        print(f"  ⚠️  Skipped {path}: {e}")

# 5. Save output
import io

def save_target_size(image, filename, target_kb=2048):
    low, high = 1, 95
    while low <= high:
        mid = (low + high) // 2
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=mid, subsampling=0)
        size_kb = buffer.tell() / 1024
        if size_kb <= target_kb:
            low = mid + 1
        else:
            high = mid - 1
    # Save with best found quality
    with open(filename, "wb") as f:
        image.save(f, format="JPEG", quality=high, subsampling=0)
    final_size = os.path.getsize(filename) / 1024
    print(f"✅ Saved → {filename} ({final_size:.1f} KB / {final_size/1024:.2f} MB)")

save_target_size(canvas, OUTPUT_FILE, target_kb=2048)
print(f"\n✅ Done! Saved → {OUTPUT_FILE}  ({canvas_w}×{canvas_h} px)")