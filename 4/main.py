from builder import HttpRequestBuilder
from middleware import (
    LoggingMiddleware,
    AuthMiddleware,
    CacheMiddleware,
    RetryMiddleware,
    CompressionMiddleware,
    NullMiddleware
)

# Builder
request = (
    HttpRequestBuilder("https://api.test.com")
    .set_method("POST")
    .set_auth("Bearer 123")
    .enable_compression("gzip")
    .build()
)

# Decorator chain (любая комбинация!)
chain = LoggingMiddleware(
    AuthMiddleware(
        CacheMiddleware(
            RetryMiddleware(
                CompressionMiddleware(
                    NullMiddleware()
                )
            )
        )
    )
)

result = chain.handle(request)
print(result)