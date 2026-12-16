"""State transitions for one kennel. Values are synthetic demo parameters."""

from dataclasses import dataclass
from datetime import datetime, timedelta

STALE_AFTER = timedelta(seconds=15)


@dataclass
class Monitor:
    reference_db: float
    status: str = "Pending"
    reason: str | None = None
    last_observed: datetime | None = None
    last_received: datetime | None = None
    flagged: int = 0
    normal: int = 0

    def stale(self, now: datetime) -> bool:
        return self.last_received is not None and now - self.last_received >= STALE_AFTER

    def update(
        self, observed_at: datetime, noise_db: float, temperature_c: float, *,
        received_at: datetime,
    ) -> None:
        """Apply one validated reading. Ignore duplicates and out-of-order data."""
        if self.last_observed is not None and observed_at <= self.last_observed:
            return
        if self.stale(received_at):
            self.flagged = self.normal = 0
        self.last_observed = observed_at
        self.last_received = received_at

        causes = []
        if noise_db >= self.reference_db + 15:
            causes.append("noise")
        if temperature_c >= 30:
            causes.append("heat")

        if causes:
            self.normal = 0
            self.flagged += 1
            if self.flagged >= 4:
                self.status = "Alert"
            elif self.flagged >= 2 and self.status != "Alert":
                self.status = "Watch"
            if self.status in ("Watch", "Alert"):
                self.reason = " + ".join(causes)
        else:
            self.flagged = 0
            self.normal += 1
            if self.status == "Pending" or self.normal >= 2:
                self.status = "Calm"
                self.reason = None
