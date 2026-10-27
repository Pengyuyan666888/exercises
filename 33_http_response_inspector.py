# 第 33 题｜给采集机器人做一张网页体检单
#
# 【场景】
# 你准备做一个商品目录助手。先判断拿到的是商品页、接口数据，还是错误页面，避免把 404 当成商品保存。
#
# 【开始条件】
# 完成 JSON 文件读取、字典和异常处理；这一题不联网。
#
# 【先认识一个概念】
# 字典查找可以给默认值：headers.get("Content-Type", "未知")。响应体的文本内容不能代替 HTTP 状态码。
#
# 【题目要求】
# 1. 读取 f33_http_responses.json，为每条记录生成 label、status、kind、action。
# 2. kind 取 html/json/unknown；从 Content-Type 的媒体类型判断，忽略 ; 后的 charset。
# 3. action：2xx 为 parse，404 为 stop，429/503 为 retry_later，其他状态为 inspect；错误响应也保留 kind。
# 4. 输出 results/33/http_report.md，写人能看懂的表格；展示 Retry-After（有则原样写出，没有则写 —）。
#
# 【验收：完成后亲自验证】
# 1. 5 条输入必须产生 5 行结果；“正常商品页”是 html / parse。
# 2. “地址不存在”是 json / stop；不能因为 body 可解析成 JSON 就当成功。
# 3. “服务器故障”缺少 Content-Type，应为 unknown / retry_later；429 等待提示为 2 秒。
#
# 【卡住时看提示】
# - 先写分类函数，再处理文件；先判断状态与内容类型两条不同维度。
# - 扩展：把 Content-Type 头名大小写不同的输入也纳入验证。
#
# 【提交给老师】
# http_report.md 与你的分类函数；说明为什么 HTTP 200 也不一定意味着业务成功。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 素材：data/f33_http_responses.json、data/f33_site_contract.md

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "33"


def inspect_response(record):
    # TODO：返回本条记录的分类结果；不要在这里写文件。
    return None


def build_report(records):
    # TODO：组织 Markdown 内容并返回字符串。
    return None


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 33 题待完成：给采集机器人做一张网页体检单。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
