from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class DNSResult:
    domain: str
    ipv4_addresses: list[str]
    ipv6_addresses: list[str]
    duration_ms: float
    success: bool
    error: str | None = None

    def to_dict(self):
        return asdict(self)
