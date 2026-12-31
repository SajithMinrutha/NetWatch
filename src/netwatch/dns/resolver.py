import socket
import time

from .models import DNSResult


class DNSResolver:
    def _resolve_address(self, domain, family):
        try:
            results = socket.getaddrinfo(
                domain,
                None,
                family,
            )
        except socket.gaierror:
            return []
        addresses = []
        for result in results:
            address = result[4][0]
            addresses.append(address)
        return list(set(addresses))

    def resolve(self, domain):
        start = time.perf_counter()
        ipv4_addresses = self._resolve_address(domain, socket.AF_INET)
        ipv6_addresses = self._resolve_address(domain, socket.AF_INET6)
        duration = (time.perf_counter() - start) * 1000
        success = bool(ipv4_addresses or ipv6_addresses)
        error = None
        if not success:
            error = f"Unable to resolve domain: {domain}"
        return DNSResult(
            domain=domain,
            ipv4_addresses=ipv4_addresses,
            ipv6_addresses=ipv6_addresses,
            duration_ms=duration,
            success=success,
            error=error,
        )
