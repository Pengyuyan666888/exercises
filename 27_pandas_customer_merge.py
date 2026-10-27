# -*- coding: utf-8 -*-
# 第 27 题｜把两张对不齐的业务表清洗并合并
# 建议先完成：18、20、26。本题可独立使用，不需要上一题的答案文件。
# 练习知识：pandas、to_numeric、drop_duplicates、merge、缺失值
# 依赖：第三方 pandas（学到本题再按注释安装）
#
# 【你正在解决的实际问题】
# 订单表来自系统导出，客户表来自人工维护。编号有空格、订单有重复，还有客户信息缺失；你要交付一张可信的联合表。
#
# 【先看两个小例子；它们不是本题的答案】
# 安装本阶段依赖：python -m pip install pandas。
# 表格例子：df["name"].str.strip() 可清除首尾空格；to_numeric(..., errors="coerce") 会把坏数字变成缺失值。
#
# 【输入素材】
# - data/f27_orders.csv
# - data/f27_customers.csv
# - 数据均为人工编写的练习数据，不是真实个人或企业记录。
# - data/ 是原始素材。请保持原样；想加测试样例时放到本题 results 子目录。
#
# 【题目要求】
# 1. 读取两个 CSV；把订单和客户的 customer_id 都作为文本处理并去掉首尾空格。
# 2. 先按 order_id 去重，保留原始顺序中第一次出现的记录；再把 amount 转为数字。
# 3. 金额无法转换或小于 0 的订单拒绝；保留拒绝数量。素材没有无穷大，选做可补充检查。
# 4. 用左连接把客户资料补进订单，确保缺失客户不会导致订单丢失。
# 5. 找不到客户时 customer_name="未知客户"、region="未知区域"；输出 enriched_orders.csv。
# 6. summary.json 记录 raw_rows、duplicate_rows、invalid_rows、accepted_rows、unknown_customers、total。
#
# 【完成后的作品】
# results/27/enriched_orders.csv 与 summary.json：保留未知客户的完整清洗结果。
#
# 【自己验收：至少检查以下情况】
# - 原始订单 6 行；重复 1 行，去重后坏金额 2 行，最终保留 3 行，总额 2450.00。
# - O001 匹配到 C01 的示例企业甲；前后的空格不影响匹配。
# - O004 保留下来，金额 450，客户名与地区使用未知占位；unknown_customers=1。
# - 同一个 order_id 两行内容不同也遵守“保留第一行”；只有表头时输出合法空表。
#
# 【卡住时再看提示】
# - 把每一步前后的行数记下来，比只看最终结果更容易定位数据丢失。
# - 保存 CSV 时注意 index=False，别把 pandas 行索引当成业务字段。
#
# 【选做挑战】
# - 验证客户编号唯一，避免合并后行数膨胀；可研究 merge 的 validate 参数。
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
RESULT = BASE / "results" / "27"


def load_and_clean_orders(path):
    # TODO: 按需导入 pandas，返回清洗表与各类计数。
    return None


def enrich_orders(orders, customers_path):
    # TODO: 返回补全客户资料后的表格。
    return None


def export_tables(orders, statistics, output_dir):
    # TODO: 输出 CSV 与 JSON。
    pass


def main():
    # TODO: 完成上面的函数后，在这里连接完整流程。
    print("第 27 题待完成：把两张对不齐的业务表清洗并合并。请先阅读文件顶部的注释。")


if __name__ == "__main__":
    main()
