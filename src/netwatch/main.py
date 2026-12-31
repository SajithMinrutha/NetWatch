from .http import HTTPClient


def main():

    with HTTPClient() as client:
        response = client.get("https://example.com")
        certificate = client.inspect_certificate("https://example.com")

    print(response)
    print(certificate)


if __name__ == "__main__":
    main()
