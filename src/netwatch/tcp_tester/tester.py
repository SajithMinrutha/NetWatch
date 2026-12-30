import socket
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from .models import TCPResult


class TCPConnectionTester:
    def __init__(self, timeout=1, max_workers=100):
        self.timeout = timeout
        self.max_workers = max_workers

    def test_connection(self, host, port):
        start = time.perf_counter()
        error = None
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as connection:
                connection.settimeout(self.timeout)
                connection.connect((host, port))
            status = "OPEN"
        except ConnectionRefusedError as exc:
            status = "CLOSED"
            error = str(exc)
        except TimeoutError as exc:
            status = "TIMEOUT"
            error = str(exc)
        except socket.gaierror as exc:
            status = "DNS_ERROR"
            error = str(exc)
        except OSError as exc:
            status = "ERROR"
            error = str(exc)
        duration = (time.perf_counter() - start) * 1000
        return TCPResult(
            host=host,
            port=port,
            status=status,
            duration_ms=duration,
            error=error,
        )

    def _scan_ports(self, host, ports):
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = [
                executor.submit(self.test_connection, host, port) for port in ports
            ]
            results = []
            for future in as_completed(futures):
                results.append(future.result())
        return results

    def test_connection_from_range(self, host, start, end):
        ports = range(start, end + 1)
        return self._scan_ports(host, ports)

    def test_connection_common(self, host):
        ports = [
            20,
            21,
            22,
            23,
            25,
            53,
            67,
            68,
            69,
            80,
            110,
            111,
            123,
            135,
            137,
            138,
            139,
            143,
            161,
            162,
            443,
            445,
            500,
            514,
            520,
            631,
            993,
            995,
            1434,
            1723,
            1900,
            3306,
            3389,
            4500,
            5900,
            8080,
            49152,
        ]

        return self._scan_ports(host, ports)
