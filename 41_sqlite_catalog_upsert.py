# 第 41 题｜反复采集也不重复：建立商品资料库
#
# 【场景】
# 同一商品每天都会被采集到。数据库应该更新它的价格，而不是每天新增一行重复商品。
#
# 【开始条件】
# 完成 SQLite 入门与第 40 题；本题只用标准库 sqlite3。
#
# 【先认识一个概念】
# 幂等：同一批输入执行两次，最终业务数据状态与执行一次相同。主键用于稳定识别一件商品，名称可能会变化。
#
# 【题目要求】
# 1. 建立 results/41/catalog.sqlite，products 表以 id 为主键，包含 name、price_cents、stock。
# 2. 依次导入 f41_catalog_updates.json 的 3 条记录；存在相同 id 时更新字段，使用参数绑定，不拼接 SQL 值。
# 3. 一次导入作为一个事务；出现非法负价格时整批回滚，不能留下一半更新。
# 4. 输出 results/41/database_summary.json（商品数、指定商品价格）；数据库连接用后关闭。
#
# 【验收：完成后亲自验证】
# 1. 首次导入后是 2 件商品，P001 最新 price_cents=6900、stock=10。
# 2. 相同输入再导入一次，仍为 2 件，业务字段不变。
# 3. 在一批中先更新 P001 再加入负价格记录，整批失败后 P001 应保持该批开始前的值。
#
# 【卡住时看提示】
# - 可先检查 sqlite3.sqlite_version；可使用 ON CONFLICT(id) DO UPDATE。
# - 把验收用数据库放在独立 results/41/test.sqlite；不要删除自己的正常练习成果。
#
# 【提交给老师】
# catalog.sqlite、摘要与回滚场景的运行记录；解释为什么名称不能充当主键。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 素材：data/f41_catalog_updates.json

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "41"


def initialize_database(connection):
    # TODO：建表，声明主键与合理约束。
    pass


def import_batch(connection, products):
    # TODO：验证记录并在同一事务内插入或更新。
    pass


def summarize_database(connection):
    # TODO：查询结果，而不是只打印“导入成功”。
    return None


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 41 题待完成：反复采集也不重复：建立商品资料库。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
