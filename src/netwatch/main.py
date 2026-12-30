from .dns_inspector import DNSResolver


def main():
    print("Hello from netwatch!")
    resolver = DNSResolver()
    address_ipv4, duration_ipv4 = resolver.resolve_ipv4("goowdsdgle.com")
    address_ipv6, duration_ipv6 = resolver.resolve_ipv6("google.com")

    print("\nIPv4 Addresses:")
    print(address_ipv4)
    print(f"Lookup duration:{duration_ipv4:.2f} ms")

    print("\nIPv6 Addresses:")
    print(address_ipv6)
    print(f"Lookup duration:{duration_ipv6:.2f} ms\n")


if __name__ == "__main__":
    main()
