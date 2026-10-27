# 第 42 题｜采到一半断了：从检查点继续
#
# 【场景】
# 采集器处理第一页后被关掉。下次运行应继续第二页，并确保没有跳过尚未保存的数据。
#
# 【开始条件】
# 完成第 40、41 题。使用同一个 version=1 的接口；不在恢复过程中偷偷切换来源版本。
#
# 【先认识一个概念】
# 先写同一目录的临时文件，再用 Path.replace 替换检查点，可减少只写了一半 JSON 的风险。文件检查点与数据库不是同一个事务。
#
# 【题目要求】
# 1. 数据写 results/42/catalog.sqlite；检查点写 checkpoint.json，字段参考样本，不直接把样本当成本轮真实进度。
# 2. 每页顺序必须是：取到并验证页面 → 数据库提交 → 原子更新检查点；next_page=null 时 complete=true。
# 3. 加入可控的“完成第 1 页后中断”测试开关。恢复时读取检查点，只继续未完成页。
# 4. 检查点损坏/版本不匹配时明确报告并停止，不能静默认为已经全部成功；数据库先提交但检查点未更新时允许重跑该页并通过 UPSERT 去重。
#
# 【验收：完成后亲自验证】
# 1. 第一次在第 1 页之后中断：数据库 2 条，next_page=2，complete=false。
# 2. 恢复后共 3 条，complete=true；再次运行已完成任务不重复请求。
# 3. 模拟数据库提交后、检查点更新前中断；恢复重跑该页后仍无重复、无丢失。损坏 JSON 不应继续盲目采集。
#
# 【卡住时看提示】
# - 把故障注入点做成参数，不用真的强制关闭电脑；阶段记录能解释发生了什么。
# - 本题练习至少一次处理 + 幂等写入；不要把两个存储介质误认为自动拥有跨文件事务。
#
# 【提交给老师】
# 数据库、检查点与两次运行日志；说明为什么不能先保存下一页页码再提交商品。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 需要联网版时：在课程根目录另开终端运行 python tools/practice_server.py；完成后 Ctrl+C 停止。
# 素材：data/f42_checkpoint_example.json、data/f40_api_page1.json、data/f40_api_page2.json

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "42"


def load_checkpoint(path, source_version):
    # TODO：校验结构与来源版本。
    return None


def save_checkpoint_atomically(path, checkpoint):
    # TODO：临时文件与目标文件放在同一目录。
    pass


def resume_crawl(fetch_page, connection, checkpoint_path, fail_after_page=None):
    # TODO：实现可恢复流程；注入失败以验收持久化顺序。
    return None


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 42 题待完成：采到一半断了：从检查点继续。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
