"""Tests that the public API surface is importable and complete."""

from __future__ import annotations

import pytest


class TestCoreImports:
    """Verify top-level package exports work with zero external dependencies."""

    def test_import_package(self) -> None:
        import aiweave

        assert hasattr(aiweave, "__all__")

    def test_all_has_24_names(self) -> None:
        from aiweave import __all__

        assert len(__all__) == 24

    @pytest.mark.parametrize(
        "name",
        [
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
        ],
    )
    def test_public_name_importable(self, name: str) -> None:
        import aiweave

        assert hasattr(aiweave, name)
        assert name in aiweave.__all__

    def test_base_client_is_abc(self) -> None:
        from aiweave import BaseAgentClient
        import abc

        assert issubclass(BaseAgentClient, abc.ABC)

    def test_error_hierarchy(self) -> None:
        from aiweave import (
            AgentError,
            ProviderError,
            MiddlewareError,
            CircuitOpenError,
            RetryExhaustedError,
        )

        assert issubclass(ProviderError, AgentError)
        assert issubclass(MiddlewareError, AgentError)
        assert issubclass(CircuitOpenError, MiddlewareError)
        assert issubclass(RetryExhaustedError, MiddlewareError)

    def test_middleware_are_base_clients(self) -> None:
        from aiweave import (
            BaseAgentClient,
            ABTestMiddleware,
            BatchingMiddleware,
            RetryMiddleware,
            CircuitBreakerMiddleware,
            CachingMiddleware,
            ConsensusMiddleware,
            ContentFilterMiddleware,
            FunctionCallingMiddleware,
            LoadBalancingMiddleware,
            PromptTemplateMiddleware,
            StreamAggregationMiddleware,
            TrackingMiddleware,
            FallbackMiddleware,
        )

        for cls in [
            ABTestMiddleware,
            BatchingMiddleware,
            RetryMiddleware,
            CircuitBreakerMiddleware,
            CachingMiddleware,
            ConsensusMiddleware,
            ContentFilterMiddleware,
            FunctionCallingMiddleware,
            LoadBalancingMiddleware,
            PromptTemplateMiddleware,
            StreamAggregationMiddleware,
            TrackingMiddleware,
            FallbackMiddleware,
        ]:
            assert issubclass(cls, BaseAgentClient)


class TestProviderImportIsolation:
    """Verify provider subpackages don't fail on import of the module itself."""

    def test_providers_package_imports(self) -> None:
        import aiweave.providers

        assert aiweave.providers is not None

    def test_cloud_package_imports(self) -> None:
        import aiweave.providers.cloud

        assert aiweave.providers.cloud is not None

    def test_local_server_package_imports(self) -> None:
        import aiweave.providers.local_server

        assert aiweave.providers.local_server is not None

    def test_native_package_imports(self) -> None:
        import aiweave.providers.native

        assert aiweave.providers.native is not None
