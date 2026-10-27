# 第 57 题｜交给同事使用：把脚本整理成可安装工具
# 前置题：24, 25, 54（本题不读取之前题目的答案）
# 新概念：项目结构、pyproject.toml、虚拟环境、CLI 与文档
# 交付物：results/57/sensor-audit/ 下完整项目、README 与安装验收记录
# 数据：按下面给定的样例自行构造，不依赖外部网站
#
# 真实任务
#     同事只想在自己的电脑上运行一条命令检查传感器 CSV，不想修改你的绝对路径。
#     创建名为 sensor-audit 的本地项目，不发布到任何软件仓库。
#
# 新概念小例子
#     src/ 布局让源代码与运行目录分开；pyproject.toml 描述构建方式、项目元数据和入口。
#     包安装名可以用 sensor-audit，可导入的模块名写 sensor_audit。
#     虚拟环境隔离项目依赖；不要把 .venv 整个打包发给同事。
#
# 目录任务
#     results/57/sensor-audit/
#       pyproject.toml
#       README.md
#       .gitignore
#       src/sensor_audit/__init__.py
#       src/sensor_audit/__main__.py
#       src/sensor_audit/cli.py
#       src/sensor_audit/core.py
#       tests/test_core.py
#       examples/readings.csv
#
# 功能合同
#     1. 输入 CSV 有 device_id,power_w。有效行要求 id 去空白后非空，power 为有限非负数。
#        返回总行数、有效数、无效数，不需要计算电量；无效记录不能被当成零功率。
#     2. python -m sensor_audit --input PATH --output PATH 输出 UTF-8 JSON 报告。
#        有记录错误仍生成报告并退出 2；全有效退出 0；打不开输入/缺表头等运行错误退出 1。
#        --help 退出 0，解释参数；不依赖当前目录，路径由参数传入。
#     3. 提供 sensor-audit 命令入口；core 不依赖 argparse，cli 负责参数和退出码。
#     4. pyproject 写明 Python 版本、构建后端、包发现和命令入口。
#        建议业务仅用标准库；任何第三方运行依赖都显式列出，不写开发者电脑绝对路径。
#     5. README 说明建环境、安装、样例命令、退出码、输入字段、常见错误与测试命令。
#        配置若包含环境变量，只给无敏感信息的示例，不提交令牌或个人路径。
#
# 验收案例
#     A. 样例 3 行：A,100 / B,bad / C,0 → total=3、valid=2、invalid=1，退出 2。
#     B. 只有表头 → 三个 0、退出 0；缺 power_w 表头 → 退出 1 且给清晰错误。
#     C. 在新的本地虚拟环境安装项目，从项目外的目录运行两个入口，都能处理同一绝对输入路径。
#     D. --help 可运行；至少 5 个 core 测试通过；README 中的命令你亲自执行过。
#
# 提示：先做 core→测试→CLI→包装安装；每一步能单独验证，别一上来堆配置。
# 扩展：构建 wheel，在第二个环境安装该 wheel；记录可复现依赖，不把“当前电脑能跑”当交付完成。
# 提交：项目目录与安装验收记录。本题 .py 可以作为你的项目生成器或实现备忘，不必装进包里。

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
OUTPUT = BASE / "results" / "57"

def validate_csv(path: Path) -> dict:
    # TODO：先在这里草拟纯处理逻辑，再移动到项目 src/sensor_audit/core.py。
    raise NotImplementedError("实现 CSV 检查核心")


def prepare_project_files():
    # TODO：可手动创建题目目录，也可用本函数生成；不要操作全局 Python 环境。
    raise NotImplementedError("整理可安装项目")


def main():
    # 完成函数和验收后，再将本行替换成实际的调用流程；原始模板不会读写数据或联网。
    print("第 57 题待完成：交给同事使用：把脚本整理成可安装工具。请先读注释，再补全 TODO。")


if __name__ == "__main__":
    main()
