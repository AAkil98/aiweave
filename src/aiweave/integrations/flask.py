"""Flask integration for aiweave.

Provides Flask extension and streaming response helpers.
Requires the optional flask dependency.
"""

from __future__ import annotations

from typing import Any, Iterator, TYPE_CHECKING

from aiweave._base import BaseAgentClient
from aiweave._types import AgentRequest

if TYPE_CHECKING:
    from flask import Flask, Response

__all__ = ["AIWeave", "stream_response"]

# Deferred import check
try:
    from flask import current_app, Response

    _FLASK_AVAILABLE = True
except ImportError:
    _FLASK_AVAILABLE = False


class AIWeave:
    """Flask extension for aiweave.

    Stores a aiweave client in Flask app config and provides
    easy access via the extension pattern.

    Raises:
        ImportError: If flask is not installed.

    Example:
        ```python
        from flask import Flask
        from aiweave.integrations.flask import AIWeave

        app = Flask(__name__)
        aiweave = AIWeave(app, client=MyClient())

        @app.route("/generate")
        async def generate():
            client = aiweave.client
            response = await client.send_request(AgentRequest(prompt="Hello"))
            return {"response": response.content}
        ```
    """

    def __init__(
        self,
        app: Flask | None = None,
        client: BaseAgentClient | None = None,
        config_key: str = "AIWEAVE_CLIENT",
    ) -> None:
        """Initialize Flask extension.

        Args:
            app: Flask application (optional, can use init_app later).
            client: AIWeave client to store.
            config_key: Key in app.config for client (default: "AIWEAVE_CLIENT").

        Raises:
            ImportError: If flask is not installed.
        """
        if not _FLASK_AVAILABLE:
            raise ImportError(
                "Flask integration requires flask. "
                "Install with: pip install aiweave[flask]"
            )

        self.config_key = config_key
        self._client = client

        if app is not None:
            self.init_app(app, client)

    def init_app(
        self, app: Flask, client: BaseAgentClient | None = None
    ) -> None:
        """Initialize extension with Flask app.

        Args:
            app: Flask application.
            client: AIWeave client (optional, uses __init__ client if not provided).
        """
        if client is not None:
            self._client = client

        if self._client is not None:
            app.config[self.config_key] = self._client

    @property
    def client(self) -> BaseAgentClient:
        """Get the aiweave client from current app config.

        Returns:
            The aiweave client.

        Raises:
            ValueError: If client not configured.
        """
        if not _FLASK_AVAILABLE:
            raise ImportError(
                "Flask integration requires flask. "
                "Install with: pip install aiweave[flask]"
            )

        client = current_app.config.get(self.config_key)
        if client is None:
            raise ValueError(
                f"Client not configured. Set {self.config_key} in app.config "
                "or pass client to AIWeave(app, client=...)"
            )
        return client


def _sync_stream_generator(
    client: BaseAgentClient, request: AgentRequest
) -> Iterator[str]:
    """Internal generator for Flask SSE streaming.

    Note: This is a synchronous wrapper that won't work with async clients.
    For production use, consider using Flask with async support (Quart).

    Args:
        client: The aiweave client.
        request: The agent request.

    Yields:
        SSE-formatted chunks.
    """
    # This is a simplified version that doesn't actually stream
    # Real async streaming in Flask requires Quart or similar
    yield f"data: Use Quart for true async streaming\n\n"
    yield "data: [DONE]\n\n"


def stream_response(
    client: BaseAgentClient,
    request: AgentRequest,
) -> Response:
    """Create a Flask Response with SSE streaming.

    Note: True async streaming requires Quart or Flask with async support.
    This is a simplified implementation for demonstration.

    Args:
        client: The aiweave client.
        request: The agent request to stream.

    Returns:
        Flask Response with SSE stream.

    Raises:
        ImportError: If flask is not installed.

    Example:
        ```python
        @app.route("/stream")
        def stream_generate():
            aiweave = AIWeave()
            request = AgentRequest(prompt="Tell me a story")
            return stream_response(aiweave.client, request)
        ```
    """
    if not _FLASK_AVAILABLE:
        raise ImportError(
            "Flask integration requires flask. "
            "Install with: pip install aiweave[flask]"
        )

    return Response(
        _sync_stream_generator(client, request),
        mimetype="text/event-stream",
    )
