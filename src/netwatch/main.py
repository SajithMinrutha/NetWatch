from .tcp_tester import TCPConnectionTester


def main():
    tester = TCPConnectionTester(max_workers=100)

    results = tester.test_connection_common("kdu.ac.lk")

    for result in results:
        if result.status == "OPEN":
            print(result)


if __name__ == "__main__":
    main()
