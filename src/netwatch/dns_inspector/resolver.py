import socket


class DNSResolver:
    def resolve_ipv4(self, domain):
        try:
            results = socket.getaddrinfo(domain, None, family=socket.AF_INET)
        except socket.gaierror as error:
            print(f"DNS resolution failed: {error}")
            return []
        addresses = []
        for result in results:
            address = result[4][0]
            addresses.append(address)
        return addresses

    def resolve_ipv6(self, domain):
        try:
            results = socket.getaddrinfo(domain, None, family=socket.AF_INET6)
        except socket.gaierror as error:
            print(f"DNS resolution failed: {error}")
            return []
        addresses = []
        for result in results:
            address = result[4][0]
            addresses.append(address)
        return addresses
