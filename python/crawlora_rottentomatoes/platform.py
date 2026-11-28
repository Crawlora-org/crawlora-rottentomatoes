"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class RottenTomatoesClient(CrawloraClient):
    """Synchronous Rotten Tomatoes API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-rottentomatoes-python/0.1.0')
        super().__init__(*args, **kwargs)

    def browse_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-browse-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def browse_movies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-browse-movies', params, response_type=response_type, timeout=timeout, headers=headers)

    def browse_tv(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-browse-tv', params, response_type=response_type, timeout=timeout, headers=headers)

    def critic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-critic', params, response_type=response_type, timeout=timeout, headers=headers)

    def critic_publications(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-critic-publications', params, response_type=response_type, timeout=timeout, headers=headers)

    def critic_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-critic-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def critics_authors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-critics-authors', params, response_type=response_type, timeout=timeout, headers=headers)

    def editorial_content(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-editorial-content', params, response_type=response_type, timeout=timeout, headers=headers)

    def editorial_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-editorial-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    def editorial_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-editorial-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def editorial_section(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-editorial-section', params, response_type=response_type, timeout=timeout, headers=headers)

    def editorial_taxonomies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-editorial-taxonomies', params, response_type=response_type, timeout=timeout, headers=headers)

    def editorial_terms(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-editorial-terms', params, response_type=response_type, timeout=timeout, headers=headers)

    def editorial_types(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-editorial-types', params, response_type=response_type, timeout=timeout, headers=headers)

    def episode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-episode', params, response_type=response_type, timeout=timeout, headers=headers)

    def episode_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-episode-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def movie(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-movie', params, response_type=response_type, timeout=timeout, headers=headers)

    def movie_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-movie-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def movie_videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-movie-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    def movies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-movies', params, response_type=response_type, timeout=timeout, headers=headers)

    def person(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-person', params, response_type=response_type, timeout=timeout, headers=headers)

    def publication(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-publication', params, response_type=response_type, timeout=timeout, headers=headers)

    def publication_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-publication-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def season(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-season', params, response_type=response_type, timeout=timeout, headers=headers)

    def season_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-season-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-series', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemap_urls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-sitemap-urls', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('rottentomatoes-sitemaps', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncRottenTomatoesClient(AsyncCrawloraClient):
    """Asynchronous Rotten Tomatoes API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-rottentomatoes-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def browse_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-browse-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def browse_movies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-browse-movies', params, response_type=response_type, timeout=timeout, headers=headers)

    async def browse_tv(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-browse-tv', params, response_type=response_type, timeout=timeout, headers=headers)

    async def critic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-critic', params, response_type=response_type, timeout=timeout, headers=headers)

    async def critic_publications(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-critic-publications', params, response_type=response_type, timeout=timeout, headers=headers)

    async def critic_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-critic-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def critics_authors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-critics-authors', params, response_type=response_type, timeout=timeout, headers=headers)

    async def editorial_content(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-editorial-content', params, response_type=response_type, timeout=timeout, headers=headers)

    async def editorial_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-editorial-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    async def editorial_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-editorial-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def editorial_section(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-editorial-section', params, response_type=response_type, timeout=timeout, headers=headers)

    async def editorial_taxonomies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-editorial-taxonomies', params, response_type=response_type, timeout=timeout, headers=headers)

    async def editorial_terms(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-editorial-terms', params, response_type=response_type, timeout=timeout, headers=headers)

    async def editorial_types(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-editorial-types', params, response_type=response_type, timeout=timeout, headers=headers)

    async def episode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-episode', params, response_type=response_type, timeout=timeout, headers=headers)

    async def episode_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-episode-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def movie(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-movie', params, response_type=response_type, timeout=timeout, headers=headers)

    async def movie_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-movie-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def movie_videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-movie-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def movies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-movies', params, response_type=response_type, timeout=timeout, headers=headers)

    async def person(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-person', params, response_type=response_type, timeout=timeout, headers=headers)

    async def publication(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-publication', params, response_type=response_type, timeout=timeout, headers=headers)

    async def publication_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-publication-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def season(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-season', params, response_type=response_type, timeout=timeout, headers=headers)

    async def season_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-season-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-series', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemap_urls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-sitemap-urls', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('rottentomatoes-sitemaps', params, response_type=response_type, timeout=timeout, headers=headers)
