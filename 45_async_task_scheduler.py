# 第 45 题｜异步不是多开线程：管理一批等待任务
#
# 【场景】
# 你想理解异步采集的核心：当一个任务在等响应时，让其他任务先继续，同时限制在途数量。
#
# 【开始条件】
# 完成第 44 题；本题只用标准库 asyncio，模拟网络等待，不需安装 aiohttp 或访问外网。
#
# 【先认识一个概念】
# await asyncio.sleep(0.1) 把等待时间交给事件循环；在 async 函数中调用 time.sleep 会阻塞整个事件循环。
#
# 【题目要求】
# 1. 使用下方已给出的 simulated_fetch 作为测试环境；你实现 run_jobs，用 Semaphore 把并发控制在 2。
# 2. 把每个任务转换为结构化成功/失败记录，C 的模拟失败不能导致 A/B/D 结果丢失；结果保持输入顺序。
# 3. 增加 per_job_timeout 参数，等待许可的时间与真正执行请求的时间需说明；本题要求取得许可之后才开始该任务超时计时。
# 4. 输出 results/45/async_results.json，记录峰值活跃数；取消的任务必须释放信号量且不能残留未回收任务。
#
# 【验收：完成后亲自验证】
# 1. timeout=0.5：4 条记录，A/B/D 成功，C 是 simulated_error，峰值<=2。
# 2. timeout=0.08：A 超时，B/D 成功，C 仍为模拟异常；整个批次可完成。
# 3. 空任务列表返回 []；并发=1 时也可完成；超时或失败后后续任务仍能取得许可。
#
# 【卡住时看提示】
# - 将错误捕获放在每个任务内部；async with semaphore 会帮助管理释放。
# - 可用 asyncio.wait_for 或 asyncio.timeout；顶层 main 完成后用 asyncio.run 进入事件循环。
#
# 【提交给老师】
# 异步结果和并发记录；用自己的话说明 await 与线程池的区别。
# 把你修改后的本题 .py、关键输出和困惑发来；先自己实现，不必一次写得完美。
#
# 【使用说明】
# 本文件未填写时只显示待完成提示，不联网、不写文件、不要求安装第三方库。
# 完成 TODO 后在 main 中接上流程。输出只写 RESULT；需要时自行创建目录。
# 素材：data/f45_async_jobs.json

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
RESULT = BASE / "results" / "45"


import asyncio


async def simulated_fetch(job):
    # 已提供的“假网络”，不是本题答案；保留它便于重现测试。
    await asyncio.sleep(job["delay"])
    if job["fail"]:
        raise ValueError("simulated_error")
    return {"id": job["id"], "message": "模拟数据已返回"}


async def run_jobs(jobs, concurrency=2, per_job_timeout=0.5):
    # TODO：你的任务是调度、隔离错误、超时与结果整理。
    return None


def main():
    # TODO：完成各函数，再替换下面提示，组织本题的实际流程。
    print("第 45 题待完成：异步不是多开线程：管理一批等待任务。先阅读文件顶部注释。")


if __name__ == "__main__":
    main()
