from abc import ABC, abstractmethod


class AnalyticsService(ABC):
    """Records how the app is used
    Deferred it's not built in the prototype."""

    @abstractmethod
    def log_request(self, product_ids: list[str], status: str) -> None:
        """Shows that someone asked about these products"""

    @abstractmethod
    def log_unknown_code(self, code: str) -> None:
        """Records a code that wasn't recognised"""