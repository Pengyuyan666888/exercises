# -*- coding: utf-8 -*-
# 第 30 题｜让账本拥有不会重复入账的数据库
# 建议先完成：18、20、25。本题可独立使用，不需要上一题的答案文件。
# 练习知识：sqlite3、建表、参数化 SQL、主键、整数金额、事务
# 依赖：仅 Python 标准库
#
# 【你正在解决的实际问题】
# 每天导出一次 CSV 时，经常把同一笔账重复导入。用数据库保存稳定的账目编号，让重复运行不会把支出翻倍。
#
# 【先看两个小例子；它们不是本题的答案】
# SQL 参数例子：cursor.execute("SELECT ? AS label", ("示例",)) 把数据与 SQL 语句分开。
# 金额例子：用整数分存储人民币；1.23 元保存为 123，显示时再换算。
#
# 【输入素材】
# - data/f30_expenses.csv
# - data/f30_literal.csv
# - 数据均为人工编写的练习数据，不是真实个人或企业记录。
# - data/ 是原始素材。请保持原样；想加测试样例时放到本题 results 子目录。
#
# 【题目要求】
# 1. 建立 results/30/expenses.db，表 expenses 字段为 expense_id、date、category、amount_cents、note。
# 2. expense_id 为文本主键，amount_cents 为非负整数，其余为文本；明确必要字段不可为空。
# 3. 读取 f30_expenses.csv，把两位小数金额精确换成分；建议 Decimal，不依赖二进制浮点的巧合。
# 4. 使用占位符插入数据，不能用 f-string 拼接账单字段到 SQL。
# 5. 同一 expense_id 已存在时跳过，保留数据库原值；报告本次 added 与 skipped。
# 6. 导入结束后查询总行数与总金额，保存 import_summary.json；连接正确提交并关闭。
# 7. 固定素材全部合法；独立输入中的非法金额应拒绝，不能被数据库静默改成别的数值。
#
# 【完成后的作品】
# results/30/expenses.db 与 import_summary.json：重复导入仍保持正确的持久账本。
#
# 【自己验收：至少检查以下情况】
# - 全新数据库首次导入：added=6、skipped=0，数据库 6 行，总额 14590 分。
# - 第二次导入相同文件：added=0、skipped=6，仍为 6 行和 14590 分。
# - 在独立的 results/30/test_literal.db 导入 f30_literal.csv，分类特殊字符被原样保存，表依然存在。
# - 同一编号换了金额再次导入，仍保留原值；只含表头时新增与跳过数量都是 0。
#
# 【卡住时再看提示】
# - 可以研究 INSERT ... ON CONFLICT(expense_id) DO NOTHING，只忽略预期的编号冲突。
# - 连接的上下文管理器负责事务，但不自动替代所有连接关闭需求；记得明确关闭。
#
# 【选做挑战】
# - 比较“重复就跳过”与“更新已有账目”两种规则，给后者增加明确开关。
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
RESULT = BASE / "results" / "30"


def initialize_database(database_path):
    # TODO: 建表；调用前确保父目录存在。
    pass


def import_expenses(database_path, csv_path):
    # TODO: 参数化导入，返回新增与跳过数量。
    return None


def database_totals(database_path):
    # TODO: 查询数据库实际行数和金额，不能只相信导入时的计数。
    return None


def main():
    # TODO: 完成上面的函数后，在这里连接完整流程。
    print("第 30 题待完成：让账本拥有不会重复入账的数据库。请先阅读文件顶部的注释。")


if __name__ == "__main__":
    main()
