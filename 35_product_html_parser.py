# 第 35 题｜把网店页面变成可筛选的商品清单
#
# 【场景】
# 同学要给宿舍采购小物件。你把商品页提取为清单，方便后续筛选价格、库存和链接。
#
# 【开始条件】
# 完成第 33 题；安装解析库：python -m pip install beautifulsoup4。先只读本地 HTML。
#
# 【先认识一个概念】
# CSS 选择器 .notice 表示 class 为 notice 的节点；[data-code] 表示带该属性的节点。选择器定位结构，get_text(strip=True) 读取文字。
#
# 【题目要求】
# 1. 读取 f35_catalog_page1.html。每个 article.product-card 提取 id、name、price_text、stock、url。
# 2. stock 转成整数；url 用 http://127.0.0.1:8765 作为基准补全；此题先保留价格原始文本。
# 3. 只遍历商品卡片，不采集广告或内部页面；将结果保存为 results/35/products_raw.json。
# 4. 解析函数接收 HTML 字符串和 base_url，不在函数内联网；空页面返回空列表。
#
# 【验收：完成后亲自验证】
# 1. 应恰好 2 条：P001 折叠阅读灯，price_text=￥79.00，stock=12；P002 stock=0。
# 2. P001 url 应为 http://127.0.0.1:8765/detail/P001；不能保留成相对链接。
# 3. 输入 <html><body></body></html> 返回 []，外部广告不得出现在输出中。
#
# 【卡住时看提示】
# - 安装包名为 beautifulsoup4，导入名为 bs4；在完成代码的函数里添加导入。
# - 用 urllib.parse.urljoin 处理链接；不要用字符串直接拼接所有相对路径。
#
# 【提交给老师】
# products_raw.json 与 parse_products 函数；附上你用的 CSS 选择器。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 素材：data/f35_catalog_page1.html

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "35"


def parse_products(html_text, base_url):
    # TODO：按需导入 BeautifulSoup；返回商品字典列表。
    return None


def export_products(products):
    # TODO：保存 JSON，不修改 data 里的 HTML。
    pass


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 35 题待完成：把网店页面变成可筛选的商品清单。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
