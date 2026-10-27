# 第 43 题｜给采集任务做一份运行诊断报告
#
# 【场景】
# 用户只看到“没采全”，却不知道是网页不存在还是网络超时。你要让一次失败能够被定位和复现。
#
# 【开始条件】
# 完成第 42 题。先用固定事件列表生成报告，再接入自己采集器的真实运行事件。
#
# 【先认识一个概念】
# JSONL 每行是一个独立 JSON 对象；logging 的 warning 可表示可恢复问题，error 表示操作失败。指标先定义分母，再计算比例。
#
# 【题目要求】
# 1. 按样本事件定义 attempted、succeeded（2xx 且无 error）、failed、success_rate、average_elapsed_ms。
# 2. 完整事件写 results/43/run.jsonl；失败事件另写 failures.jsonl；摘要写 run_summary.json。
# 3. 每条真实运行记录补 run_id、UTC 时间、URL、status、elapsed_ms、error；请求参数中若有 token/key 等秘密须脱敏。
# 4. 零次请求时 success_rate 和 average_elapsed_ms 使用 None，避免除零，也不虚报 100%。
#
# 【验收：完成后亲自验证】
# 1. 4 条样本：attempted=4、succeeded=2、failed=2、success_rate=0.5、average_elapsed_ms=40。
# 2. 失败清单 2 行，分别保留 HTTP 404 与 timeout；JSONL 每一行独立可解析。
# 3. 空事件得到 attempted=0，比例与平均耗时为 None；带 token=secret 的测试 URL 不得在日志中原样出现。
#
# 【卡住时看提示】
# - 成功率分母是请求尝试数，若同一页面重试 3 次就有 3 次尝试；业务页成功数可另设指标。
# - 记录异常类型和简短原因；避免日志把整份响应体、隐私数据或凭据都保存下来。
#
# 【提交给老师】
# 三份诊断文件，并说明成功率的分母和重试计数口径。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 素材：data/f43_run_events.json

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "43"


def redact_url(url):
    # TODO：保留可诊断信息，脱敏敏感查询参数。
    return None


def summarize_events(events):
    # TODO：按题目给定口径计算，处理零次请求。
    return None


def export_diagnostics(events, output_dir):
    # TODO：生成 JSONL、失败清单和摘要。
    pass


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 43 题待完成：给采集任务做一份运行诊断报告。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
