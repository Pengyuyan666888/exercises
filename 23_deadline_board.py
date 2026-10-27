# -*- coding: utf-8 -*-
# 第 23 题｜制作不会把今天和明天搞混的待办看板
# 建议先完成：19–20、22。本题可独立使用，不需要上一题的答案文件。
# 练习知识：datetime.fromisoformat、timedelta、固定时间测试、排序
# 依赖：仅 Python 标准库
#
# 【你正在解决的实际问题】
# 团队待办表有具体截止时间。你希望程序给出逾期、此刻到期、今日待办和未来待办，并指出坏日期。
#
# 【先看两个小例子；它们不是本题的答案】
# 时间例子：datetime.fromisoformat("2026-10-01T08:30:00") 得到可比较的时间对象。
# 时差例子：delta.total_seconds() / 3600 得到小时差，包含负数和小数。
#
# 【输入素材】
# - data/f23_deadlines.json
# - 数据均为人工编写的练习数据，不是真实个人或企业记录。
# - data/ 是原始素材。请保持原样；想加测试样例时放到本题 results 子目录。
#
# 【题目要求】
# 1. 本题全部采用同一地区的本地时间，不含时区；参考时间固定为 2026-10-12T09:00:00。
# 2. deadline < now 为 expired，== now 为 due_now；更晚但同一天为 today，其余为 upcoming。
# 3. 非法日期保留记录，status="invalid"，remaining_hours=null，并附错误原因。
# 4. 合法记录计算 remaining_hours；负数保留，以便看出已经逾期多久。
# 5. 合法记录按截止时间升序排列，非法记录放到最后，写出 board.json 和易读的 board.txt。
# 6. 把 now 作为函数参数传入，测试时不要直接依赖电脑当前时间。
#
# 【完成后的作品】
# results/23/board.json 和 board.txt：有明确截止时间和逾期时长的任务看板。
#
# 【自己验收：至少检查以下情况】
# - T1/T2/T3/T4/T5 状态依次为 expired、due_now、today、upcoming、invalid。
# - 对应 remaining_hours 为 -15、0、9、48、None。
# - 截止时间恰好等于参考时间必须归为 due_now；不能被 today 分支抢走。
# - 跨午夜的更晚时间属于 upcoming；空待办列表仍能生成空看板。
#
# 【卡住时再看提示】
# - 先处理严格早于和恰好等于的情况，再比较 date()。
# - JSON 中的 null 对应 Python 的 None；日期对象保存前先转为字符串。
#
# 【选做挑战】
# - 增加“未来 24 小时内”的提醒标签；思考它和“今天”为什么不同。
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
RESULT = BASE / "results" / "23"


REFERENCE_TIME = "2026-10-12T09:00:00"


def classify_task(task, now):
    # TODO: 返回带状态与小时差的新记录。
    return None


def build_board(tasks, now):
    # TODO: 逐条分类并排序。
    return None


def save_board(board, output_dir):
    # TODO: 保存机器可读与人可读的两种结果。
    pass


def main():
    # TODO: 完成上面的函数后，在这里连接完整流程。
    print("第 23 题待完成：制作不会把今天和明天搞混的待办看板。请先阅读文件顶部的注释。")


if __name__ == "__main__":
    main()
