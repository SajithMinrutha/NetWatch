import time

import httpx

from .certificate import inspect_certificate as inspect_tls_certificate
from .models import HTTPResult


class HTTPClient:
    def __init__(self):
        self.client = httpx.Client(timeout=5.0, follow_redirects=False)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.client.close()

    def _request(self, method, url):
        start = time.perf_counter()
        try:
            response = self.client.request(method, url)
            response_time = (time.perf_counter() - start) * 1000
            return HTTPResult(
                url=str(response.url),
                method=method,
                status_code=response.status_code,
                reason_phrase=response.reason_phrase,
                http_version=response.http_version,
                headers=dict(response.headers),
                response_time_ms=response_time,
                success=True,
                is_redirect=response.is_redirect,
            )

        except httpx.RequestError as error:
            response_time = (time.perf_counter() - start) * 1000
            return HTTPResult(
                url=url,
                method=method,
                status_code=None,
                reason_phrase=None,
                http_version=None,
                headers=None,
                response_time_ms=response_time,
                success=False,
                is_redirect=False,
                error=str(error),
            )

    def inspect_certificate(self, url):
        return inspect_tls_certificate(url)

    def inspect_redirect_chain(self, url):
        response = self.client.get(url, follow_redirects=True)
        chain = []
        for redirect in response.history:
            chain.append(
                {
                    "url": str(redirect.url),
                    "status_code": redirect.status_code,
                    "location": redirect.headers.get("location"),
                }
            )
        return {
            "redirect_count": len(chain),
            "redirects": chain,
            "final_url": str(response.url),
            "final_status_code": response.status_code,
        }

    def get(self, url):
        return self._request("GET", url)

    def head(self, url):
        return self._request("HEAD", url)
