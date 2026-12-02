from collections.abc import Generator

from {{ cookiecutter.module_name }}.utils import logger


def test_logger_emits_record_when_level_method_is_called(
    capture_logs: Generator[list[str]], log_method: str, message: str
) -> None:
    getattr(logger, log_method)(message)
    logs = list(capture_logs)
    assert message in logs[0]
    assert log_method.upper() in logs[0]
