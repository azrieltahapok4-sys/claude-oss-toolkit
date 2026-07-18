"""Minimal Anthropic Messages API client."""
from __future__ import annotations
import os
import httpx

API_URL = "https://api.anthropic.com/v1/messages"

class ClaudeClient:
    def __init__(self, api_key: str | None = None, model: str = "claude-sonnet-4-20250514"):
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY", "")
        self.model = model
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY is required")

    def chat(self, prompt: str, max_tokens: int = 1024) -> str:
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }
        payload = {
            "model": self.model,
            "max_tokens": max_tokens,
            "messages": [{"role": "user", "content": prompt}],
        }
        with httpx.Client(timeout=60) as client:
            r = client.post(API_URL, headers=headers, json=payload)
            r.raise_for_status()
            data = r.json()
        parts = data.get("content") or []
        return "".join(p.get("text", "") for p in parts if p.get("type") == "text")
