# 第 60 题｜毕业项目：可以重跑、检查、交接的数据采集产品
# 前置题：32, 48, 51, 54, 57, 58, 59（本题不读取之前题目的答案）
# 新概念：端到端工程、幂等写入、事务、CLI、测试与成果说明
# 交付物：results/60/project/ 完整项目、SQLite 数据库、报告、测试与 README
# 数据：data/f60_readings.json, data/f60_conflicting_readings.json
#
# 真实任务
#     交付一个小型“设备数据日报工具”：获取数据→验证→保存→汇总→发布本地成果。
#     先用随附 JSON 完成可重复验收，再选择合法开放网站/API或模拟网页作为采集扩展。
#     能解释数据从哪里来、失败后会怎样、第二次运行是否正确，比用了多少高级语法更重要。
#
# 新概念小例子
#     幂等：相同数据多次处理，不会生成越来越多的重复业务记录。
#     事务：一组数据库修改全成功或全失败；但数据库事务不会自动涵盖普通文件写入。
#
# 必做功能
#     1. CLI 接收 --input、--db、--report-dir；默认样本可来自 DATA，不写死个人绝对路径。
#        输入必须为记录列表，reading_id/device_id 为非空字符串，timestamp 为合法 ISO 时间，
#        power_w 为有限非负数值，拒绝 bool 和字符串。输入目录只读，结果放 results/60。
#     2. 无效行写 rejected.jsonl，含行序号（JSON 数组第 1 项为第 1 行）、原记录、原因。
#        正常行继续处理；摘要中记录 raw/valid/rejected/duplicates_in_input/inserted/existing。
#     3. SQLite readings 表以 reading_id 为主键。相同 id、相同内容为重复；
#        相同 id、不同内容是数据冲突，退出 1，并回滚本次入库，不能无声覆盖。
#        包括同一输入内部冲突、以及与已有库记录冲突。冲突前不要发布新的正式报告。
#     4. 保存后按整个当前数据库生成 JSON 和 CSV 摘要，按 device_id 排序，
#        包括每设备 reading_count、mean_power_w、max_power_w；无时间积分假设，不报告电量。
#     5. 成功发布报告尽量用 51 题的临时文件替换方式；说明数据库成功但报告写失败如何恢复。
#        重跑能补出报告；日志记录开始/结束、计数与错误，不把异常吞掉。
#     6. 提供 --help；成功全有效退出 0，成功但有坏记录退出 2，运行/冲突错误退出 1。
#     7. 函数职责清晰、配置和逻辑分开；至少 10 个有意义的自动测试，所有测试离线可运行。
#        README 包含启动命令、字段/单位、数据来源、失败处理、重跑规则、测试命令与已知限制。
#
# 固定验收（每组测试使用独立临时数据库）
#     A. 空库首次处理样本：raw=8、valid=6、rejected=2、duplicates_in_input=1、inserted=5、
#        existing=0；库中 5 条。valid 包含那条合法重复项，existing 按输入内去重后的记录计数。
#     B. 再次处理：raw/valid/rejected/duplicates_in_input 同上，inserted=0、existing=5；
#        库仍 5 条。两次设备汇总相同，rejected 报告替换而不是无限追加。
#     C. A 设备 count=3、mean=123.3333333 W、max=150 W；B 为 2、85 W、90 W。
#        rejected 为第 6、7 项，原因分别对应负功率、非数值功率。
#     D. 单独处理冲突样本：检测 r100 内容冲突、退出 1、库新增 0 条。
#     E. [] 成功输出空汇总；坏 JSON 退出 1 且不修改已有库；报告目录写入失败给明确错误。
#     F. 从另外一个工作目录启动仍成功；输入样本保持逐字节不变。
#
# 专业方向任选 1 项扩展（先完成必做，不必一次做完）
#     爬虫方向：新增 HTTP 数据源，分页、超时、限速、重试、抓取许可检查、解析测试和断点恢复，
#       保留本地 fixture 以便离线测试；不绕过登录/验证码/付费墙，不采集无授权私人信息。
#     数据方向：接入更长的合成时间序列，完成电量统计、异常检验和图表；如做 NILM，
#       另立有标签数据与训练/测试计划，明确阈值法不等于已训练分解模型。
#     工具方向：提供 58 题形式的只读本地查询接口；CLI 与服务复用同一业务模块。
#
# 分步提交建议
#     第一次：数据合同、目录结构与校验函数；第二次：存储及幂等测试；
#     第三次：CLI 与报告；第四次：可复现演示、全部测试和一次主动失败恢复记录。
# 提示：不要把所有功能堆进一个 main；先锁定固定样本验收，再换真实来源。
# 最终提交：完整项目 + README + 一次正常/重跑/失败的记录 + 你做出的三个工程取舍。

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
OUTPUT = BASE / "results" / "60"

def acquire(source: Path) -> list[dict]:
    raise NotImplementedError("读取来源并检查外层结构")


def validate_records(raw_records):
    raise NotImplementedError("返回有效记录与逐项错误")


def store_records(database: Path, records):
    raise NotImplementedError("事务、重复检测与冲突检测")


def build_report(database: Path) -> dict:
    raise NotImplementedError("按当前完整数据库汇总")


def run_pipeline(source: Path, database: Path, report_dir: Path) -> int:
    raise NotImplementedError("连接各阶段，规范退出码和失败恢复")


def main():
    # 完成函数和验收后，再将本行替换成实际的调用流程；原始模板不会读写数据或联网。
    print("第 60 题待完成：毕业项目：可以重跑、检查、交接的数据采集产品。请先读注释，再补全 TODO。")


if __name__ == "__main__":
    main()
