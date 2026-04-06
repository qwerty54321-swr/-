from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class HIBPResult:
    account: str
    breaches: list[dict]


class HIBPClient:
    def __init__(self, api_key: str | None = None, timeout: float = 15.0) -> None:
        self.api_key = api_key or os.getenv("HIBP_API_KEY", "")
        self.timeout = timeout

    async def check_account(self, account: str) -> HIBPResult:
        if not self.api_key:
            raise RuntimeError("HIBP_API_KEY is not configured")

        try:
            import httpx
        except Exception as exc:  # pragma: no cover
            raise RuntimeError("Install httpx to use HIBP integration") from exc

        headers = {
            "hibp-api-key": self.api_key,
            "user-agent": "secbot-telegram/1.0",
        }
        params = {
            "truncateResponse": "false",
            "includeUnverified": "true",
        }
        url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{account}"

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(url, headers=headers, params=params)

        if response.status_code == 404:
            return HIBPResult(account=account, breaches=[])
        if response.status_code in (400, 401, 403, 429, 503):
            raise RuntimeError(f"HIBP API error: {response.status_code}")

        response.raise_for_status()
        data = response.json()
        return HIBPResult(account=account, breaches=data)
