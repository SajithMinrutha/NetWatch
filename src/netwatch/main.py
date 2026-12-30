from .dns_inspector import DNSResolver


def main():

    resolver = DNSResolver()
    result = resolver.resolve("google.com")
    print(f"Domain: {result.domain}")
    print("\nIPv4 Addresses:")
    for address in result.ipv4_addresses:
        print(address)
    print("\nIPv6 Addresses:")
    for address in result.ipv6_addresses:
        print(address)
    print(f"\nLookup Duration: {result.duration_ms:.2f} ms")
    print(f"Success: {result.success}")
    if result.error:
        print(f"Error: {result.error}")


if __name__ == "__main__":
    main()
