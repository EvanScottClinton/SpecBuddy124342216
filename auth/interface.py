from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional


@dataclass
class StaffUser:
    """Staff user for the staff member"""
    id: str
    name: str


class AuthService(ABC):
    """Checks who's using the app"""

    @abstractmethod
    def verify(self, token: str) -> Optional[StaffUser]:
        """Checks who's logging in and gives back the staff member, or None if it's not a real login"""