# 第 58 题｜让程序提供服务：建立本地设备查询 API
# 前置题：40, 53, 54, 57（本题不读取之前题目的答案）
# 新概念：HTTP API、路由、状态码、JSON 合同与服务测试
# 交付物：results/58/ 中服务代码、接口说明与测试记录
# 数据：data/f58_assets.json
#
# 真实任务
#     前面的程序主要向别人取数据，这次给仪表盘提供一个自己的设备查询接口。
#     只监听 127.0.0.1，本地练习，无需公网部署、账号系统或真实生产设备。
#
# 新概念小例子
#     GET 是获取资源的常见 HTTP 方法，状态码和 JSON 内容一起构成接口合同。
#     200 表示正常响应，404 表示资源不存在，400 表示请求参数有误。
#     路径 /assets/M01 与查询参数 ?status=ready 是不同层次，不要直接把整个 URL 当路径比较。
#
# 题目要求
#     可用标准库 http.server + urllib.parse 完成，或选择 FastAPI 并记录依赖。
#     数据启动时从 f58_assets.json 加载；服务期间只读，所有响应使用 UTF-8 JSON。
#     GET /health → 200，{"status":"ok"}。
#     GET /assets → 200，{"items":[...],"total":3}，items 按 id 升序。
#     GET /assets?status=ready → 200，只有两个 ready 设备；合法状态还包括 maintenance/offline。
#     GET /assets/M01 → 200，直接返回该设备字典。
#     GET /assets/UNKNOWN → 404，{"error":{"code":"not_found","message":"..."}}。
#     非法 status、重复 status 或未知查询参数 → 400，code="bad_request"。
#     未知路径 → 404；POST/PUT/DELETE 等未提供的方法 → 405，code="method_not_allowed"，
#        添加 Allow: GET；本题不实现 HEAD，也可统一返回 405。
#     每份响应设置 Content-Type: application/json; charset=utf-8，并给正确的字节 Content-Length。
#     监听端口由启动参数给出，默认 8766；不要导入模块就启动服务；支持 Ctrl+C 清理退出。
#
# 验收案例
#     A. /assets?status=ready 的 total=2，id 顺序 M01、P01；中文名称能正确解码。
#     B. /assets?status=offline 是合法空结果，200/total=0。
#     C. /assets?status=unknown 与 ?status=ready&status=offline 都为 400。
#     D. 不存在的 id 为 404，POST /assets 为 405；error 始终同一结构。
#     E. 写客户端测试一次性验证上述响应，并确保关闭测试服务，不遗留后台进程。
#
# 提示：先写不依赖网络的 route(method,path,query) 纯函数，再将结果转成 HTTP 响应。
#       若用标准库，关闭服务的 shutdown 不要在 serve_forever 所在的同一线程阻塞调用。
# 扩展：添加分页与 OpenAPI 文档；新增写接口前先设计验证、并发和持久化规则。
# 提交：本文件或项目目录、接口说明、测试记录，解释服务端和爬虫客户端的关系。

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
OUTPUT = BASE / "results" / "58"

def route(method: str, path: str, query: dict, assets: list[dict]):
    # TODO：建议返回 (status_code, payload, extra_headers)。
    raise NotImplementedError("实现可独立测试的路由规则")


def create_server(host="127.0.0.1", port=8766):
    # TODO：创建而不自动运行；http.server 导入和 Handler 可以在实现时加入。
    raise NotImplementedError("连接 HTTP 与业务规则")


def main():
    # 完成函数和验收后，再将本行替换成实际的调用流程；原始模板不会读写数据或联网。
    print("第 58 题待完成：让程序提供服务：建立本地设备查询 API。请先读注释，再补全 TODO。")


if __name__ == "__main__":
    main()
