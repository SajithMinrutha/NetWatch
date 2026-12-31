from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class HTTPResult:
    url: str
    method: str
    status_code: int | None
    reason_phrase: str | None
    http_version: str | None
    headers: dict[str, str] | None
    response_time_ms: float
    success: bool
    is_redirect: bool
    error: str | None = None

    def to_dict(self):
        return asdict(self)


from dataclasses import dataclass


@dataclass(frozen=True)
class CertificateResult:
    hostname: str
    port: int
    subject: dict[str, str]
    issuer: dict[str, str]
    serial_number: str
    valid_from: str
    valid_until: str
    subject_alt_names: list[str]
    success: bool
    error: str | None = None

    def to_dict(self):
        return asdict(self)
