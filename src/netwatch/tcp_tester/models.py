from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class TCPResult:
    host: str
    port: int
    status: str
    duration_ms: float
    error: str | None = None

    def to_dict(self):
        return asdict(self)
