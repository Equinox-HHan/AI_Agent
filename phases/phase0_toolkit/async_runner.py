"""基于 Python 3.11+ asyncio.TaskGroup 的异步并发任务调度器。"""

import asyncio
import time
from dataclasses import dataclass


@dataclass
class ServiceTaskResult:
    """单个异步服务调用的返回结果与耗时统计。"""

    service_name: str
    service_code: int
    elapsed_ms: float
    data: str


async def mock_remote_fetch(
    service_name: str,
    delay_time: float,
    fail: bool = False,
) -> ServiceTaskResult:
    """模拟异步远程服务或大模型推理请求。"""
    start_time = time.perf_counter()
    await asyncio.sleep(delay_time)

    if fail:
        raise ConnectionError(f"无法连接到服务器: {service_name}")

    elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    return ServiceTaskResult(
        service_name=service_name,
        service_code=200,
        elapsed_ms=elapsed_ms,
        data=f"来自 {service_name} 的推理结果",
    )


async def run_concurrent_services(
    service_configs: list[tuple[str, float]],
) -> list[ServiceTaskResult]:
    """使用 TaskGroup 结构化并发批量调度多个服务。"""
    tasks: list[asyncio.Task[ServiceTaskResult]] = []

    async with asyncio.TaskGroup() as tg:
        for name, delay in service_configs:
            task = tg.create_task(mock_remote_fetch(name, delay))
            tasks.append(task)

    return [t.result() for t in tasks]
