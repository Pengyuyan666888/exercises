# -*- coding: utf-8 -*-
# 第 19 题｜让小工具记住你的偏好设置
# 建议先完成：17–18。本题可独立使用，不需要上一题的答案文件。
# 练习知识：json.load/dump、默认值、字典复制、持久化
# 依赖：仅 Python 标准库
#
# 【你正在解决的实际问题】
# 你做的记账工具每次启动都忘记主题、每日预算和提醒开关。现在让它把设置保存在 JSON 文件里。
#
# 【先看两个小例子；它们不是本题的答案】
# 字典例子：settings.get("language", "中文") 在缺少字段时提供默认值。
# JSON 例子：Python 的 True 在 JSON 中写作 true；保存中文可以用 ensure_ascii=False。
#
# 【输入素材】
# - data/f19_preferences.json
# - 数据均为人工编写的练习数据，不是真实个人或企业记录。
# - data/ 是原始素材。请保持原样；想加测试样例时放到本题 results 子目录。
#
# 【题目要求】
# 1. 默认设置为 theme="light"、daily_budget=100、notify=True。
# 2. 文件存在时读取 JSON，并用已有的已知键覆盖默认值；缺失的键继续用默认值。
# 3. 文件不存在时返回默认设置；返回独立字典，不要让后续修改改变默认模板。
# 4. 更新函数只接受三个已知键；忽略未知键。本题假设已知键的值类型正确。
# 5. 将主题改为 light、预算改为 120，提醒保持原值，保存到 results/19/preferences.json。
# 6. 再次读回生成文件，确认更新真的持久化。损坏 JSON 的处理留给选做。
#
# 【完成后的作品】
# results/19/preferences.json：下一次运行仍能读取的设置文件。
#
# 【自己验收：至少检查以下情况】
# - 使用素材后更新：theme 为 light，daily_budget 为 120，notify 仍为 False。
# - 读取一个不存在的路径：得到三个默认值，且不自动创建文件。
# - 输入只含 theme="dark"：其余字段用默认值；未知字段不进入结果。
# - 连续两次获取默认设置，修改第一份不应影响第二份。
#
# 【卡住时再看提示】
# - 可用 default_settings.copy() 创建独立字典。
# - “读取配置”和“保存配置”是两个动作，不要让读取动作顺手写文件。
#
# 【选做挑战】
# - 捕获 JSONDecodeError：报告配置损坏并回到默认设置，保留原文件供排查。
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
RESULT = BASE / "results" / "19"


DEFAULT_SETTINGS = {"theme": "light", "daily_budget": 100, "notify": True}


def load_preferences(path):
    # TODO: 处理文件不存在、字段缺失及未知字段。
    return None


def update_preferences(settings, changes):
    # TODO: 返回更新后的新字典。
    return None


def save_preferences(settings, path):
    # TODO: 保存为可读的 UTF-8 JSON。
    pass


def main():
    # TODO: 完成上面的函数后，在这里连接完整流程。
    print("第 19 题待完成：让小工具记住你的偏好设置。请先阅读文件顶部的注释。")


if __name__ == "__main__":
    main()
