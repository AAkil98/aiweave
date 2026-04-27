"""aiweave — composable AI client library.

Re-exports the public API surface: base client, types, errors, and middleware.
"""

__version__ = "1.0.0"

from aiweave._base import BaseAgentClient
from aiweave._errors import (
    AgentError,
    CircuitOpenError,
    MiddlewareError,
    ProviderError,
    RetryExhaustedError,
)
from aiweave._types import (
    AgentRequest,
    AgentResponse,
    Attachment,
    StreamChunk,
    TrackingStats,
)
from aiweave.middleware import (
    ABTestMiddleware,
    BatchingMiddleware,
    CachingMiddleware,
    CircuitBreakerMiddleware,
    ConsensusMiddleware,
    ContentFilterMiddleware,
    FallbackMiddleware,
    FunctionCallingMiddleware,
    LoadBalancingMiddleware,
    PromptTemplateMiddleware,
    RetryMiddleware,
    StreamAggregationMiddleware,
    TrackingMiddleware,
)

__all__ = [
    "BaseAgentClient",
    "Attachment",
    "AgentRequest",
    "AgentResponse",
    "StreamChunk",
    "TrackingStats",
    "AgentError",
    "ProviderError",
    "CircuitOpenError",
    "RetryExhaustedError",
    "MiddlewareError",
    "ABTestMiddleware",
    "BatchingMiddleware",
    "RetryMiddleware",
    "CircuitBreakerMiddleware",
    "CachingMiddleware",
    "ConsensusMiddleware",
    "ContentFilterMiddleware",
    "FunctionCallingMiddleware",
    "LoadBalancingMiddleware",
    "PromptTemplateMiddleware",
    "StreamAggregationMiddleware",
    "TrackingMiddleware",
    "FallbackMiddleware",
]
