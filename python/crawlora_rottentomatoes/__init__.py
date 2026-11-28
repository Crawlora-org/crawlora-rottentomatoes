"""Typed Rotten Tomatoes client for the Crawlora hosted API."""

from .platform import RottenTomatoesClient, AsyncRottenTomatoesClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = RottenTomatoesClient
AsyncClient = AsyncRottenTomatoesClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Rotten Tomatoes'
PLATFORM = 'rottentomatoes'
CONTRACT_REVISION = 'sha256:20953e2760b7109098d4b3d1d5e390c913a25b4a476765707f479539873523c4'

__all__ = [
    "RottenTomatoesClient", "AsyncRottenTomatoesClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
