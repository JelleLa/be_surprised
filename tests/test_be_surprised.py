import pytest


def test_import_be_surprised():
    try:
        import be_surprised           # noqa
    except ImportError:
        pytest.fail('import be_surprised failed')
