# merge_uniform_a4.py
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
import sys
import os

# 输入输出文件（可改为命令行参数）
file1 = "10-06-Z-Weixing-TSG-En-Certified.pdf"
file2 = "The last page of my contract.pdf"

output = "merged_uniform_a4.pdf"

# A4 尺寸（points，1 pt = 1/72 inch）
A4_WIDTH = 595.276
A4_HEIGHT = 841.890

writer = PdfWriter()

def process_reader(reader, skip_first=False):
    pages = reader.pages[1:] if skip_first else reader.pages
    for page in pages:
        # 原始宽高（points）
        orig_w = float(page.mediabox.width)
        orig_h = float(page.mediabox.height)

        # 计算缩放比（不放大，只缩小以适配 A4）
        scale = min(A4_WIDTH / orig_w, A4_HEIGHT / orig_h, 1.0)

        # 先按比例缩放页面内容
        if scale != 1.0:
            page.scale_by(scale)

        # 计算缩放后内容的实际宽高
        new_w = orig_w * scale
        new_h = orig_h * scale

        # 计算居中偏移（在 A4 纸上居中）
        llx = (A4_WIDTH - new_w) / 2.0
        lly = (A4_HEIGHT - new_h) / 2.0
        urx = llx + new_w
        ury = lly + new_h

        # 把 mediabox 设置为 A4 中的居中区域
        page.mediabox = RectangleObject([llx, lly, urx, ury])

        # 同时把 cropbox 也同步（避免显示差异）
        try:
            page.cropbox = RectangleObject([llx, lly, urx, ury])
        except Exception:
            # 有些版本可能不允许直接设置 cropbox，忽略也没关系
            pass

        writer.add_page(page)

# 检查文件存在
if not os.path.exists(file1):
    print(f"文件不存在: {file1}")
    sys.exit(1)
if not os.path.exists(file2):
    print(f"文件不存在: {file2}")
    sys.exit(1)

r1 = PdfReader(file1)
r2 = PdfReader(file2)

# 先处理 file1（全部页），再处理 file2（跳过第一页）
process_reader(r1, skip_first=False)
process_reader(r2, skip_first=True)

with open(output, "wb") as f:
    writer.write(f)

print("完成，输出：", output)
