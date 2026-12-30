import socket
import time


class DNSResolver:
    def resolve_ipv4(self, domain):
        start = time.perf_counter()
        try:
            results = socket.getaddrinfo(domain, None, family=socket.AF_INET)
        except socket.gaierror as error:
            print(f"DNS resolution failed: {error}")
            return [], (time.perf_counter() - start) * 1000
        addresses = []
        for result in results:
            address = result[4][0]
            addresses.append(address)
        duration = (time.perf_counter() - start) * 1000
        return addresses, duration

    def resolve_ipv6(self, domain):
        start = time.perf_counter()
        try:
            results = socket.getaddrinfo(domain, None, family=socket.AF_INET6)
        except socket.gaierror as error:
            print(f"DNS resolution failed: {error}")
            return [], (time.perf_counter() - start) * 1000
        addresses = []
        for result in results:
            address = result[4][0]
            addresses.append(address)
        duration = (time.perf_counter() - start) * 1000
        return addresses, duration
