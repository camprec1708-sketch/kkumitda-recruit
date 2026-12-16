from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC = "downloads/thailand_golf_cf/yt_banner_cruise_golf.jpg"
OUT = "kkumitda-recruit/apply/og-apply.jpg"
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

W, H = 1200, 630
img = Image.open(SRC).convert("RGB")
# 1920x1080 -> clean 1080x567 crop of sky/ocean/golf (poster text sits below y=470)
crop = img.crop((0, 0, 1080, 567))
bg = crop.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.4))

NAVY = (10, 21, 38)
overlay = Image.new("RGB", (W, H), NAVY)

# left-to-right navy gradient
mask = Image.new("L", (W, H), 0)
md = ImageDraw.Draw(mask)
for x in range(W):
    t = x / (W - 1)
    md.line([(x, 0), (x, H)], fill=int(244 - 128 * (t ** 0.85)))
bg = Image.composite(overlay, bg, mask)

# top and bottom fade
fade = Image.new("L", (W, H), 0)
fd = ImageDraw.Draw(fade)
for y in range(H):
    v = 0
    if y < 150:
        v = int(120 * (1 - y / 150))
    if y > 430:
        v = max(v, int(235 * ((y - 430) / (H - 430))))
    fd.line([(0, y), (W, y)], fill=v)
bg = Image.composite(overlay, bg, fade)

d = ImageDraw.Draw(bg)
GOLD = (231, 200, 124)
GOLD2 = (199, 154, 60)
WHITE = (255, 255, 255)
MUTED = (211, 221, 234)

def f(size):
    return ImageFont.truetype(FONT, size)

# brand line
d.rectangle([70, 66, 116, 69], fill=GOLD2)
d.text((132, 52), "제이앤디코퍼레이션  ·  영업 파트너 모집", font=f(26), fill=GOLD)

# headline
d.text((66, 112), "보증보험 ZERO · 환수 ZERO", font=f(70), fill=WHITE, stroke_width=2, stroke_fill=WHITE)
d.text((66, 202), "매주 금요일 주급 정산", font=f(70), fill=GOLD, stroke_width=2, stroke_fill=GOLD)

d.rectangle([70, 306, 690, 308], fill=GOLD2)

d.text((66, 330), "초보 · 경력 무관   |   전업 · 투잡 가능", font=f(32), fill=WHITE)
d.text((66, 380), "보험 · 가전 · 생활구독 · 후불제 여행 · 헬스케어", font=f(27), fill=MUTED)

# bottom bar
d.rectangle([0, 500, W, H], fill=NAVY)
d.rectangle([0, 500, W, 502], fill=GOLD2)
d.text((66, 528), "1분 간편 지원서  →  camprec1708-sketch.github.io/kkumitda-recruit/apply/", font=f(24), fill=GOLD)
d.text((66, 570), "제이앤디코퍼레이션  ·  사업자등록번호 428-44-01332  ·  010-8065-1708", font=f(21), fill=MUTED)

bg.save(OUT, "JPEG", quality=92, optimize=True, progressive=True)
print("saved", OUT, bg.size)
