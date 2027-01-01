"""基于面向对象与 Python 容器协议的样本批加载容器。"""

from collections.abc import Iterator
from dataclasses import dataclass
from typing import overload


@dataclass(frozen=True)
class Sample[T]:
    """不可变单条样本载体。"""

    sample_id: int
    label: int
    payload: T


class DataBatch[T]:
    """支持长度统计、索引切片与迭代的泛型样本批容器。"""

    def __init__(self, samples: list[Sample[T]]) -> None:
        if not isinstance(samples, list):
            raise TypeError("samples 必须是 list 类型")
        self._samples: list[Sample[T]] = samples

    def __len__(self) -> int:
        return len(self._samples)

    @overload
    def __getitem__(self, key: int) -> Sample[T]: ...

    @overload
    def __getitem__(self, key: slice) -> list[Sample[T]]: ...

    def __getitem__(self, key: int | slice) -> Sample[T] | list[Sample[T]]:
        return self._samples[key]

    def __iter__(self) -> Iterator[Sample[T]]:
        return iter(self._samples)

    def __repr__(self) -> str:
        sample_count = len(self._samples)
        sample_preview = (
            f"first_id={self._samples[0].sample_id}" if sample_count > 0 else "empty"
        )
        return f"DataBatch(size={sample_count}, {sample_preview})"

    @property
    def labels(self) -> list[int]:
        return [s.label for s in self._samples]
