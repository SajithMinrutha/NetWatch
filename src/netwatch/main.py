from .dns_inspector import DNSResolver


def main():
    print("Hello from netwatch!")
    resolver = DNSResolver()
    print(DNSResolver().resolve_ipv4("googlejjf.com"))
    print(DNSResolver().resolve_ipv6("google.com"))


if __name__ == "__main__":
    main()
