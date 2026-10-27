# -*- coding: utf-8 -*-
# 第 24 题｜把账单程序变成真正能重复使用的命令行工具
# 建议先完成：18、20。本题可独立使用，不需要上一题的答案文件。
# 练习知识：argparse、命令行参数、退出状态、help
# 依赖：仅 Python 标准库
#
# 【你正在解决的实际问题】
# 你不想每次筛选分类都打开代码修改变量。给工具增加命令行参数，别人也可以直接使用。
#
# 【先看两个小例子；它们不是本题的答案】
# 命令行例子：python tool.py --city 上海 中，--city 是参数名，上海是参数值。
# argparse 例子：parser.add_argument("--city", default="杭州") 声明一个可选参数。
#
# 【输入素材】
# - data/f18_expenses.csv
# - 数据均为人工编写的练习数据，不是真实个人或企业记录。
# - data/ 是原始素材。请保持原样；想加测试样例时放到本题 results 子目录。
#
# 【题目要求】
# 1. 支持 --input（CSV 路径，默认素材）、--category（可选精确分类筛选）、--output（输出文件名）。
# 2. --output 默认为 summary.json，只允许不含路径的 .json 文件名，最终统一写到 results/24。
# 3. 没有 --category 时统计全部；传入不存在的分类时 count=0、total=0，不算运行失败。
# 4. 输出 JSON 至少包含 category、count、total，金额保留两位小数的显示形式由你决定并注明。
# 5. 实现 --help 的中文说明；输入文件缺失或参数非法时显示清楚错误并返回非 0 状态。
# 6. 将解析参数和业务统计分开；函数可接收 argv，方便不通过真实终端测试。
#
# 【完成后的作品】
# results/24/<自选文件名>.json，以及一个可以用 --help 自我说明的账单工具。
#
# 【自己验收：至少检查以下情况】
# - 在课程根目录运行 python exercises/24_expense_cli.py --category 餐饮：3 笔、72.00。
# - 不指定分类：6 笔、145.90；筛选不存在的分类：0 笔、0.00。
# - --help 显示用法且不读账单、不生成文件。
# - --output ../outside.json 必须被拒绝；不存在的 --input 给出错误和非 0 退出状态。
#
# 【卡住时再看提示】
# - argparse.ArgumentParser() 会提供 --help；不要自己手写字符串拆分参数。
# - Path(name).name 是否等于原值可以辅助识别路径，但也应明确拒绝 / 和反斜线。
#
# 【选做挑战】
# - 增加 --min-amount 参数，并说明它与分类筛选组合时的规则。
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
RESULT = BASE / "results" / "24"


def build_parser():
    # TODO: 创建并返回参数解析器。
    return None


def summarize_file(path, category=None):
    # TODO: 独立实现读取与筛选，不依赖第 18 题答案。
    return None


def run_cli(argv=None):
    # TODO: 解析参数、调用业务函数、保存报告并返回退出状态。
    return None


def main():
    # TODO: 完成上面的函数后，在这里连接完整流程。
    print("第 24 题待完成：把账单程序变成真正能重复使用的命令行工具。请先阅读文件顶部的注释。")


if __name__ == "__main__":
    main()
