# 第 34 题｜网站在线状态巡检器
#
# 【场景】
# 小店主希望每天打开一份状态报告，知道商品服务正常、地址写错，还是响应太慢。
#
# 【开始条件】
# 完成第 33 题。首次使用 requests：python -m pip install requests。
#
# 【先认识一个概念】
# 异常对象可以转成消息：str(error)。requests.Timeout 与 requests.RequestException 可分别处理；更具体的异常放在前面。
#
# 【题目要求】
# 1. 启动 tools/practice_server.py，检查 /health、/status/404、/health?delay=1 三个地址。
# 2. 为请求明确设置 timeout=0.2；使用实际 response.status_code 判断结果，不能所有异常都写成“网络断开”。
# 3. 区分 ok、http_error、timeout、connection_error；给每个地址保存 status（未收到则 None）和 message。
# 4. 输出 results/34/health_report.json。只在 main 中发起网络请求；函数接受 URL 与 timeout 参数。
#
# 【验收：完成后亲自验证】
# 1. 服务运行时 /health 为 ok 且 status=200；JSON 的 service 为 python-practice。
# 2. /status/404 应为 http_error、status=404，程序继续检查后续地址。
# 3. /health?delay=1 在 0.2 秒超时设置下应归类 timeout；关闭服务后 /health 应归类 connection_error。
#
# 【卡住时看提示】
# - 函数里按需 import requests；读取响应 JSON 前先判断成功状态和内容类型。
# - 本地服务本身不依赖 requests；不要仅靠浏览器能打开就跳过异常场景。
#
# 【提交给老师】
# health_report.json；提交 timeout 和 HTTP 错误分别怎么处理的说明。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 需要联网版时：在课程根目录另开终端运行 python tools/practice_server.py；完成后 Ctrl+C 停止。
# 素材：data/f33_site_contract.md

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "34"


ORIGIN = "http://127.0.0.1:8765"


def check_url(url, timeout=0.2):
    # TODO：在此函数内 import requests；返回结构化结果。
    return None


def save_report(report):
    # TODO：只写 RESULT / "health_report.json"。
    pass


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 34 题待完成：网站在线状态巡检器。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
