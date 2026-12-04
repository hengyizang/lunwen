"""Shared absolute-start scheduling for telemetry capture scripts."""

from __future__ import annotations

import argparse
import time
from datetime import datetime, timezone
from typing import Callable, Optional


UTC = timezone.utc


def parse_start_at(value: str) -> datetime:
    """Parse an ISO 8601 timestamp that includes an explicit UTC offset."""
    normalized = value.strip()
    if normalized.endswith(("Z", "z")):
        normalized = f"{normalized[:-1]}+00:00"

    try:
        start_at = datetime.fromisoformat(normalized)
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "--start-at must be ISO 8601, for example "
            "2026-11-13T15:45:00-05:00 or 2026-11-13T20:45:00Z."
        ) from error

    if start_at.tzinfo is None or start_at.utcoffset() is None:
        raise argparse.ArgumentTypeError(
            "--start-at must include a UTC offset so two laptops interpret "
            "the same instant."
        )

    return start_at.astimezone(UTC)


def format_utc(timestamp: datetime) -> str:
    """Format a timezone-aware timestamp as a compact UTC ISO 8601 value."""
    return (
        timestamp.astimezone(UTC)
        .isoformat(timespec="milliseconds")
        .replace("+00:00", "Z")
    )


def utc_now() -> str:
    """Return the current UTC time using the CSV timestamp format."""
    return format_utc(datetime.now(UTC))


def wait_for_start(start_at: Optional[datetime], while_armed: Optional[Callable[[], None]] = None) -> None:
    """Wait until an optional absolute start time or fail if it has passed."""
    if start_at is None:
        return

    remaining = start_at.timestamp() - time.time()
    if remaining <= 0.0:
        raise ValueError(
            f"--start-at {format_utc(start_at)} has already passed; "
            "choose a future time."
        )

    print(
        f"Armed for {format_utc(start_at)} "
        f"(waiting {remaining:.1f} s before recording)."
    )
    while True:
        remaining = start_at.timestamp() - time.time()
        if remaining <= 0.0:
            return
        if while_armed is not None:
            while_armed()
            remaining = max(0.0, start_at.timestamp() - time.time())
        time.sleep(min(remaining, 0.25))
