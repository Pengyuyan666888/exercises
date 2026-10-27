# 第 47 题｜网页改版了：用测试保护采集结果
#
# 【场景】
# 网站更新了排版。你的采集器虽然没有报错，却默默采集到了 0 件商品。你需要可重复的检查。
#
# 【开始条件】
# 完成第 35、36 题。运行测试时：python -m unittest discover -s exercises -p "47_*.py"。未填写测试会显示 skipped，不代表通过。
#
# 【先认识一个概念】
# unittest.TestCase 的 assertEqual 检查实际结果与期望是否相等；测试应断言业务输出，而不是只检查函数“没有抛异常”。
#
# 【题目要求】
# 1. 定义统一输出：id、name、price_cents、url。解析器同时支持原 article.product-card 和新 div.listing 布局。
# 2. 新版的 ID 属性为 data-product-id，名称/链接来自 a.title，价格来自 .amount；旧版选择器见第 35 题。
# 3. 约定：缺价保留商品，price_cents=None；没有商品的合法页面返回 []。金额格式错误需显式报错或错误记录，不能当 0。
# 4. 补全下面的至少 6 个测试；新旧布局应得到相同的两件商品。保存测试运行记录 results/47/test_report.txt。
#
# 【验收：完成后亲自验证】
# 1. 原版与新版均解析成 P001 7900、P002 12900，商品集合一致，URL 为绝对地址。
# 2. 缺价样本保留 P006 且 price_cents=None；空页得到 []。
# 3. 把解析器故意改成只支持旧版后，新版测试应失败；恢复后至少 6 个测试 passed 且 0 skipped。
#
# 【卡住时看提示】
# - 第 36 题的缺价记录曾被隔离；这里故意改变业务契约，记得在函数注释与测试中写清，不能无意识混用。
# - 断言至少覆盖数量、稳定 ID、金额、URL；不要把被测函数的结果再复制一遍作为“期望”。
#
# 【提交给老师】
# 解析器与测试、运行记录；指出一次测试发现的真实问题。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 素材：data/f35_catalog_page1.html、data/f47_layout_changed.html、data/f47_missing_price.html、data/f37_empty_page.html

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "47"


import unittest


def parse_catalog(html_text, base_url):
    # TODO：支持两种 HTML 布局，遵守本题统一契约。
    return None


class CatalogParserTests(unittest.TestCase):
    def test_original_layout(self):
        self.skipTest("TODO：原版两件商品与金额")

    def test_changed_layout(self):
        self.skipTest("TODO：新版与原版相同业务输出")

    def test_missing_price(self):
        self.skipTest("TODO：P006 保留且价格为 None")

    def test_empty_catalog(self):
        self.skipTest("TODO：空目录返回空列表")

    def test_absolute_links(self):
        self.skipTest("TODO：验证补全后的绝对 URL")

    def test_invalid_price(self):
        self.skipTest("TODO：异常价格不会被当成 0")


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 47 题待完成：网页改版了：用测试保护采集结果。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
