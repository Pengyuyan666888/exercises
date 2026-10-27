# 第 46 题｜采集浏览器里才出现的商品
#
# 【场景】
# 你在浏览器里能看到商品，但直接读取 HTML 却没有商品节点。你要确认页面什么时候才准备好。
#
# 【开始条件】
# 完成静态网页解析与异步概念。安装：python -m pip install playwright，然后 python -m playwright install chromium。
#
# 【先认识一个概念】
# 动态网页的初始 HTML 与脚本运行后的 DOM 可以不同。等待一个明确的状态，比固定睡 10 秒更能描述“已经准备好”。
#
# 【题目要求】
# 1. 先查看 f46_dynamic_initial.html，说明为什么 BeautifulSoup 对初始 HTML 找不到商品卡片。
# 2. 启动本地服务，使用 Playwright 打开 /dynamic；等待 #products[data-ready="true"]，设置最长 5 秒等待。
# 3. 提取 3 个商品的 id、name、price_text，保存 results/46/dynamic_products.json，并保存一张 dynamic_page.png。
# 4. 用上下文管理或 finally 关闭 page/browser；超时写清失败原因。比较第 40 题 API 方法，记录何时需要浏览器。
#
# 【验收：完成后亲自验证】
# 1. 正常页面提取 3 条，P001/P002/P003；页面截图可见三个商品。
# 2. 初始 HTML 的静态解析得到 0 张商品卡片，这是预期而非丢数据。
# 3. 把等待条件改成不存在的选择器，5 秒左右超时后浏览器仍被关闭；不能永远等待。
#
# 【卡住时看提示】
# - 选同步或异步 Playwright API 均可，保持一致；可先用 headless=False 观察，再用无界面模式。
# - 此题不需要登录、验证码处理或伪装浏览器身份；公网拓展前先核实许可，优先已有公开 API。
#
# 【提交给老师】
# 商品 JSON、页面截图，以及“API、静态解析、浏览器自动化”的选择说明。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 需要联网版时：在课程根目录另开终端运行 python tools/practice_server.py；完成后 Ctrl+C 停止。
# 素材：data/f46_dynamic_initial.html、data/f33_site_contract.md

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "46"


ORIGIN = "http://127.0.0.1:8765"


def collect_dynamic_page(url):
    # TODO：在函数内部导入 Playwright；等待明确状态后再读 DOM。
    return None


def explain_method_choice():
    # TODO：返回你对三种采集方式的选择说明，可写入 notes.md。
    return None


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 46 题待完成：采集浏览器里才出现的商品。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
