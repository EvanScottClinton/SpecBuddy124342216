from typing import Optional

from auth.interface import AuthService, StaffUser

DEMO_TOKEN = "demo-staff-token"
DEMO_USER = StaffUser(id="staff-001", name="Demo Staff Member")


class MockAuth(AuthService):
    """Pretend login that only accepts the demo token"""

    def verify(self, token: str) -> Optional[StaffUser]:
        """Gives back the demo staff member if the token is right or none if it isn't"""
        if token == DEMO_TOKEN:
            return DEMO_USER
        return None