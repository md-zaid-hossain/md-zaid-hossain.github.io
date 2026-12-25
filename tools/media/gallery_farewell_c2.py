"""Farewell of 2K19 (album c2): the unique photos from the farewell folder, edited one by one (Zaid 23 Dec).
c2-1 to c2-3 stay as they are. For each new photo: straighten (vertical lines of the walls and banner, at most 3 degrees),
crop off empty ceiling and floor, white balance from the neutral highlights, exposure on the people, local contrast
(CLAHE on lightness only), light noise reduction, +6 % colour, sharpen, WebP with the long side at most 1600 px.
Uses tilt() and the tone steps of gallery_seminar_d1.py."""
import os, sys, numpy as np, cv2
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(__file__))
from gallery_seminar_d1 import tilt

try:
    import pillow_heif; pillow_heif.register_heif_opener()
except ImportError:
    pass

SRC = os.environ.get("FAREWELL_SRC", "originals")   # the farewell folder (kept off the repository)
# (file, crop box x0 y0 x1 y1 as shares of the frame, subject box for the exposure, straighten, caption)
PH = [("IMG_20250818_173249.jpg", (0, 0, 1, 1), (.2, .2, .9, .7), 0, "A selfie in the seats before the program"),
      ("IMG_20250818_173312.jpg", (0, 0, 1, 1), (.0, .2, .8, .8), 0, "The 2K19 row, waiting for the program to begin"),
      ("IMG_3878.jpg", (0, .04, 1, 1), (.2, .3, .8, .9), 0, "The auditorium of the farewell"),
      ("IMG_3927.JPG", (.04, .30, .96, .90), (.05, .35, .95, .8), 0, "Batch 2K19 with the juniors of 2K23 and 2K24 on stage"),
      ("IMG_4193.jpg", (0, 0, 1, .86), (.0, .35, 1, .8), 0, "Batch 2K19 with the graduation crests"),
      ("IMG_9817.HEIC", (0, 0, 1, 1), (.0, .3, 1, .95), 0, "Friends of 2K19 with their crests"),
      ("IMG_20250818_210154.jpg", (0, 0, 1, 1), (.0, .2, 1, .9), 0, "Five friends, five crests"),
      ("IMG_20250818_205556.jpg", (0, 0, 1, 1), (.0, .2, 1, .9), 0, "Three batchmates with their crests"),
      ("IMG_20250818_205627.jpg", (0, .2, 1, 1), (.15, .2, .85, .9), 0, "With a batchmate after the program"),
      ("IMG_20250818_205643.jpg", (0, .18, 1, 1), (.1, .2, .9, .9), 0, "Two crests of Batch 2K19"),
      ("IMG_20250818_205707.jpg", (0, .02, 1, 1), (.05, .2, .95, .9), 0, "With a batchmate in front of the IEM Association banner"),
      ("IMG_20250818_210035.jpg", (0, .02, 1, 1), (.1, .2, .9, .9), 0, "Crests in hand after the program"),
      ("IMG_20250818_210105.jpg", (0, .06, 1, 1), (.1, .2, .9, .9), 0, "With a batchmate, crests in hand"),
      ("IMG_5569.jpg", (0, .1, 1, 1), (.1, .2, .9, .9), 0, "One more photo with a batchmate"),
      ("IMG_8637.JPG", (0, .1, 1, 1), (.1, .2, .9, .9), 0, "With a batchmate by the stage curtains"),
      ("IMG_3944..jpg", (0, 0, 1, 1), (.1, .25, .9, .8), 0, "With a batchmate in front of the stage"),
      ("WhatsApp Image 2025-08-19 at 09.18.24_8078aa2b.jpg", (0, 0, 1, 1), (.25, .3, .85, .95), 0, "With a friend in front of the stage"),
      ("0e452025-0307-48be-b821-6f7853f40e8a.jpeg", (0, 0, 1, 1), (.1, .2, .9, .95), 0, "Friends at the end of the night"),
      ("57d9f13e-d242-4c38-ad8e-b613ab113d3d.jpeg", (0, 0, 1, 1), (.1, .2, .9, .95), 0, "With a friend in the empty auditorium")]


def tone(img, sub):
    a = img.astype(np.float32) / 255
    lum = a @ np.array([.299, .587, .114], np.float32)
    sat = a.max(2) - a.min(2)
    m = (lum > np.percentile(lum, 75)) & (sat < .16) & (lum < .97)
    if m.sum() > 500:   # white balance from the bright neutral areas, gains kept between .88 and 1.15
        ref = a[m].mean(0); gain = np.clip(ref.mean() / ref, .88, 1.15); a = np.clip(a * gain, 0, 1)
    H, W = a.shape[:2]
    sx0, sy0, sx1, sy1 = [int(v) for v in (sub[0] * W, sub[1] * H, sub[2] * W, sub[3] * H)]
    lum = a @ np.array([.299, .587, .114], np.float32)
    s = np.median(lum[sy0:sy1, sx0:sx1])
    g = np.clip(np.log(.48) / np.log(max(s, .05)), .75, 1.25)     # exposure on the people
    lum2 = np.power(np.clip(lum, 1e-4, 1), g)
    lo, hi = np.percentile(lum2, .3), np.percentile(lum2, 99.8)
    lum2 = np.clip((lum2 - lo) / max(hi - lo, 1e-3), 0, 1)
    a = np.clip(a * (lum2 / np.maximum(lum, 1e-4))[..., None], 0, 1)
    lab = cv2.cvtColor((a * 255).astype(np.uint8), cv2.COLOR_RGB2LAB)
    cl = cv2.createCLAHE(clipLimit=1.5, tileGridSize=(8, 8)).apply(lab[..., 0])
    lab[..., 0] = cv2.addWeighted(cl, .5, lab[..., 0], .5, 0)
    out = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)
    out = cv2.fastNlMeansDenoisingColored(out, None, 3, 3, 5, 15)
    hsv = cv2.cvtColor(out, cv2.COLOR_RGB2HSV).astype(np.float32); hsv[..., 1] = np.clip(hsv[..., 1] * 1.06, 0, 255)
    out = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    blur = cv2.GaussianBlur(out, (0, 0), 1.1)
    return cv2.addWeighted(out, 1.45, blur, -.45, 0)


def run(out_dir, first=4):
    caps = []
    for i, (f, box, sub, st, cap) in enumerate(PH, first):
        img = np.asarray(ImageOps.exif_transpose(Image.open(os.path.join(SRC, f))).convert("RGB"))
        t = tilt(img) if st else 0.0
        if abs(t) > .15:
            H, W = img.shape[:2]
            M = cv2.getRotationMatrix2D((W / 2, H / 2), -t, 1.0 / (1 - abs(np.radians(t)) * 1.4))
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        H, W = img.shape[:2]
        crop = img[int(box[1] * H):int(box[3] * H), int(box[0] * W):int(box[2] * W)]
        k = min(1.0, 1600 / max(crop.shape[:2]))
        if k < 1:
            crop = cv2.resize(crop, (round(crop.shape[1] * k), round(crop.shape[0] * k)), interpolation=cv2.INTER_AREA)
        out = tone(crop, sub)
        Image.fromarray(out).save(f"{out_dir}/c2-{i}.webp", quality=82, method=6)
        caps.append((f"c2-{i}", f, round(t, 2), out.shape[1], out.shape[0], cap))
    return caps


if __name__ == "__main__":
    for c in run(sys.argv[1]): print(*c)
