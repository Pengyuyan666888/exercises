# 第 36 题｜价格清洗与异常商品隔离
#
# 【场景】
# 价格缺失的商品如果被当成 0 元，就会让“最低价推荐”完全出错。你要建立可靠的商品数据入口。
#
# 【开始条件】
# 完成第 35 题；这题使用专门包含脏数据的 JSON，不需要联网。
#
# 【先认识一个概念】
# Decimal("1.25") 表示精确十进制数；金额可存为整数分。例如 1.25 元对应 125 分。None 表示缺失，不等于 0。
#
# 【题目要求】
# 1. 清理 name 两端空格；只接受以 ￥ 开头、非负且至多两位小数的价格文本，空格可先 strip。
# 2. 正常记录转为 id、name、price_cents、url；url 补为本地绝对地址。
# 3. 缺少价格或价格文本异常的记录进入 rejected.json，保留原记录和明确 reason，不能静默吞掉。
# 4. 分别输出 results/36/clean_products.json、rejected.json；原文件不变。
#
# 【验收：完成后亲自验证】
# 1. 5 条输入：3 条有效，2 条拒绝；有效 ID 是 P001、P002、P005。
# 2. P001 的 name 无首尾空格，price_cents=7900；P005 的 0.00 合法且为 0。
# 3. P003 原因为缺失价格，P004 原因为价格格式不支持；新测 ￥-1.00、￥3.999 都应拒绝。
#
# 【卡住时看提示】
# - 可以先用规则检查文本，再转换 Decimal；避免 float × 100 带来的舍入问题。
# - 扩展：对重复 id 做冲突报告，不要未经说明地覆盖。
#
# 【提交给老师】
# 两份 JSON 与你的价格验证函数；说明缺失值为什么不填 0。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 需要联网版时：在课程根目录另开终端运行 python tools/practice_server.py；完成后 Ctrl+C 停止。
# 素材：data/f36_raw_products.json

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "36"


def parse_price_cents(price_text):
    # TODO：成功返回整数分；失败采用你定义且一致的错误方式。
    return None


def clean_products(records, base_url):
    # TODO：返回有效记录与拒绝记录两个集合。
    return None


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 36 题待完成：价格清洗与异常商品隔离。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
