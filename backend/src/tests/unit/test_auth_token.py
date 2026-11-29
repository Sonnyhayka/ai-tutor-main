import unittest

from app.core.encrypt import encrypt_key
from app.models.auth_token import AuthToken
from app.services.auth_token import AuthTokenService
from tests.base import BaseTestCase


class TestAuthTokenService(BaseTestCase):
    def test_get_auth_token_without_expiry(self) -> None:
        user = self.create_registered_user()
        self.db_session.add(
            AuthToken(
                access_token=encrypt_key("access"),
                refresh_token=encrypt_key("refresh"),
                expiry=None,
                email=user.email,
                user_id=user.id,
            ),
        )
        self.db_session.commit()
        token = AuthTokenService.get_auth_token(self.db_session, user.id)
        assert token is not None
        assert token.user_id == user.id


if __name__ == "__main__":
    unittest.main()
