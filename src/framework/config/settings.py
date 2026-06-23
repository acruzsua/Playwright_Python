from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    base_url: str = "https://www.saucedemo.com/"
    headless: bool = True
    browser: str = "chromium"
    timeout: int = 10000
    standard_username: str = "standard_user"
    standard_password: str = "secret_sauce"
    invalid_username: str = "invalid"
    invalid_password: str = "secret_sauce"

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            base_url=os.getenv("BASE_URL", "https://www.saucedemo.com/"),
            headless=os.getenv("HEADLESS", "true").lower() in {"1", "true", "yes"},
            browser=os.getenv("BROWSER", "chromium").lower(),
            timeout=int(os.getenv("TIMEOUT", "10000")),
            standard_username=os.getenv("STANDARD_USERNAME", "standard_user"),
            standard_password=os.getenv("STANDARD_PASSWORD", "secret_sauce"),
            invalid_username=os.getenv("INVALID_USERNAME", "invalid"),
            invalid_password=os.getenv("INVALID_PASSWORD", "secret_sauce"),
        )
