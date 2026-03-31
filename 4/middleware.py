from typing import Any
class Middleware:
    def __init__(self, next_middleware=None):
        self.next = next_middleware

    def handle(self, request):
        if self.next:
            return self.next.handle(request)
        return self.send(request)

    def send(self, request: Any):
        return f"Request sent to {request.url}"

class NullMiddleware(Middleware):
        def handle(self, request):
            return self.send(request)


class LoggingMiddleware(Middleware):
    def handle(self, request):
        print("LOG: sending request")
        return super().handle(request)


class AuthMiddleware(Middleware):
    def handle(self, request):
        if request.auth_token:
            request.headers["Authorization"] = request.auth_token
        return super().handle(request)


class CacheMiddleware(Middleware):
    def handle(self, request):
        print("Cache check...")
        return super().handle(request)


class RetryMiddleware(Middleware):
    def handle(self, request):
        print(f"Retries: {request.retries}")
        return super().handle(request)


class CompressionMiddleware(Middleware):
    def handle(self, request):
        if request.compression:
            print(f"Compression: {request.compression}")
        return super().handle(request)