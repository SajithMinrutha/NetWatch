import socket
import ssl
from typing import Any
from urllib.parse import urlparse

from .models import CertificateResult


def extract_name(name: Any) -> dict[str, str]:
    return {str(key): str(value) for group in name for key, value in group}


def inspect_certificate(url):
    parsed_url = urlparse(url)
    hostname = parsed_url.hostname
    port = parsed_url.port or 443
    context = ssl.create_default_context()

    try:
        with (
            socket.create_connection((hostname, port), timeout=5) as connection,
            context.wrap_socket(connection, server_hostname=hostname) as tls_connection,
        ):
            certificate = tls_connection.getpeercert()

        if certificate is None:
            raise ssl.SSLError("Peer did not provide a certificate")

        return CertificateResult(
            hostname=hostname,
            port=port,
            subject=extract_name(certificate["subject"]),
            issuer=extract_name(certificate["issuer"]),
            serial_number=str(certificate["serialNumber"]),
            valid_from=str(certificate["notBefore"]),
            valid_until=str(certificate["notAfter"]),
            subject_alt_names=[
                value
                for name_type, value in certificate.get("subjectAltName", ())
                if name_type == "DNS" and isinstance(value, str)
            ],
            success=True,
        )

    except (OSError, ssl.SSLError) as exc:
        return CertificateResult(
            hostname=hostname,
            port=port,
            subject={},
            issuer={},
            serial_number="",
            valid_from="",
            valid_until="",
            subject_alt_names=[],
            success=False,
            error=str(exc),
        )
