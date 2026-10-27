# 第 37 题｜翻页采集：不漏页、不重复、不跑出网站
#
# 【场景】
# 商品目录有多页，第二页还重复展示了上一页热卖商品。你要得到一份去重后的采购清单。
#
# 【开始条件】
# 完成第 34–36 题；可先用 HTML 文件模拟两页，再启动本地服务做联网版。
#
# 【先认识一个概念】
# urlparse(url) 可拆出 scheme、hostname、port；“同源”需比较协议、主机和有效端口，不能只判断网址字符串前缀。
#
# 【题目要求】
# 1. 从 /catalog?page=1 开始，只跟随 a[rel=next]；处理相对链接并保留 page 查询参数。
# 2. 按商品 id 去重，按完整规范化页面 URL 记录已访问页面；去掉 fragment，设置最多 10 页的保护上限。
# 3. 只允许与 ORIGIN 同源的下一页；无 next、空商品页、重复页面、跨域下一页或达到上限时停止并记录原因。
# 4. 输出 results/37/catalog.json 与 crawl_summary.json（访问页面、唯一商品数、停止原因）。
#
# 【验收：完成后亲自验证】
# 1. 正常两页只发 2 个商品页请求；得到 P001/P002/P003 共 3 件商品。
# 2. 把第 2 页 next 改成第 1 页地址后仍会停止，不能无限循环。
# 3. 下一页为 https://example.org/x 时不得请求；空页返回 0 件而不是报解析错误。
#
# 【卡住时看提示】
# - 页面去重和商品去重是两件事；既要 visited_urls，也要商品 id 集合或字典。
# - 通过传入 fetch_html 函数，可让同一采集逻辑在本地文件和 HTTP 之间切换。
#
# 【提交给老师】
# catalog.json、crawl_summary.json；说明三个停止条件及两种去重键。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 需要联网版时：在课程根目录另开终端运行 python tools/practice_server.py；完成后 Ctrl+C 停止。
# 素材：data/f35_catalog_page1.html、data/f37_catalog_page2.html、data/f37_empty_page.html、data/f33_site_contract.md

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "37"


ORIGIN = "http://127.0.0.1:8765"


def is_same_origin(url, origin):
    # TODO：比较解析后的协议、主机和有效端口。
    return None


def collect_catalog(start_url, fetch_html, max_pages=10):
    # TODO：串行翻页；复用你自己的第 35 题解析逻辑。
    return None


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 37 题待完成：翻页采集：不漏页、不重复、不跑出网站。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
