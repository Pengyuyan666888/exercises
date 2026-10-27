# 第 39 题｜遇到限流或暂时故障：有上限地重试
#
# 【场景】
# 目录接口偶尔繁忙。你希望短暂故障能恢复，但也不能一直请求、不停刷错误。
#
# 【开始条件】
# 完成第 38 题；可先用响应序列测试决策，再访问 /retry?key=新的测试名。
#
# 【先认识一个概念】
# 将 sleep_fn 作为函数参数，测试时可用记录等待秒数的替身，避免测试真的等待很久。max_attempts 包含第一次请求。
#
# 【题目要求】
# 1. 只对 429、503 和请求超时做重试；其他 4xx 立即结束。最大总尝试次数设为 3。
# 2. 本题 Retry-After 只处理非负数字秒数；有效时至少等待该值。缺失/无效时采用 0.5、1.0…秒退避。
# 3. 对大于 5 秒的有效 Retry-After 记录“延后执行”并停止本轮，不能把它截短成 5 秒继续请求。
# 4. 保存每次 status、attempt、wait_seconds、reason，输出 results/39/retry_report.json。成功后立即停止。
#
# 【验收：完成后亲自验证】
# 1. 固定序列 429→503→200：请求 3 次，等待 1 秒和 1 秒，总共 2 次等待。
# 2. 连续 503 且无 Retry-After：最多请求 3 次，只在前两次之后等待 0.5、1.0 秒。
# 3. 404 只请求一次；Retry-After=60 不继续请求；尝试耗尽后必须有明确失败结果。
#
# 【卡住时看提示】
# - 不要在最后一次失败后再 sleep；日志中的尝试次数从 1 开始。
# - 真实站点可能发送 HTTP 日期形式的 Retry-After；作为扩展实现，不要声称本题基础版已兼容所有格式。
#
# 【提交给老师】
# 重试报告，附上“最大尝试次数”和“最大重试次数”的区别。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 需要联网版时：在课程根目录另开终端运行 python tools/practice_server.py；完成后 Ctrl+C 停止。
# 素材：data/f39_retry_sequence.json、data/f33_site_contract.md

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "39"


def choose_wait(response_meta, attempt):
    # TODO：返回等待秒数或“停止/延后”决策。
    return None


def fetch_with_retry(url, request_fn, sleep_fn, max_attempts=3):
    # TODO：注入请求与等待函数，便于离线验收。
    return None


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 39 题待完成：遇到限流或暂时故障：有上限地重试。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
