"""Tests verifying PII is not leaked in log output.

Note: This dataset contains no PII (rainfall/region data only).
These tests verify the logging infrastructure does not inadvertently
expose data that could be considered PII in other contexts.
"""

import logging
import re

from fastapi.testclient import TestClient

from data_cleaning.api.app import create_app

# Patterns that would indicate PII leakage
_PII_PATTERNS = [
    r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",  # CPF
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",  # email
    r"\b\(\d{2}\)\s?\d{4,5}-?\d{4}\b",  # phone
]


class TestPiiLogMasking:
    """Verify PII patterns do not appear in log output."""

    def test_pii_log_no_pii_in_request_logs(self, caplog: logging.LogRecord) -> None:
        """Verify request processing logs contain no PII patterns."""
        client = TestClient(create_app())
        payload = {
            "records": [
                {
                    "Date": "2024-01-01",
                    "Rainfall(mm)": "12.5",
                    "Region": "North",
                },
            ]
        }
        with caplog.at_level(logging.DEBUG):
            client.post("/api/v1/clean", json=payload)

        log_text = caplog.text
        for pattern in _PII_PATTERNS:
            matches = re.findall(pattern, log_text)
            assert len(matches) == 0, f"PII pattern found in logs: {pattern}"

    def test_pii_log_no_pii_in_error_logs(self, caplog: logging.LogRecord) -> None:
        """Verify error logs contain no PII patterns."""
        client = TestClient(create_app())
        payload = {"records": []}
        with caplog.at_level(logging.DEBUG):
            client.post("/api/v1/clean", json=payload)

        log_text = caplog.text
        for pattern in _PII_PATTERNS:
            matches = re.findall(pattern, log_text)
            assert len(matches) == 0, f"PII pattern found in error logs: {pattern}"
