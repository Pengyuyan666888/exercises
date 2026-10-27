# 第 44 题｜有限并发采集详情页
#
# 【场景】
# 目录里每件商品还有详情页。串行等待耗时，你要在不会失控的前提下并发获取详情。
#
# 【开始条件】
# 完成第 43 题；本题是在你自己的 localhost 上做受控并发实验，单站速率与并发数是不同限制。
#
# 【先认识一个概念】
# concurrent.futures.as_completed 以完成先后给出任务；这个顺序通常不等于输入顺序。最大线程数应显式设置。
#
# 【题目要求】
# 1. 读取 f44_detail_jobs.json，先串行采集一次，再用 ThreadPoolExecutor(max_workers=2) 采集。
# 2. 每个任务独立返回成功或失败记录；每次请求设 timeout；未知商品 404 不影响其余任务。
# 3. 不要跨线程共享可变 Session 或 SQLite 连接；工作线程只取数/解析，主线程统一写 results/44/details.json 和 benchmark.json。
# 4. 输出按原输入顺序排列；记录耗时与峰值在途任务数，峰值不能超过 2。不要把更快作为每次运行必须成立的断言。
#
# 【验收：完成后亲自验证】
# 1. 4 个任务都对应一条结果，3 个成功、UNKNOWN 为 404 失败；无整批崩溃。
# 2. 调整 delay 让完成顺序改变后，输出仍保持 P001、P002、P003、UNKNOWN 顺序。
# 3. 测得峰值在途任务数 <=2；max_workers=1 时仍正确；所有输出由一个线程写入。
#
# 【卡住时看提示】
# - 可让 future 映射回输入索引；不要使用多个线程同时 append 同一个 JSON 文件。
# - 扩展：增加一个全局速率限制器后观察，更多线程并不一定提高单站吞吐。
#
# 【提交给老师】
# 详情清单、对比报告；解释并发上限与“每秒请求次数”为什么不是一回事。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 需要联网版时：在课程根目录另开终端运行 python tools/practice_server.py；完成后 Ctrl+C 停止。
# 素材：data/f44_detail_jobs.json、data/f33_site_contract.md

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "44"


ORIGIN = "http://127.0.0.1:8765"


def fetch_detail(job):
    # TODO：在函数内部使用 requests，返回独立结果。
    return None


def collect_details(jobs, max_workers=2):
    # TODO：收集所有任务并恢复输入顺序；主线程集中落盘。
    return None


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 44 题待完成：有限并发采集详情页。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
