"""
DIP EXIT EXAM
"""
import cv2
import numpy as np
import os

# สร้าง output folder
OUT = "output_steps"
os.makedirs(OUT, exist_ok=True)

# กำหนดค่าต่างๆ
FILE_IMAGES = "Photo 24-11-2020, 16 57 03.jpg"
PATH = "images/"
TOP_LEFT = (231,689)
TOP_RIGHT = (2758,330)
BOTTOM_RIGHT = (3793,1604)
BOTTOM_LEFT = (355,2594)
WIDTH = 800
HEIGHT = 600

# ─────────────────────────────────────────────
# TEMPLATES (9x7 grid)
# ─────────────────────────────────────────────
TEMPLATES = {
    '0': [[1,1,1,1,1,1,1],
          [1,0,0,0,0,0,1],
          [1,0,0,0,0,0,1],
          [1,0,0,0,0,0,1],
          [1,0,0,0,0,0,1],
          [1,0,0,0,0,0,1],
          [1,0,0,0,0,0,1],
          [1,0,0,0,0,0,1],
          [1,1,1,1,1,1,1]],
    '1': [[0,0,0,1,1,0,0],
          [0,0,0,0,1,0,0],
          [0,0,0,0,1,0,0],
          [0,0,0,0,1,0,0],
          [0,0,0,0,1,0,0],
          [0,0,0,1,1,1,1],
          [0,0,0,1,1,1,1],
          [0,0,0,1,1,1,1],
          [0,0,0,1,1,1,1]],
    '2': [[0,0,0,1,1,1,1],
          [0,0,0,0,0,0,1],
          [0,0,0,0,0,0,1],
          [0,0,0,0,0,0,1],
          [0,0,0,1,1,1,1],
          [0,0,0,1,0,0,0],
          [0,0,0,1,0,0,0],
          [0,0,0,1,0,0,0],
          [0,0,0,1,1,1,1]],
    '3': [[0,0,1,1,1,1,0],
          [0,0,0,0,0,1,0],
          [0,0,0,0,0,1,0],
          [0,0,0,0,0,1,0],
          [0,0,1,1,1,1,1],
          [0,0,0,0,0,1,1],
          [0,0,0,0,0,1,1],
          [0,0,0,0,0,1,1],
          [0,0,1,1,1,1,1]],
    '4': [[0,1,1,0,0,0,0],
          [0,1,1,0,0,0,0],
          [0,1,1,0,0,0,0],
          [0,1,1,0,0,0,0],
          [0,1,1,0,0,0,0],
          [0,1,1,0,0,1,1],
          [0,1,1,1,1,1,1],
          [0,0,0,0,0,1,1],
          [0,0,0,0,0,1,1]],
    '5': [[0,0,1,1,1,1,1],
          [0,0,1,0,0,0,0],
          [0,0,1,0,0,0,0],
          [0,0,1,0,0,0,0],
          [0,0,1,1,1,1,1],
          [0,0,0,0,0,0,1],
          [0,0,0,0,0,0,1],
          [0,0,0,0,0,0,1],
          [0,0,1,1,1,1,1]],
    '6': [[0,1,1,1,1,0,0],
          [0,1,0,0,1,0,0],
          [0,1,0,0,0,0,0],
          [0,1,0,0,0,0,0],
          [0,1,0,0,0,0,0],
          [0,1,1,1,1,1,1],
          [0,1,0,0,0,0,1],
          [0,1,0,0,0,0,1],
          [0,1,1,1,1,1,1]],
    '7': [[0,0,1,1,1,1,1],
          [0,0,1,0,0,0,1],
          [0,0,1,0,0,0,1],
          [0,0,0,0,0,1,1],
          [0,0,0,0,1,1,0],
          [0,0,0,0,1,0,0],
          [0,0,0,0,1,0,0],
          [0,0,0,0,1,0,0],
          [0,0,0,0,1,0,0]],
    '8': [[0,1,1,1,1,1,0],
          [0,1,0,0,0,1,0],
          [0,1,0,0,0,1,0],
          [0,1,0,0,0,1,0],
          [1,1,1,1,1,1,1],
          [1,1,0,0,0,1,1],
          [1,1,0,0,0,1,1],
          [1,1,0,0,0,1,1],
          [1,1,1,1,1,1,1]],
    '9': [[0,1,1,1,1,1,1],
          [0,1,0,0,0,0,1],
          [0,1,0,0,0,0,1],
          [0,1,0,0,0,0,1],
          [0,1,1,1,1,1,1],
          [0,0,0,0,0,1,1],
          [0,0,0,0,0,1,1],
          [0,0,0,0,0,1,1],
          [0,0,0,0,0,1,1]],
}

# ─────────────────────────────────────────────
# STEP 0: อ่านรูปต้นฉบับ
# ─────────────────────────────────────────────
print("=" * 60)
print("STEP 0: Read original image")
for candidate in [FILE_IMAGES, PATH+FILE_IMAGES]:
    img_orig = cv2.imread(candidate)
    if img_orig is not None:
        print(f"  อ่านไฟล์จาก: {candidate}")
        break
if img_orig is None:
    raise FileNotFoundError("ไม่พบไฟล์รูป — วางไว้ใน folder เดียวกับ script")

cv2.imwrite(f"{OUT}/step0_original.jpg", img_orig)
print(f"  อ่านรูปต้นฉบับ: {img_orig.shape[1]}x{img_orig.shape[0]} pixels")
print(f"  บันทึก: {OUT}/step0_original.jpg")

# ─────────────────────────────────────────────
# STEP 1: Alignment ด้วย Homography
# ─────────────────────────────────────────────
print("\nSTEP 1: Homography Alignment")
src_pts = np.float32([TOP_LEFT,TOP_RIGHT,BOTTOM_RIGHT,BOTTOM_LEFT])
dst_pts = np.float32([[0, 0],   [WIDTH, 0],  [WIDTH, HEIGHT], [0, HEIGHT]])

H = cv2.getPerspectiveTransform(src_pts, dst_pts)
aligned = cv2.warpPerspective(img_orig, H, (WIDTH, HEIGHT))

cv2.imwrite(f"{OUT}/step1_homography.jpg", aligned)
print(f"  Homography Matrix:\n{H}")
print(f"  บันทึก: {OUT}/step1_homography.jpg")

# วาด ROI points บนรูปต้นฉบับเพื่อตรวจสอบ
debug_src = img_orig.copy()
for pt in src_pts.astype(int):
    cv2.circle(debug_src, tuple(pt), 30, (0, 0, 255), -1)
cv2.polylines(debug_src, [src_pts.astype(int).reshape(-1,1,2)], True, (0,255,0), 15)
cv2.imwrite(f"{OUT}/step1_src_points.jpg", debug_src)
print(f"  บันทึก: {OUT}/step1_src_points.jpg (จุด src_pts บนรูปต้นฉบับ)")

# ─────────────────────────────────────────────
# STEP 2: Grayscale + Histogram Equalisation
# ─────────────────────────────────────────────
print("\nSTEP 2: Grayscale + Histogram Equalisation")
gray = cv2.cvtColor(aligned, cv2.COLOR_BGR2GRAY)
equalized = cv2.equalizeHist(gray)

cv2.imwrite(f"{OUT}/step2a_grayscale.jpg", gray)
cv2.imwrite(f"{OUT}/step2b_equalized.jpg", equalized)
print(f"  Gray  — min:{gray.min()} max:{gray.max()} mean:{gray.mean():.1f}")
print(f"  Equal — min:{equalized.min()} max:{equalized.max()} mean:{equalized.mean():.1f}")
print(f"  บันทึก: step2a_grayscale.jpg, step2b_equalized.jpg")

# ─────────────────────────────────────────────
# STEP : Thresholding (threshold = 7)
# ─────────────────────────────────────────────
print("\nSTEP 3: Thresholding (threshold=7)")
_, binary = cv2.threshold(equalized, 7, 255, cv2.THRESH_BINARY)
white_ratio = (binary == 255).sum() / binary.size * 100
cv2.imwrite(f"{OUT}/step3_threshold.jpg", binary)
print(f"  White pixels: {white_ratio:.1f}% | Black pixels: {100-white_ratio:.1f}%")
print(f"  บันทึก: {OUT}/step3_threshold.jpg")

# ─────────────────────────────────────────────
# STEP 4: Invert
# ─────────────────────────────────────────────
print("\nSTEP 4: Invert (Negative)")
inverted = cv2.bitwise_not(binary)
cv2.imwrite(f"{OUT}/step4_invert.jpg", inverted)
print(f"  บันทึก: {OUT}/step4_invert.jpg")

# ─────────────────────────────────────────────
# STEP 5: Decode — Grid 9x7 + Template Matching
# ─────────────────────────────────────────────
print("\nSTEP 5: Decode Digits")

def grid_from_roi(img_gray, x1, y1, x2, y2, fg_ratio=0.4):
    GH, GW = 9, 7
    roi = img_gray[y1:y2+1, x1:x2+1] # ตัด ROI
    h, w = roi.shape# ~91×71 pixel
    grid = np.zeros((GH, GW), dtype=int) # สร้าง grid เปล่า
    for gy in range(GH):
        for gx in range(GW):
            # คำนวณพิกัด pixel ของแต่ละ cell (~10×10 pixel)
            sy0 = (gy * h) // GH;  sy1 = ((gy+1) * h) // GH
            sx0 = (gx * w) // GW;  sx1 = ((gx+1) * w) // GW
            cell = roi[sy0:sy1, sx0:sx1]
            if cell.size == 0:
                continue
            # นับ pixel ขาว (≥128) ใน cell
            fg_count = np.count_nonzero(cell >= 128)
            # ถ้า pixel ขาว > 40% ให้ถือว่าเป็นส่วนหนึ่งของตัวเลข
            grid[gy][gx] = 1 if fg_count >= fg_ratio * cell.size else 0
    return grid

def hamming_shifted(detected, template):
    best = float('inf')
    d = np.array(detected)
    t = np.array(template)
    for dy in range(-1, 2): # เลื่อนแนวตั้ง -1, 0, +1
        for dx in range(-1, 2): # เลื่อนแนวนอน -1, 0, +1
            score = 0
            for y in range(9):
                for x in range(7):
                    ty, tx = y+dy, x+dx
                    # ถ้า out of bound ให้ถือว่าเป็น 0
                    tv = t[ty][tx] if (0 <= ty < 9 and 0 <= tx < 7) else 0
                    if d[y][x] != tv:
                        score += 1
            best = min(best, score)
    return best

def decode_digit(img_gray, x1, y1, x2, y2, templates, fg_ratio=0.4):
    grid = grid_from_roi(img_gray, x1, y1, x2, y2, fg_ratio)
    best_char, best_score = '?', float('inf')
    scores = {}
    for char, tmpl in templates.items():  # เทียบกับทุกตัวเลข 0–9
        score = hamming_shifted(grid, tmpl)
        scores[char] = score
        if score < best_score:
            best_score = score
            best_char = char
    return best_char, grid, best_score, scores

offset_x = 70
rois = [
    (207 - offset_x, 272, 207, 362, "digit_1"),
    (299 - offset_x, 272, 299, 362, "digit_8"),
    (389 - offset_x, 272, 389, 362, "digit_4"),
    (479 - offset_x, 272, 479, 362, "digit_3"),
    (571 - offset_x, 272, 571, 362, "digit_2"),
    (663 - offset_x, 272, 663, 362, "digit_5"),
]

# วาด ROI boxes บนรูป dilation
debug_final = cv2.cvtColor(inverted, cv2.COLOR_GRAY2BGR)
decoded = ""

for i, (x1, y1, x2, y2, label) in enumerate(rois):
    char, grid, score, all_scores = decode_digit(inverted, x1, y1, x2, y2, TEMPLATES)
    decoded += char

    # วาด bounding box
    cv2.rectangle(debug_final, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.putText(debug_final, char, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    # บันทึก ROI crop
    roi_crop = inverted[y1:y2+1, x1:x2+1]
    cv2.imwrite(f"{OUT}/step5_{i+1}_{label}_roi.jpg", roi_crop)

    # บันทึก grid visualization (scale up 20x)
    grid_vis = np.zeros((9*20, 7*20), dtype=np.uint8)
    for gy in range(9):
        for gx in range(7):
            val = 255 if grid[gy][gx] == 1 else 0
            grid_vis[gy*20:(gy+1)*20, gx*20:(gx+1)*20] = val
    # วาด grid lines
    for gy in range(10):
        cv2.line(grid_vis, (0, gy*20), (7*20, gy*20), 128, 1)
    for gx in range(8):
        cv2.line(grid_vis, (gx*20, 0), (gx*20, 9*20), 128, 1)
    cv2.imwrite(f"{OUT}/step5_{i+1}_{label}_grid.jpg", grid_vis)

    # print grid + scores
    top3 = sorted(all_scores.items(), key=lambda x: x[1])[:3]
    print(f"\n  [{i+1}] {label} → '{char}' (Hamming={score})")
    print(f"      Top-3 matches: {top3}")
    print(f"      Grid:")
    for row in grid:
        print("       ", " ".join(str(v) for v in row))

# บันทึกรูปรวม ROI boxes
cv2.imwrite(f"{OUT}/step6_all_rois_debug.jpg", debug_final)
print(f"\n  บันทึก: {OUT}/step6_all_rois_debug.jpg (กล่อง ROI ทุกตัว)")

# ─────────────────────────────────────────────
# FINAL RESULT
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print(f"Decoded number: {decoded}")
print("=" * 60)
cv2.imwrite(f"{OUT}/final.jpg", debug_final)
print(f"  บันทึก: {OUT}/final.jpg (รูปสุดท้าย)")

print(f"\nไฟล์ทั้งหมดอยู่ใน folder: {OUT}/")
print("  step0_original.jpg       — รูปต้นฉบับ")
print("  step1_src_points.jpg     — จุด src_pts บนรูปต้นฉบับ")
print("  step1_homography.jpg     — หลัง Homography alignment")
print("  step2a_grayscale.jpg     — หลังแปลง Grayscale")
print("  step2b_equalized.jpg     — หลัง Histogram Equalisation")
print("  step3_threshold.jpg      — หลัง Thresholding (7)")
print("  step4_invert.jpg        — หลัง Invert")
print("  step5_*_roi.jpg          — ROI crop ของแต่ละตัวเลข")
print("  step5_*_grid.jpg         — Grid 9x7 visualization ของแต่ละตัวเลข")
print("  step5_all_rois_debug.jpg — กล่อง ROI ทั้งหมดบนรูป final")
