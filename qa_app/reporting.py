"""Real Allure when installed; explicit fallback for offline test execution."""
import logging
from contextlib import contextmanager

try:
    import allure as allure
except ImportError:
    logging.getLogger(__name__).warning("Allure not installed; no Allure report will be generated")

    class _OfflineReporting:
        @staticmethod
        @contextmanager
        def step(_title):
            yield

    allure = _OfflineReporting()
