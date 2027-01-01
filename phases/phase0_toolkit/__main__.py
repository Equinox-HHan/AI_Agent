"""Phase 0 现代 Python 工具箱演示入口。

运行方式:
    uv run python -m phases.phase0_toolkit
"""

import asyncio

from rich.console import Console
from rich.table import Table

from phases.phase0_toolkit.async_runner import run_concurrent_services
from phases.phase0_toolkit.data_batch import DataBatch, Sample
from phases.phase0_toolkit.decorators import retry, timer

console = Console()


@timer(unit="ms", verbose=True)
def heavy_computation(n: int) -> float:
    """模拟计算任务以验证计时装饰器。"""
    return sum(i * 0.001 for i in range(n))


def demo_data_batch() -> None:
    console.rule("[bold cyan]1. 容器协议与泛型数据批 (DataBatch)[/bold cyan]")
    samples = [
        Sample(sample_id=101, label=1, payload=[0.1, 0.4, 0.9]),
        Sample(sample_id=102, label=0, payload=[0.3, 0.2, 0.5]),
        Sample(sample_id=103, label=1, payload=[0.8, 0.9, 0.1]),
    ]
    batch = DataBatch(samples)
    console.print(f"• 批次预览: [green]{batch}[/green]")
    console.print(f"• 样本数量: [yellow]{len(batch)}[/yellow]")
    console.print(f"• 索引访问 batch[1]: {batch[1]}")
    console.print(f"• 标签列表: [magenta]{batch.labels}[/magenta]")


def demo_decorators() -> None:
    console.rule("[bold cyan]2. 类型化装饰器 (@timer / @retry)[/bold cyan]")
    heavy_computation(200_000)

    attempts = 0

    @retry(max_attempts=3, initial_delay=0.05, backoff_factor=2.0)
    def unstable_call() -> str:
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise TimeoutError("模拟远端超时")
        return "握手成功"

    result = unstable_call()
    console.print(f"• 重试结果: [bold green]{result}[/bold green]")


async def demo_async_runner() -> None:
    console.rule("[bold cyan]3. 异步并发调度 (asyncio.TaskGroup)[/bold cyan]")
    configs = [
        ("LLM-Reasoning-Core", 0.15),
        ("Vector-Retriever", 0.10),
        ("Tool-Executor", 0.12),
    ]
    results = await run_concurrent_services(configs)

    table = Table(title="并发任务执行报告")
    table.add_column("服务名称", style="cyan")
    table.add_column("状态码", style="green")
    table.add_column("耗时 (ms)", justify="right", style="yellow")
    table.add_column("返回结果", style="white")

    for r in results:
        table.add_row(
            r.service_name,
            str(r.service_code),
            f"{r.elapsed_ms:.2f}",
            r.data,
        )

    console.print(table)


def main() -> None:
    console.print("[bold purple]=== Phase 0 Toolkit 综合验证 ===[/bold purple]")
    demo_data_batch()
    demo_decorators()
    asyncio.run(demo_async_runner())


if __name__ == "__main__":
    main()
