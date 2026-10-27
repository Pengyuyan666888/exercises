# -*- coding: utf-8 -*-
# 第 22 题｜从后台日志里找出慢任务和失败任务
# 建议先完成：17–20。本题可独立使用，不需要上一题的答案文件。
# 练习知识：re.fullmatch、命名捕获组、文本结构提取
# 依赖：仅 Python 标准库
#
# 【你正在解决的实际问题】
# 自动生成发票的程序留下了一堆日志。你希望得到一张任务表，看到每个任务耗时，以及哪些任务失败了。
#
# 【先看两个小例子；它们不是本题的答案】
# 正则例子：re.findall(r"\d+", "箱子12个，笔3支") 得到 ["12", "3"]。
# 匹配例子：re.fullmatch 检查整行是否符合规则；匹配失败时结果为 None。
#
# 【输入素材】
# - data/f22_jobs.log
# - 数据均为人工编写的练习数据，不是真实个人或企业记录。
# - data/ 是原始素材。请保持原样；想加测试样例时放到本题 results 子目录。
#
# 【题目要求】
# 1. 逐行解析素材；合法结构为 YYYY-MM-DD HH:MM:SS LEVEL job=INV-四位数字 duration_ms=非负整数。
# 2. LEVEL 只接受 INFO 或 ERROR；空格位置与素材一致。本题只检查日期的形状，真实日期校验见第 23 题。
# 3. 提取 timestamp、level、job_id、duration_ms，保留原始行号，生成 tasks.csv。
# 4. 无法匹配的行写入 rejected.json，包含 line 与 raw_text。
# 5. 生成 summary.json：有效/拒绝数量、错误任务数量、总耗时与平均耗时，平均保留两位小数。
# 6. 另列出 duration_ms >= 300 的慢任务编号；保留源文件顺序。
#
# 【完成后的作品】
# results/22/tasks.csv、rejected.json、summary.json：可筛选的日志分析结果。
#
# 【自己验收：至少检查以下情况】
# - 有效 3 行、拒绝 2 行；拒绝行号为 3 和 5。
# - ERROR 任务 1 个；总耗时 920 ms，平均 306.67 ms。
# - 慢任务为 INV-1002、INV-1003；恰好 300 ms 也算慢任务。
# - 空文件：数量与总耗时为 0，平均耗时为 None，不发生除零错误。
#
# 【卡住时再看提示】
# - 原始字符串 r"..." 通常适合写正则；可以先只匹配 job 编号，再逐步扩展。
# - 命名组 (?P<name>...) 可以让提取结果比 group(1) 更好理解。
#
# 【选做挑战】
# - 把慢任务阈值变成函数参数，并增加 WARNING 日志类型。
#
# 【提交给我时】
# - 发来你填好的本题 .py 文件，以及一份运行结果或输出文件截图。
# - 说清楚：哪个地方是你自己想通的，哪里还不确定；有报错请贴完整报错。
# - 我会先看需求是否满足，再解释写法、边界情况与可读性，最后给下一步建议。
# - 不必一次做到选做挑战。先把基础要求完成，就可以发给我。
#
# 【动手区】
# - 下面是空白骨架。return None / pass 都是占位，不是已经写好的功能。
# - 可以改函数名、增加函数；保留清晰的输入、处理、输出职责即可。
# - 原样运行只显示提示；完成后再把 main() 改成真正的入口。
# - 所有生成文件都保存在 RESULT 内；写文件前自行创建该目录。

from pathlib import Path

# 以下三行是提供好的路径脚手架，不用背：BASE 定位课程根目录，与终端所在目录无关。
BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "22"


def parse_log_line(text):
    # TODO: 返回一条结构化记录，格式不符时返回 None。
    return None


def analyze_log(path, slow_threshold_ms=300):
    # TODO: 汇总合法记录和无法识别的行。
    return None


def export_analysis(analysis, output_dir):
    # TODO: 保存三份结果。
    pass


def main():
    # TODO: 完成上面的函数后，在这里连接完整流程。
    print("第 22 题待完成：从后台日志里找出慢任务和失败任务。请先阅读文件顶部的注释。")


if __name__ == "__main__":
    main()
