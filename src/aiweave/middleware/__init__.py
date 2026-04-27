"""Middleware package for aiweave.

Re-exports all middleware classes for convenient top-level access.
Zero external dependencies — stdlib only.
"""

from aiweave.middleware.ab_test import ABTestMiddleware
from aiweave.middleware.batching import BatchingMiddleware
from aiweave.middleware.cache import CachingMiddleware
from aiweave.middleware.circuit_breaker import CircuitBreakerMiddleware
from aiweave.middleware.consensus import ConsensusMiddleware
from aiweave.middleware.content_filter import ContentFilterMiddleware
from aiweave.middleware.fallback import FallbackMiddleware
from aiweave.middleware.function_calling import FunctionCallingMiddleware
from aiweave.middleware.load_balancing import LoadBalancingMiddleware
from aiweave.middleware.prompt_template import PromptTemplateMiddleware
from aiweave.middleware.retry import RetryMiddleware
from aiweave.middleware.stream_aggregation import StreamAggregationMiddleware
from aiweave.middleware.tracking import TrackingMiddleware

__all__ = [
    "ABTestMiddleware",
    "BatchingMiddleware",
    "CachingMiddleware",
    "CircuitBreakerMiddleware",
    "ConsensusMiddleware",
    "ContentFilterMiddleware",
    "FallbackMiddleware",
    "FunctionCallingMiddleware",
    "LoadBalancingMiddleware",
    "PromptTemplateMiddleware",
    "RetryMiddleware",
    "StreamAggregationMiddleware",
    "TrackingMiddleware",
]
