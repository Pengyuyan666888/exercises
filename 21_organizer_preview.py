# -*- coding: utf-8 -*-
# 第 21 题｜给杂乱文件夹做一份整理预览
# 建议先完成：17、20。本题可独立使用，不需要上一题的答案文件。
# 练习知识：Path.iterdir、suffix、is_file、排序、dry-run
# 依赖：仅 Python 标准库
#
# 【你正在解决的实际问题】
# 下载目录很乱，但自动整理前，你希望先看到每个文件会被分到哪里。先做好能核对的整理计划。
#
# 【先看两个小例子；它们不是本题的答案】
# 路径例子：Path("NOTES.TXT").suffix.lower() 得到 ".txt"。
# 遍历例子：path.is_file() 区分文件与文件夹；这里只查看输入目录第一层。
#
# 【输入素材】
# - data/f21_inbox/
# - 数据均为人工编写的练习数据，不是真实个人或企业记录。
# - data/ 是原始素材。请保持原样；想加测试样例时放到本题 results 子目录。
#
# 【题目要求】
# 1. 只扫描 f21_inbox 第一层的文件，不递归；先按文件名排序，保证结果稳定。
# 2. .txt/.md 分到 documents，.csv/.json 分到 data，.log 分到 logs，其余分到 other。
# 3. 生成 plan.csv，列为 source、target、category；source 用相对 BASE 的路径。
# 4. target 写成 results/21/organized/<category>/<文件名>，使用统一的正斜线。
# 5. 此基础题只写整理计划，不移动、不删除、不复制原文件；生成 summary.json 分类计数。
# 6. 缺失的输入目录清楚报错；空目录生成有表头的空计划，分类计数均为 0。
#
# 【完成后的作品】
# results/21/plan.csv 和 summary.json：运行前可人工核对的文件整理计划。
#
# 【自己验收：至少检查以下情况】
# - 第一层共 6 个文件：documents=2、data=2、logs=1、other=1。
# - notes.TXT 正确分到 documents；nested/ignore.txt 不出现在计划里。
# - 空目录不崩溃；无后缀文件会进入 other。
# - 执行前后素材文件的数量和内容不变；organized 目录不需要实际存在。
#
# 【卡住时再看提示】
# - “决定去哪”与“实际执行”可以分开；本题重点是前者。
# - relative_to(BASE) 让计划不依赖你电脑的盘符；as_posix() 统一路径显示。
#
# 【选做挑战】
# - 增加 --apply-copy 开关，只复制到 results/21/organized；目标已存在时先报告冲突。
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
RESULT = BASE / "results" / "21"


def classify_file(path):
    # TODO: 根据扩展名返回类别名。
    return None


def build_plan(input_dir):
    # TODO: 返回所有待整理文件的计划；不进行文件移动。
    return None


def save_plan(plan, output_dir):
    # TODO: 保存预览表与计数。
    pass


def main():
    # TODO: 完成上面的函数后，在这里连接完整流程。
    print("第 21 题待完成：给杂乱文件夹做一份整理预览。请先阅读文件顶部的注释。")


if __name__ == "__main__":
    main()
