"""CAD and CAM for 4IR seminar photos, edited one by one (Zaid 23 Dec: framing and light per photo).
For each photo: straighten (vertical lines of the banner, walls and podium), frame on the subject (head point, 3:2),
white balance from the banner white, exposure set on the subject, local contrast (CLAHE on lightness only),
light noise reduction, +6 % colour, sharpen, 1600 px WebP."""
import os, sys, numpy as np, cv2
from PIL import Image, ImageOps

SRC = os.environ.get("SEMINAR_SRC", "originals") + "/DSC{}.JPG"   # camera originals (kept off the repository)
# (source, head or group point x, y, crop width as share of the frame, where the point sits across the crop, caption)
PH = [("09769", .66, .36, .60, .64, "Prof. Dr. Mohidus Samad Khan, Director, IAT, BUET, the chief guest"),
      ("09749", .48, .40, .92, .50, "The seminar banner: guests and speakers"),
      ("09762", .73, .33, .58, .64, "Rifat Rahman, Assistant Professor, IAT, BUET, chair of the seminar"),
      ("09782", .76, .39, .60, .64, "MD. Abdullah Al Mamun, Multimodal Technologies, special guest"),
      ("09799", .70, .42, .46, .62, "Nuzhatul Islam Renan, Multimodal Technologies and NAS Tech Engineering, main speaker"),
      ("09818", .73, .32, .58, .64, "Md. Abdus Shakur Siam, NAS Tech Engineering, main speaker"),
      ("09813", .50, .40, .84, .50, "Md. Abdus Shakur Siam: PCB design, from concept to product"),
      ("09832", .66, .42, .55, .62, "Mr. Fahad Bin Amin, Goodluck Stationery RFL Group, special guest"),
      ("09859", .59, .22, .78, .58, "Engr. Md. Abdullah-Al-Zunaid, Walton Home Appliances, special guest"),
      ("09866", .53, .37, .62, .50, "Prof. Dr. Tahsina Farah Sanam hands a token of appreciation to MD. Abdullah Al Mamun"),
      ("09868", .51, .40, .56, .50, "Prof. Dr. Tahsina Farah Sanam hands a token of appreciation to Engr. Md. Abdullah-Al-Zunaid"),
      ("09870", .49, .41, .56, .50, "A token of appreciation for Mr. Fahad Bin Amin, from a faculty member of IAT, BUET"),
      ("09871", .37, .43, .56, .50, "A token of appreciation for Nuzhatul Islam Renan, from a faculty member of IAT, BUET"),
      ("09873", .38, .43, .56, .50, "A token of appreciation for Md. Abdus Shakur Siam, from a faculty member of IAT, BUET"),
      ("09823", .50, .45, .96, .50, "Guests in the front row"),
      ("09774", .45, .45, .92, .50, "Guests and students in the audience"),
      ("09827", .50, .45, .96, .50, "A full seminar room")]
HEAD_Y = .30          # head line at 30 % of the frame height


def tilt(img):
    """Median tilt of the near-vertical lines (degrees), limited to 3."""
    g = cv2.cvtColor(cv2.resize(img, (1600, 1200)), cv2.COLOR_RGB2GRAY)
    e = cv2.Canny(g, 60, 160)
    L = cv2.HoughLinesP(e, 1, np.pi / 720, 80, minLineLength=120, maxLineGap=6)
    a = []
    for x1, y1, x2, y2 in (L.reshape(-1, 4) if L is not None else []):
        d = np.degrees(np.arctan2(x2 - x1, y2 - y1))
        d = (d + 90) % 180 - 90
        if abs(d) < 6:
            a.append(d)
    return float(np.clip(np.median(a), -3, 3)) if len(a) >= 6 else 0.0


def frame(img, hx, hy, w, px):
    H, W = img.shape[:2]
    cw = w * W; ch = cw / 1.5
    if ch > H: ch = H; cw = ch * 1.5
    x0 = np.clip(hx * W - px * cw, 0, W - cw); y0 = np.clip(hy * H - HEAD_Y * ch, 0, H - ch)
    return img[int(y0):int(y0 + ch), int(x0):int(x0 + cw)], (x0 / W, y0 / H, cw / W, ch / H)


def tone(img, sub):
    a = img.astype(np.float32) / 255
    # white balance from the bright neutral areas (banner, walls): average them to grey, gains kept between .85 and 1.2
    lum = a @ np.array([.299, .587, .114], np.float32)
    sat = a.max(2) - a.min(2)
    m = (lum > np.percentile(lum, 80)) & (sat < .18) & (lum < .97)
    if m.sum() > 500:
        ref = a[m].mean(0); gain = np.clip(ref.mean() / ref, .85, 1.2); a = np.clip(a * gain, 0, 1)
    # exposure: the subject area (sub box) to mid grey, on brightness only
    H, W = a.shape[:2]
    sx0, sy0, sx1, sy1 = [int(v) for v in (sub[0] * W, sub[1] * H, sub[2] * W, sub[3] * H)]
    lum = a @ np.array([.299, .587, .114], np.float32)
    s = np.median(lum[sy0:sy1, sx0:sx1]) if sy1 > sy0 and sx1 > sx0 else np.median(lum)
    g = np.clip(np.log(.47) / np.log(max(s, .05)), .7, 1.25)
    lum2 = np.power(np.clip(lum, 1e-4, 1), g)
    # black and white points from the whole frame
    lo, hi = np.percentile(lum2, .3), np.percentile(lum2, 99.7)
    lum2 = np.clip((lum2 - lo) / max(hi - lo, 1e-3), 0, 1)
    k = (lum2 / np.maximum(lum, 1e-4))[..., None]
    a = np.clip(a * k, 0, 1)
    # local contrast on lightness only
    lab = cv2.cvtColor((a * 255).astype(np.uint8), cv2.COLOR_RGB2LAB)
    cl = cv2.createCLAHE(clipLimit=1.6, tileGridSize=(8, 8)).apply(lab[..., 0])
    lab[..., 0] = cv2.addWeighted(cl, .55, lab[..., 0], .45, 0)
    out = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)
    out = cv2.fastNlMeansDenoisingColored(out, None, 3, 3, 5, 15)
    hsv = cv2.cvtColor(out, cv2.COLOR_RGB2HSV).astype(np.float32); hsv[..., 1] = np.clip(hsv[..., 1] * 1.06, 0, 255)
    out = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    blur = cv2.GaussianBlur(out, (0, 0), 1.2)
    return cv2.addWeighted(out, 1.5, blur, -.5, 0)


def run(out_dir):
    caps = []
    for i, (n, hx, hy, w, px, cap) in enumerate(PH, 1):
        img = np.asarray(ImageOps.exif_transpose(Image.open(SRC.format(n))).convert("RGB"))
        t = tilt(img)
        if abs(t) > .15:
            H, W = img.shape[:2]
            M = cv2.getRotationMatrix2D((W / 2, H / 2), -t, 1.0 / (1 - abs(np.radians(t)) * 1.4))
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        crop, box = frame(img, hx, hy, w, px)
        crop = cv2.resize(crop, (1600, round(1600 * crop.shape[0] / crop.shape[1])), interpolation=cv2.INTER_AREA)
        # subject box inside the crop: around the point, for the exposure
        sx = px; sy = HEAD_Y
        out = tone(crop, (sx - .14, sy - .08, sx + .14, sy + .35))
        Image.fromarray(out).save(f"{out_dir}/d1-{i}.webp", quality=82, method=6)
        caps.append((f"d1-{i}", n, round(t, 2), cap))
    return caps


if __name__ == "__main__":
    for c in run(sys.argv[1]): print(*c)
