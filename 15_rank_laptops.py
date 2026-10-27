# -*- coding: utf-8 -*-
# 第15题｜选购电脑：筛选后排序

# 先修：14

# 本题练习：sorted；排序key函数；tuple；切片；列表推导式选做

# 场景
# 需要在预算内选一台能满足学习需求的电脑，把商品列表变成可比较的候选清单。

# 题目要求
# 完成 recommend(products, budget_yuan, minimum_ram)，返回新列表。
# 1. 只保留price_yuan <= budget_yuan 且ram_gb >= minimum_ram的商品。
# 2. 候选按价格从低到高；同价时内存从大到小；再同价同内存保持原顺序。
# 3. 最多返回3款；不能改动原products列表的顺序。
# 4. 外部输出型号、价格、内存；无符合商品时有明确提示。

# 验收：下面是完成后的表现，不是现成代码
# A. 预算5000、最低16GB：顺序为轻本C、轻本B、轻本A。
# B. 预算4000、最低16GB：只剩轻本C。
# C. 预算3000或products=[]：返回[]。
# D. 在同价同内存情况下顺序稳定；原列表运行前后完全相同。

# 需要时再看提示
# 语法小抄：sorted(records, key=score_key) 按score_key(每条记录)返回值排序。
# def score_key(item): return item["score"] 是另一场景的取排序值函数。
# 元组(a,b)可同时指定两个比较项；result[:3]取前三项。
# 列表推导式语法：[表达式 for 项目 in 列表 if 条件]，本题先用普通for也完全可以。

# 选做挑战（本题通过后再做）
# 让用户可以切换“价格优先”与“内存优先”，保持原数据不变。

# 提交给我：本题.py文件 + 你实际测试的输入/输出 + 最不确定的一处。
# 不要求第一次写对。不要把期望结果硬编码为答案；请实现规则。

# ==================== 在下面动手 ====================

def recommend(products, budget_yuan, minimum_ram):
    # TODO：筛选，定义排序规则，再截取候选。
    return None


products = [
    {"model": "轻本A", "price_yuan": 4999, "ram_gb": 16},
    {"model": "轻本B", "price_yuan": 4999, "ram_gb": 32},
    {"model": "轻本C", "price_yuan": 3999, "ram_gb": 16},
    {"model": "轻本D", "price_yuan": 2999, "ram_gb": 8},
]
# TODO：调用recommend，展示有名称的推荐清单。
print("本题待完成：商品与价格均为虚构数据。")
