# 第 55 题｜门禁巡检提速：先量，再换数据结构
# 前置题：10, 15, 54（本题不读取之前题目的答案）
# 新概念：cProfile、perf_counter、集合索引与公平基准
# 交付物：results/55/benchmark.json 与 unauthorized.csv
# 数据：data/f55_badge_access.json
#
# 真实任务
#     你需要将一天的刷卡记录与有效员工名单比较。旧方案对每次刷卡都遍历完整名单。
#     要保留原始刷卡顺序和重复事件，同时让大样本更快。
#
# 新概念小例子
#     x in [a, b, c] 通常逐项比较，x in {a, b, c} 通常借助哈希查找。
#     建立 set 本身也有成本，应该纳入你实际运行流程的计时。
#     cProfile 帮你找热点，perf_counter 帮你量持续时间；不能靠感觉猜瓶颈。
#
# 题目要求
#     1. baseline(allowed, swipes) 用列表成员检查，返回非法刷卡列表，保留重复和顺序。
#     2. optimized 使用一次性建立的索引；与 baseline 的输出完全一致。
#     3. 使用确定性的模拟数据生成规模 1000/5000/10000 的员工表与等长刷卡表。
#        约定偶数序号 i 的刷卡为员工 ID，奇数为不存在的 VISITOR-{i}。
#     4. 每种规模至少计时 5 次，报告中位数、输入规模、两方案输出是否一致。
#        数据生成与导出不计入核心计时，建立查询索引计入 optimized 总耗时。
#     5. 用 cProfile 观察一次基线；用朴素语言解释成本如何随 N、M 变化。
#        不以“必须快 10 倍”作为验收，绝对时间受设备影响。
#
# 验收案例
#     A. 样本输出 ['X999', 'X999']，不能去重成一个非法刷卡事件。
#     B. allowed=[] 时所有 swipes 非法；swipes=[] 时结果为空。
#     C. allowed 含重复员工不改变结果；两方案对三种规模逐项一致。
#     D. 1000 条刷卡的生成规则应产生 500 条非法事件；重复执行数据相同。
#
# 提示：不要在每次循环里重新 set(allowed)；解释为什么这样会失去优化意义。
# 扩展：比较从文件逐行检查与全部加载的内存差异，再思考名单过大时数据库索引的作用。
# 提交：本文件、基准报告、非法刷卡表，以及你观察到的热点，不夸大单次计时结论。

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
OUTPUT = BASE / "results" / "55"

def baseline(allowed: list[str], swipes: list[str]) -> list[str]:
    raise NotImplementedError("实现易理解的基线")


def optimized(allowed: list[str], swipes: list[str]) -> list[str]:
    raise NotImplementedError("建立索引，保留事件顺序")


def make_benchmark_data(size: int):
    raise NotImplementedError("生成确定性测试数据")


def benchmark():
    raise NotImplementedError("重复计时、校验等价并保存报告")


def main():
    # 完成函数和验收后，再将本行替换成实际的调用流程；原始模板不会读写数据或联网。
    print("第 55 题待完成：门禁巡检提速：先量，再换数据结构。请先读注释，再补全 TODO。")


if __name__ == "__main__":
    main()
