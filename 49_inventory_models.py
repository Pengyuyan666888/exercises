# 第 49 题｜维修仓库：让对象守住库存规则
# 前置题：13, 14, 19, 32（本题不读取之前题目的答案）
# 新概念：dataclass、对象状态、封装与业务异常
# 交付物：results/49/inventory_after.json 与独立的验收记录
# 数据：data/f49_inventory.json
#
# 真实任务
#     工厂维修仓库需要领用、归还配件。错误库存会让维修人员白跑一趟。
#     将每种配件建模为 InventoryItem；任何操作都不能使库存变成负数。
#
# 新概念小例子（与本题业务无关）
#     @dataclass 可以为 class Point: x: int; y: int 自动生成构造方法和 repr。
#     对象的方法可以使用 self.x 读取该对象的数据。类型注解本身不会拦截错误输入。
#
# 题目要求
#     1. InventoryItem 包含 sku、name、stock、unit_price_cents 四个字段。
#        stock 与单价必须是非负整数，sku/name 是去掉首尾空白后非空的字符串。
#        bool 虽然是 int 的子类，本题不把 True/False 当作数量或价格。
#     2. 构造时检查字段；withdraw(quantity) 领用、restock(quantity) 归还。
#        quantity 必须是正整数；库存不足抛 ValueError，失败不能改变库存。
#     3. value_cents 属性返回当前库存总价值，价格计算全程使用分的整数。
#     4. 读取配件表，检查 sku 唯一；先领用 MOTOR-01 一件，再归还 FUSE-03 五件。
#        导出当前库存，字段与输入一致；禁止覆盖 data 中原始数据。
#
# 验收案例（至少写成 5 个独立断言）
#     A. 操作后 MOTOR-01 的 stock=1、value_cents=125000；FUSE-03 的 stock=5。
#     B. 从 BELT-02 领用 9 件应失败，stock 仍为 8。
#     C. 归还 0、领用 -1、用 True 作为库存都应失败。
#     D. 初始库存总价值为 286000 分，操作后为 164000 分。
#     E. 重复 sku 或空名称应拒绝；不要悄悄覆盖字典中的原记录。
#
# 提示阶梯
#     提示 1：先完成一个对象的规则，再读取 JSON。
#     提示 2：可在 __post_init__ 检查字段，在 @property 下定义只读计算值。
#     提示 3：修改前先完成全部验证，避免发生一半成功的操作。
# 扩展：增加移库操作，要求两边库存同时成功；先描述如何避免只减不加。
# 提交：本文件、导出的 JSON、验收记录，并解释“类型注解”和“运行时验证”的区别。

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
OUTPUT = BASE / "results" / "49"

from dataclasses import dataclass


@dataclass
class InventoryItem:
    sku: str
    name: str
    stock: int
    unit_price_cents: int

    def __post_init__(self):
        # TODO：规范化字符串并验证初始状态。
        raise NotImplementedError("完成构造验证")

    def withdraw(self, quantity: int) -> None:
        # TODO：验证后再扣减。
        raise NotImplementedError("完成领用")

    def restock(self, quantity: int) -> None:
        raise NotImplementedError("完成归还")

    @property
    def value_cents(self) -> int:
        raise NotImplementedError("完成库存估值")


def load_inventory(path: Path) -> dict[str, InventoryItem]:
    raise NotImplementedError("载入并拒绝重复 SKU")


def main():
    # 完成函数和验收后，再将本行替换成实际的调用流程；原始模板不会读写数据或联网。
    print("第 49 题待完成：维修仓库：让对象守住库存规则。请先读注释，再补全 TODO。")


if __name__ == "__main__":
    main()
