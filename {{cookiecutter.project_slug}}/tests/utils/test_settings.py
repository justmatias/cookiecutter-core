from {{ cookiecutter.module_name }}.utils import Settings


def test_settings_environment_is_testing_when_running_tests() -> None:
    assert Settings.ENVIRONMENT == "testing"
