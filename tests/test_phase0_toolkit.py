"""Phase 0 Toolkit 单元测试。"""

import asyncio
import unittest
from unittest.mock import patch

from phases.phase0_toolkit import (
    DataBatch,
    Sample,
    mock_remote_fetch,
    retry,
    run_concurrent_services,
    timer,
)


class TestDataBatch(unittest.TestCase):
    def test_container_protocol_and_labels(self) -> None:
        samples = [
            Sample(sample_id=1, label=0, payload="a"),
            Sample(sample_id=2, label=1, payload="b"),
            Sample(sample_id=3, label=1, payload="c"),
        ]
        batch = DataBatch(samples)

        self.assertEqual(len(batch), 3)
        self.assertEqual(batch[0], samples[0])
        self.assertEqual(batch[1:], samples[1:])
        self.assertEqual(list(batch), samples)
        self.assertEqual(batch.labels, [0, 1, 1])
        self.assertEqual(repr(batch), "DataBatch(size=3, first_id=1)")

    def test_empty_batch_and_type_check(self) -> None:
        empty_batch: DataBatch[str] = DataBatch([])
        self.assertEqual(len(empty_batch), 0)
        self.assertEqual(repr(empty_batch), "DataBatch(size=0, empty)")

        with self.assertRaises(TypeError):
            DataBatch("not-a-list")  # type: ignore[arg-type]


class TestDecorators(unittest.TestCase):
    def test_timer_preserves_metadata_and_return_value(self) -> None:
        @timer(unit="ms", verbose=False)
        def add(a: int, b: int) -> int:
            """Add two integers."""
            return a + b

        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add.__name__, "add")
        self.assertEqual(add.__doc__, "Add two integers.")

    def test_retry_exponential_backoff_and_recovery(self) -> None:
        call_count = 0

        @retry(
            max_attempts=4,
            initial_delay=0.1,
            backoff_factor=2.0,
            exceptions=(ValueError,),
        )
        def flaky() -> str:
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ValueError("transient")
            return "ok"

        with patch("phases.phase0_toolkit.decorators.time.sleep") as mock_sleep:
            self.assertEqual(flaky(), "ok")
            self.assertEqual(call_count, 3)
            self.assertEqual([c.args[0] for c in mock_sleep.call_args_list], [0.1, 0.2])

    def test_retry_exhausted_raises(self) -> None:
        @retry(max_attempts=2, initial_delay=0.01, exceptions=(RuntimeError,))
        def always_fail() -> None:
            raise RuntimeError("boom")

        with (
            patch("phases.phase0_toolkit.decorators.time.sleep"),
            self.assertRaises(RuntimeError),
        ):
            always_fail()

    def test_retry_invalid_max_attempts(self) -> None:
        with self.assertRaises(ValueError):
            retry(max_attempts=0)


class TestAsyncRunner(unittest.TestCase):
    def test_mock_remote_fetch_success_and_failure(self) -> None:
        res = asyncio.run(mock_remote_fetch("svc-a", 0.01))
        self.assertEqual(res.service_name, "svc-a")
        self.assertEqual(res.service_code, 200)
        self.assertGreaterEqual(res.elapsed_ms, 5.0)
        self.assertIn("svc-a", res.data)

        with self.assertRaises(ConnectionError):
            asyncio.run(mock_remote_fetch("svc-err", 0.001, fail=True))

    def test_run_concurrent_services(self) -> None:
        configs = [("svc-1", 0.02), ("svc-2", 0.01), ("svc-3", 0.02)]
        results = asyncio.run(run_concurrent_services(configs))
        self.assertEqual([r.service_name for r in results], ["svc-1", "svc-2", "svc-3"])
        self.assertTrue(all(r.service_code == 200 for r in results))


if __name__ == "__main__":
    unittest.main()
