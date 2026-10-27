# -*- coding: utf-8 -*-
# 第 31 题｜不用把整张表读回 Python，也能回答消费问题
# 建议先完成：18、30。本题可独立使用，不需要上一题的答案文件。
# 练习知识：SQL WHERE、GROUP BY、SUM、COUNT、HAVING、ORDER BY
# 依赖：仅 Python 标准库
#
# 【你正在解决的实际问题】
# 账本越来越大。你希望数据库直接告诉你某月按分类花了多少、哪些类别超过预算，而不是把所有行先读到 Python 再循环。
#
# 【先看两个小例子；它们不是本题的答案】
# 聚合例子：SELECT COUNT(*) FROM records 是“数记录”，不是读取全部记录。
# 筛选例子：日期按 YYYY-MM-DD 保存时，可以用起止边界筛选一个月份。
#
# 【输入素材】
# - data/f31_expenses.csv
# - 数据均为人工编写的练习数据，不是真实个人或企业记录。
# - data/ 是原始素材。请保持原样；想加测试样例时放到本题 results 子目录。
#
# 【题目要求】
# 1. 本题使用自己的 results/31/expenses.db 和 f31_expenses.csv；不依赖第 30 题的数据库。
# 2. 独立完成最小建表与导入流程，表结构沿用上一题文字规范，金额按整数分保存，编号唯一。
# 3. 用 SQL 查询每个月的 count 和 total_cents；不能在 Python 中重新逐行分组。
# 4. 查询 2026 年 10 月各分类的 count 和 total_cents，按金额降序；金额相同时按类别名升序。
# 5. 用 HAVING 查询该月 total_cents > 5000 的类别，阈值作为参数传入。
# 6. 输出 summary.json，含 monthly、categories、over_budget；每个列表包含可解释的字段名。
# 7. 日期、月份边界和阈值通过占位符传给查询，不把用户输入拼进 SQL。
#
# 【完成后的作品】
# results/31/expenses.db 和 summary.json：由 SQL 生成的月度、分类与超预算报告。
#
# 【自己验收：至少检查以下情况】
# - 2026-09 为 2 笔 5000 分；2026-10 为 6 笔 14590 分。
# - 10 月类别依次为餐饮 3 笔 7200 分、办公 1 笔 5990 分、交通 2 笔 1400 分。
# - 超过 5000 分的类别为餐饮、办公；恰好等于阈值不算超过。
# - 查询 2026-08 时分类与超预算列表为空，不报错；重复准备素材不会重复入账。
#
# 【卡住时再看提示】
# - WHERE 在分组前筛记录，HAVING 在分组后筛统计结果。
# - 选择半开区间：大于等于本月第一天，小于下月第一天，避免手算每月天数。
#
# 【选做挑战】
# - 用 EXPLAIN QUERY PLAN 看按日期查询的计划，再为 date 增加索引并比较。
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
RESULT = BASE / "results" / "31"


def prepare_database(csv_path, database_path):
    # TODO: 最小建表与幂等导入；可以参考你自己第 30 题的思路但不能依赖其文件。
    pass


def monthly_totals(database_path):
    # TODO: 在 SQL 中完成月份聚合。
    return None


def category_totals(database_path, start_date, end_date):
    # TODO: 在 SQL 中筛选并按分类聚合。
    return None


def categories_over_budget(database_path, start_date, end_date, threshold_cents):
    # TODO: 使用 HAVING 与参数化查询。
    return None


def main():
    # TODO: 完成上面的函数后，在这里连接完整流程。
    print("第 31 题待完成：不用把整张表读回 Python，也能回答消费问题。请先阅读文件顶部的注释。")


if __name__ == "__main__":
    main()
