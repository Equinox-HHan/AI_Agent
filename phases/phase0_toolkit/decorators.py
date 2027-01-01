"""生产级通用装饰器：高精度计时器与指数退避重试器。"""

import functools
import time
from collections.abc import Callable
from typing import Literal


def timer[**P, R](
    unit: Literal["ms", "s"] = "ms",
    verbose: bool = True,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """高精度函数执行耗时统计装饰器。"""

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            start_time = time.perf_counter()
            result = func(*args, **kwargs)
            duration = time.perf_counter() - start_time

            if verbose:
                match unit.lower():
                    case "ms":
                        display_time = f"{duration * 1000.0:.3f} ms"
                    case "s":
                        display_time = f"{duration:.4f} s"
                    case _:
                        display_time = f"{duration:.4f} s"
                print(f"[Timer] {func.__name__} 执行耗时 {display_time}")

            return result

        return wrapper

    return decorator


def retry[**P, R](
    max_attempts: int = 5,
    initial_delay: float = 0.5,
    backoff_factor: float = 2.0,
    exceptions: tuple[type[Exception], ...] = (Exception,),
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """指数退避重试装饰器，适用于不稳定网络或模型 API 调用。"""
    if max_attempts < 1:
        raise ValueError("max_attempts 必须大于等于 1")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            delay = initial_delay

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as err:
                    if attempt == max_attempts:
                        print(
                            f"[Retry-Out] {func.__name__} 达到最大尝试次数 "
                            f"{max_attempts}"
                        )
                        raise
                    print(
                        f"[Retry {attempt}/{max_attempts}] {func.__name__} "
                        f"触发异常: {err}，{delay:.2f}s 后重试"
                    )
                    time.sleep(delay)
                    delay *= backoff_factor

            raise RuntimeError("Unreachable")

        return wrapper

    return decorator
