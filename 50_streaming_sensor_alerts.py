# 第 50 题｜传感器流水线：一条一条处理大文件
# 前置题：20, 49（本题不读取之前题目的答案）
# 新概念：迭代器、生成器、惰性求值与有界内存
# 交付物：results/50/alerts.csv 与 rejected.csv
# 数据：data/f50_sensor_stream.csv
#
# 真实任务
#     传感器每天生成上百万行记录。你只需要导出温度严格大于 80℃ 的报警，
#     没必要先把整个文件读到内存中。这里只用小样本验证规则，再扩展到大文件。
#
# 新概念小例子
#     def letters():
#         yield "A"
#         yield "B"
#     next(letters()) 得到第一项；生成器只有被迭代时才继续执行。
#     注意：with open(...) 的作用域要覆盖 yield，不能先关文件再返回其迭代器。
#
# 题目要求
#     1. iter_rows(path) 每次 yield (line_number, raw_row)；raw_row 为原始行字典，
#        line_number 是 CSV 原始行号；禁止 read_text().splitlines() 和 list(reader)。
#     2. 将温度转成有限浮点数，bad/nan/inf 以及缺失值记入 rejected.csv。
#        rejected 包含 CSV 的原始行号（标题为第 1 行）、原值与简短原因。
#     3. iter_alerts(rows, threshold) 只输出 temperature_c > threshold 的有效行。
#        报警保留 sensor_id、timestamp、temperature_c，顺序与输入一致。
#     4. 主流程边读边写，记录 seen/valid/rejected/alerts，最后输出一句操作摘要。
#        不要为了计数将迭代器重复消费；额外内存不随行数线性增长。
#     5. 异常行与正常未报警行分开统计。可以用一个小 Stats 对象传递计数。
#
# 验收案例
#     A. 样本 seen=8、valid=6、rejected=2、alerts=3；报警温度顺序为 82、81、90。
#     B. 温度恰好 80 不报警；坏数据位于文件第 6、9 行。
#     C. 只有表头的文件生成两份只有表头的报告，各计数为 0。
#     D. 将有效样本重复很多次后仍逐行处理；说明你用什么证据证明没有存下全部行。
#
# 提示：先把验证与过滤分开；math.isfinite 能识别 NaN 和无穷。
# 扩展：加入最近 10 条读数的滑动均值，窗口用 deque(maxlen=10)，不要无限保留历史。
# 提交：本文件、两份报告、计数和一次大样本内存观察；说明为何生成器不能随意读两遍。

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
OUTPUT = BASE / "results" / "50"

def iter_rows(path: Path):
    # TODO：建议 yield (line_number, raw_row)，让后续能定位错误。
    raise NotImplementedError("实现逐行读取")


def iter_valid_rows(rows, rejected_writer, stats):
    raise NotImplementedError("验证有限温度并逐条记录错误")


def iter_alerts(rows, threshold=80.0):
    raise NotImplementedError("实现惰性报警过滤")


def export_alerts(source: Path, destination: Path):
    raise NotImplementedError("连接读取、验证、过滤和输出")


def main():
    # 完成函数和验收后，再将本行替换成实际的调用流程；原始模板不会读写数据或联网。
    print("第 50 题待完成：传感器流水线：一条一条处理大文件。请先读注释，再补全 TODO。")


if __name__ == "__main__":
    main()
