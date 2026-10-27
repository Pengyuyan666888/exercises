# 第 54 题｜接手有 bug 的预约计费模块：先写验收再修复
# 前置题：15, 20, 49（本题不读取之前题目的答案）
# 新概念：unittest、边界用例、回归测试与缺陷定位
# 交付物：results/54/test_pricing.py、修复后的本文件、测试运行记录
# 数据：按下面给定的样例自行构造，不依赖外部网站
#
# 真实任务
#     创客实验室按小时预约工位，旧函数偶尔收费错误。下面是刻意保留缺陷的遗留实现。
#     你要根据合同写测试、证明旧代码失败，再修复；不要为了通过旧结果而改合同。
#
# 新概念小例子
#     在 unittest.TestCase 中用 self.assertEqual(actual, expected) 比较结果。
#     with self.assertRaises(ValueError): ... 用于检查错误输入确实被拒绝。
#     好测试来自业务要求，不能只是把实现代码复制进测试再相互验证。
#
# 计费合同（金额单位：分）
#     1. minutes 必须是 int，范围 1~1440，拒绝 bool、字符串和浮点数。
#        member 必须是 bool，拒绝 'yes' 和 1。
#     2. 每开始 60 分钟收 1200 分，哪怕只使用 1 分钟；最高原价 8000 分。
#     3. 会员在封顶后的金额上打 8 折；结果为整数分。
#     4. 非法参数统一抛 ValueError；函数无读写文件、无打印、无修改全局状态。
#
# 题目要求
#     1. 在 results/54/test_pricing.py 写测试，至少覆盖下面 8 类场景。
#        用 importlib.util 从本题文件加载模块，或在扩展中提取成可导入 pricing.py。
#     2. 先运行原函数的测试并记录至少 3 个失败，再修复 quote_price。
#     3. 用 unittest 跑全部测试，记录通过数；也可选 pytest，不必同时安装两套工具。
#     4. 为每处修复写一句“触发条件→错误结果→正确结果”的解释。
#
# 验收案例
#     A. 非会员 minutes=1、59、60 均为 1200；61 为 2400。
#     B. 非会员 420 为 8000；会员 420 为 6400，验证先封顶再打折。
#     C. 会员 1 为 960；非会员 1440 为 8000。
#     D. minutes=0、-1、1441、True、1.0、'60'、None 都抛 ValueError。
#     E. member=1、'yes'、None 都抛 ValueError；相同参数重复调用得到相同结果。
#     F. 检查跨边界的 59/60/61 和 360/361，不能只测一个普通值。
#
# 提示：考虑整除与向上取整的差别；bool 与 int 的关系容易漏测。
# 扩展：加入单调性测试——非会员使用时长增加时费用不能下降；说明该性质不能代替具体案例。
# 提交：本文件、测试文件、修复前后测试记录，任选一个 bug 解释根因。

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
OUTPUT = BASE / "results" / "54"

def quote_price(minutes, member=False):
    """刻意有缺陷的遗留代码：先测试，再按合同修复。"""
    if minutes < 0:
        raise ValueError("使用时长不能为负数")
    price = (minutes // 60) * 1200
    if member:
        price = int(price * 0.8)
    return min(price, 8000)


def run_manual_checks():
    # TODO：这里可以先放几条 assert，正式测试单独放在 OUTPUT/test_pricing.py。
    raise NotImplementedError("补充来自计费合同的测试")


def main():
    # 完成函数和验收后，再将本行替换成实际的调用流程；原始模板不会读写数据或联网。
    print("第 54 题待完成：接手有 bug 的预约计费模块：先写验收再修复。请先读注释，再补全 TODO。")


if __name__ == "__main__":
    main()
