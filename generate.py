#!/usr/bin/env python3
"""一键生成风格统一的个人站（单文件 HTML）。

用法:
    python3 generate.py profile.json images/ -o dist/index.html
    python3 generate.py profile.json images/ --cartoonize   # 需要 Pillow

images/ 里按文件名排序对应 20 个图片位置（00 主形象、01 旅行、02 篮球……），
缺失的位置自动使用占位插图。所有处理都在本地完成。
"""
import argparse, base64, html, json, os, sys

SLOTS = ["主形象", "旅行", "篮球", "徒步", "摄影", "校徽 A", "校徽 B", "校园合影",
         "活动拍摄", "团队协作", "电脑工作", "活动现场", "集体合影", "留言墙",
         "生活日常", "工作装", "参会证", "门店", "证书", "影像创作"]
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
        ".webp": "image/webp", ".gif": "image/gif", ".svg": "image/svg+xml"}


def cartoonize(path):
    from PIL import Image, ImageEnhance, ImageFilter
    import io
    im = Image.open(path).convert("RGB")
    im.thumbnail((520, 520))
    im = im.filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.GaussianBlur(1.6))
    im = im.quantize(colors=16, method=Image.MEDIANCUT).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.5)
    im = im.resize((min(1100, im.width * 2), min(1100, im.height * 2)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=86)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def placeholder(label):
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='900' height='1100'>"
           f"<defs><linearGradient id='g' x1='0' y1='0' x2='0' y2='1'>"
           f"<stop offset='0' stop-color='#a8c8ec'/><stop offset='1' stop-color='#fdeeda'/>"
           f"</linearGradient></defs><rect width='900' height='1100' fill='url(#g)'/>"
           f"<polygon points='0,1100 0,820 320,560 560,850 740,650 900,880 900,1100' "
           f"fill='rgba(70,110,170,.75)'/><rect x='230' y='460' width='440' height='120' "
           f"rx='26' fill='#fff'/><text x='450' y='538' font-size='52' font-weight='bold' "
           f"text-anchor='middle' fill='#2d3750' font-family='sans-serif'>{label}</text></svg>")
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


def main():
    ap = argparse.ArgumentParser(description="生成风格统一的个人站")
    ap.add_argument("profile", help="个人信息 JSON，参考 profile.example.json")
    ap.add_argument("images", nargs="?", default="images", help="图片目录（按文件名排序）")
    ap.add_argument("-o", "--output", default="dist/index.html")
    ap.add_argument("--template", default=os.path.join(os.path.dirname(__file__), "template.html"))
    ap.add_argument("--cartoonize", action="store_true", help="对图片应用风格化滤镜（需要 Pillow）")
    args = ap.parse_args()

    profile = json.load(open(args.profile, encoding="utf-8"))
    profile.setdefault("name_en_upper", str(profile.get("name_en", "")).upper())
    tpl = open(args.template, encoding="utf-8").read()
    for key, value in profile.items():
        tpl = tpl.replace("{{" + key + "}}", html.escape(str(value)))

    files = []
    if os.path.isdir(args.images):
        files = sorted(f for f in os.listdir(args.images)
                       if os.path.splitext(f)[1].lower() in MIME)
    for i, label in enumerate(SLOTS):
        if i < len(files):
            path = os.path.join(args.images, files[i])
            if args.cartoonize:
                data = cartoonize(path)
            else:
                mime = MIME[os.path.splitext(path)[1].lower()]
                data = f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()
        else:
            data = placeholder(label)
        tpl = tpl.replace("{{img_%02d}}" % i, data)

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    open(args.output, "w", encoding="utf-8").write(tpl)
    print(f"已生成 {args.output}（{len(tpl.encode())/1024:.0f} KB，使用图片 {min(len(files),20)}/20）")


if __name__ == "__main__":
    main()
