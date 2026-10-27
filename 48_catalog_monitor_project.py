# 第 48 题｜综合项目：商品目录更新与变更报告
#
# 【场景】
# 你给小店做一个目录监测工具：自动发现新品、下架和降价，并且任何一次采集不完整都不能误报“商品下架”。
#
# 【开始条件】
# 完成第 33–47 题。先做两份离线快照比较，再接入本地 API；无需申请任何账号。
#
# 【先认识一个概念】
# “新快照里没有这个 ID”只有在新快照完整时才能推断为目录移除；请求失败与商品不存在是不同事实。
#
# 【题目要求】
# 1. 建立 results/48/project，拆出 fetcher、parser/validator、storage、reporter 和 CLI 入口；允许复用你已完成的代码。
# 2. 支持 --mode offline|local、--version 1|2、--output，默认输出只在 results/48 下；不得写回 data。offline 模式读取两份 f48 快照。
# 3. local 模式采集 /api/products 全部分页，使用超时、有限重试、1 秒最低请求间隔、日志、SQLite 幂等保存与检查点恢复。
# 4. 以 id 比较快照：added、removed、price_changed、stock_changed；同一 ID 可同时发生价格和库存变化。
# 5. 仅在本轮完整且校验通过时发布快照并替换上一次成功快照；失败本轮保留诊断文件，上次成功快照不变，不生成 removed 结论。
# 6. 生成 changes.md、changes.json、run_summary.json 和 README.md（安装、运行、输出说明）；只做本地报告，不自动发邮件或消息。
#
# 【验收：完成后亲自验证】
# 1. 完整 v1→v2：新增 P004、移除 P003、P001 7900→6900 分且 stock 12→10，P002 不变。
# 2. 连续两次完整运行 v2，第二次所有变更集合都为空；数据库无重复商品。
# 3. 模拟第 2 页失败：本轮 complete=false，不发布完整快照、不替换基线、不把未采到商品写成 removed。
# 4. 中断恢复后得到与不中断相同的最终商品集合；offline 模式在没有服务器时也能生成预期变更报告。
#
# 【卡住时看提示】
# - 先把“抓取成功”和“数据完整”明确为两个状态；仅凭 HTTP 200 不够判定完整。
# - 项目里至少保留 5 个有意义测试：正常差异、无差异、不完整页、重复导入、恢复执行。
# - 可选真实应用：由你选择并核实许可的公开目录/API，记录来源、日期、字段需求、频率和数据保留范围；不访问登录或受限内容。
#
# 【提交给老师】
# 整个 results/48/project 目录、报告和测试记录；提交你能一条命令复现的运行方式。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 需要联网版时：在课程根目录另开终端运行 python tools/practice_server.py；完成后 Ctrl+C 停止。
# 素材：data/f48_snapshot_before.json、data/f48_snapshot_after.json、data/f33_site_contract.md

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "48"


def compare_snapshots(before, after):
    # TODO：只处理已验证完整的快照，返回四类变更。
    return None


def publish_if_complete(run_result, previous_snapshot_path):
    # TODO：不完整运行不能替换成功基线；设计原子发布方式。
    return None


def build_project():
    # TODO：逐步把各职责拆入 results/48/project；本文件可作为项目计划和入口草稿。
    pass


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 48 题待完成：综合项目：商品目录更新与变更报告。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
