import unittest

from pydantic import ValidationError

from app.core.settings import Settings


class TestSettings(unittest.TestCase):
    def test_empty_secret_key_is_replaced_outside_production(self) -> None:
        settings = Settings(environment="development", secret_key="")
        assert settings.secret_key
        assert len(settings.secret_key) >= 32

    def test_empty_secret_key_is_rejected_in_production(self) -> None:
        rejected = False
        try:
            Settings(
                environment="production",
                secret_key="",
                session_secret="s",
                client_id="c",
                client_secret="c",
                fernet_key="f",
            )
        except ValidationError:
            rejected = True
        assert rejected


if __name__ == "__main__":
    unittest.main()
