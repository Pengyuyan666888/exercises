# 第 53 题｜可替换的数据客户端：业务不绑死在网络库上
# 前置题：41, 49（本题不读取之前题目的答案）
# 新概念：typing.Protocol、依赖注入、配置验证与清晰错误
# 交付物：results/53/status_report.json 与离线假客户端验证
# 数据：data/f53_client_config.json, data/f53_status_response.json
#
# 学习顺序说明
#     本题可先使用 assert 验收；第 54 题会更系统地学习测试，不是本题的前置条件。
#
# 真实任务
#     同事想把设备状态来源从网页接口换成本地文件。你要让业务规则与传输细节分开。
#     本题全程离线，使用假客户端来模拟成功、超时和错误数据。
#
# 新概念小例子
#     class Clock(Protocol):
#         def now(self) -> float: ...
#     只要对象提供相同接口，就可作为 Clock 使用；Protocol 通常主要服务静态检查，
#     不会自动验证 JSON，更不意味着必须继承某个基类。
#
# 题目要求
#     1. 定义 Transport Protocol，约定 fetch(path: str, timeout: float) -> dict。
#        实现 FakeTransport，能返回给定响应、记录收到的参数、按配置抛 TimeoutError。
#     2. Config 用 dataclass 存 timeout_seconds、max_retries、source_label。
#        超时是有限正数（拒绝 bool）；重试次数是 0~3 的整数（拒绝 bool）；
#        标签必须是字符串，去除首尾空白后非空，配置中保存规范化后的标签。
#     3. build_status_report(transport, config) 调 fetch('/devices/status', timeout=...)。
#        只在 TimeoutError 后重试，max_retries=2 表示最多共调用 3 次。
#        响应必须是字典，request_id 必须为去除首尾空白后非空的字符串，报告保存规范化值。
#        验证 items 为列表，每项有唯一非空字符串 id，status 只能是 ready/maintenance/offline。
#     4. 报告包含 source、request_id、total 和三类状态计数；业务函数不直接读文件或发 HTTP。
#        有效但为空的 items 允许；结构不符合约定抛 ValueError，不自动重试。
#     5. 配置读取、响应验证、报告计算分开；新增真实网络传输作为可选扩展。
#
# 验收案例
#     A. 样本 total=2，ready=1、maintenance=1、offline=0；假客户端记录超时参数 3.0。
#     B. 连续两次超时后成功，在 max_retries=2 时调用 3 次并生成报告。
#     C. 总是超时最终抛 TimeoutError，调用 3 次；未知状态立即 ValueError，只调用 1 次。
#     D. items=[] 输出三个 0；timeout=NaN、max_retries=True、重复设备 id 都拒绝。
#
# 提示：静态类型检查是加分项，输入验证是必做项；本题无须引入大型框架。
# 扩展：可选使用 mypy 检查传输接口；把可重试错误与格式错误定义成更明确的异常类型。
# 提交：本文件、报告、假客户端验收记录，说明为什么假对象能让测试不依赖外网。

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
OUTPUT = BASE / "results" / "53"

from dataclasses import dataclass
from typing import Protocol


class Transport(Protocol):
    def fetch(self, path: str, timeout: float) -> dict:
        ...


@dataclass(frozen=True)
class Config:
    timeout_seconds: float
    max_retries: int
    source_label: str

    def __post_init__(self):
        raise NotImplementedError("验证配置")


class FakeTransport:
    def fetch(self, path: str, timeout: float) -> dict:
        raise NotImplementedError("实现可控制结果的假传输")


def build_status_report(transport: Transport, config: Config) -> dict:
    raise NotImplementedError("重试、校验并计算状态报告")


def main():
    # 完成函数和验收后，再将本行替换成实际的调用流程；原始模板不会读写数据或联网。
    print("第 53 题待完成：可替换的数据客户端：业务不绑死在网络库上。请先读注释，再补全 TODO。")


if __name__ == "__main__":
    main()
