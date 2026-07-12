# pdf_extractor.py
# 用于从PDF中提取指定页的工具
# 作者：你的名字
# 运行环境：Python 3.8+，需要安装 PyPDF2

from PyPDF2 import PdfReader, PdfWriter

def extract_pages(input_path, output_path, pages_to_extract):
    """
    从PDF文件中提取指定页并保存为新PDF。

    参数:
    - input_path (str): 原PDF文件路径
    - output_path (str): 新PDF文件保存路径
    - pages_to_extract (list[int]): 要提取的页码列表（从1开始计数）
    """

    # 打开原PDF
    reader = PdfReader(input_path)
    writer = PdfWriter()

    total_pages = len(reader.pages)
    print(f"原始PDF共有 {total_pages} 页")

    for page_num in pages_to_extract:
        # 检查页码合法性
        if 1 <= page_num <= total_pages:
            writer.add_page(reader.pages[page_num - 1])
            print(f"已添加第 {page_num} 页")
        else:
            print(f"⚠️ 页码 {page_num} 超出范围，已跳过")

    # 写入新文件
    with open(output_path, "wb") as output_pdf:
        writer.write(output_pdf)

    print(f"✅ 已成功提取并保存为：{output_path}")


if __name__ == "__main__":
    # ===== 用户自定义区域 =====
    input_pdf = "input/CIPM_paper.pdf"        # 原PDF路径
    output_pdf = "output/CIPM_paper_64-79.pdf"    # 输出PDF路径

    # 支持三种写法：
    # 1️⃣ 单页: [3]
    # 2️⃣ 连续页: list(range(5, 11))  # 提取5~10页
    # 3️⃣ 多个不连续页: [1, 3, 7, 10]
    # pages = [2, 4, 7]
    pages = list(range(64, 80))  # 提取64~79页

    extract_pages(input_pdf, output_pdf, pages)
