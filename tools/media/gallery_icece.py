"""ICECE 2026 album f1 (Zaid 23 Dec: one album): the poster at the conference, then the Lalbagh Fort and National Museum tours.
Each photo edited one by one with the farewell steps (crop, white balance, exposure on the subject, local contrast,
light noise reduction, +6 % colour, sharpen), WebP with the long side at most 1600 px. His AI-retouched copies (*_ai.png)
and the story graphics are not used: the poster itself is on the Research page."""
import os, sys, numpy as np, cv2
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(__file__))
from gallery_farewell_c2 import tone

try:
    import pillow_heif; pillow_heif.register_heif_opener()
except ImportError:
    pass

SRC = os.environ.get("ICECE_SRC", "originals")   # the ICECE 2026 photo folder (kept off the repository)
# (album key, file, crop box x0 y0 x1 y1, subject box for the exposure, quarter turns to the left, caption)
FULL, MID = (0, 0, 1, 1), (.2, .2, .8, .9)
PH = [("f1", "1_20261212_142353.jpg", FULL, (.4, .2, .95, .8), 0, "With our poster: paper ID 169, poster session P2.3"),
      ("f1", "2_20261212_142428.jpg", FULL, (.05, .2, .95, .8), 0, "With co-author Borhan Ul Arif at our poster"),
      ("f1", "IMG-20261212-WA0002.jpg", FULL, (.15, .2, .85, .9), 0, "Receiving the certificate of participation"),
      ("f1", "20261212_095704.jpg", FULL, (.05, .2, .95, .9), 0, "With Borhan Ul Arif in the conference hall"),
      ("f1", "20261212_101508.jpg", FULL, (.1, .3, .9, .9), 0, "A technical session in the EEE department"),
      ("f1", "20261212_144541.jpg", FULL, (.0, .1, 1, .8), 0, "The ECE Building, BUET"),
      ("f1", "IMG_3035.HEIC", FULL, (.2, .3, .8, .9), 0, "Lalbagh Fort, Old Dhaka: on the fort wall above the gardens"),
      ("f1", "IMG_3032.HEIC", FULL, (.0, .35, 1, .9), 1, "The Lalbagh Fort garden walk from the top of the wall"),
      ("f1", "IMG_3052.HEIC", FULL, (.0, .35, 1, .9), 1, "The fort gardens and the city beyond"),
      ("f1", "20261212_152819.jpg", FULL, (.4, .3, .8, .9), 0, "Bangladesh National Museum: under the whale skeleton"),
      ("f1", "20261212_153035.jpg", FULL, (.1, .1, .9, .9), 0, "In front of the elephant diorama"),
      ("f1", "20261212_153601.jpg", FULL, (.2, .2, .8, .9), 0, "Beside a carved inscription stone"),
      ("f1", "20261212_154855.jpg", FULL, (.3, .2, .8, .9), 0, "In front of a carved wooden facade"),
      ("f1", "20261212_154806.jpg", FULL, (.1, .2, .9, .9), 0, "With Borhan Ul Arif at the carved wooden facade"),
      ("f1", "20261212_153154.jpg", FULL, (.1, .2, .9, .9), 0, "With Borhan Ul Arif in the museum"),
      ("f1", "20261212_153940.jpg", FULL, MID, 0, "An ivory chess set"),
      ("f1", "20261212_153949.jpg", FULL, MID, 0, "An ivory carving of a court scene under a royal parasol"),
      ("f1", "20261212_154222.jpg", FULL, MID, 0, "A metal model of a domed palace"),
      ("f1", "20261212_154317.jpg", FULL, MID, 0, "A metal model of a building with minarets"),
      ("f1", "20261212_154353.jpg", FULL, MID, 0, "Painted vases and blue and white plates"),
      ("f1", "20261212_154431.jpg", FULL, MID, 0, "A painted plate with Arabic calligraphy"),
      ("f1", "20261212_155105.jpg", FULL, MID, 0, "An old Arabic manuscript"),
      ("f1", "20261212_155328.jpg", FULL, MID, 0, "A large metal basin")]


def run(out_dir):
    caps, n = [], {}
    for key, f, box, sub, rot, cap in PH:
        n[key] = n.get(key, 0) + 1
        im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, f))).convert("RGB")
        if rot:
            im = im.rotate(90 * rot, expand=True)
        img = np.asarray(im)
        H, W = img.shape[:2]
        crop = img[int(box[1] * H):int(box[3] * H), int(box[0] * W):int(box[2] * W)]
        k = min(1.0, 1600 / max(crop.shape[:2]))
        if k < 1:
            crop = cv2.resize(crop, (round(crop.shape[1] * k), round(crop.shape[0] * k)), interpolation=cv2.INTER_AREA)
        out = tone(np.ascontiguousarray(crop), sub)
        Image.fromarray(out).save(f"{out_dir}/{key}-{n[key]}.webp", quality=82, method=6)
        caps.append((f"{key}-{n[key]}", f, out.shape[1], out.shape[0], cap))
    return caps


if __name__ == "__main__":
    for c in run(sys.argv[1]): print(*c)
