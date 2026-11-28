from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelRottentomatoesSitemapIndexResponseDoc = TypedDict('ModelRottentomatoesSitemapIndexResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesSitemapIndexResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesSitemapIndexResponse = TypedDict('ModelRottentomatoesSitemapIndexResponse', {
    'fetched_at': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'sitemaps': NotRequired[list[ModelRottentomatoesSitemap]],
    'source_url': NotRequired[str],
}, total=False)

ModelRottentomatoesSitemap = TypedDict('ModelRottentomatoesSitemap', {
    'family': NotRequired[str],
    'index': NotRequired[int],
    'last_modified': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesSitemapUrlresponseDoc = TypedDict('ModelRottentomatoesSitemapUrlresponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesSitemapUrlresponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesSitemapUrlresponse = TypedDict('ModelRottentomatoesSitemapUrlresponse', {
    'fetched_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'limit': NotRequired[int],
    'name': NotRequired[str],
    'offset': NotRequired[int],
    'public_page_derived': NotRequired[bool],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'urls': NotRequired[list[ModelRottentomatoesSitemapUrl]],
}, total=False)

ModelRottentomatoesSitemapUrl = TypedDict('ModelRottentomatoesSitemapUrl', {
    'last_modified': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesSeriesResponseDoc = TypedDict('ModelRottentomatoesSeriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesSeriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesSeriesResponse = TypedDict('ModelRottentomatoesSeriesResponse', {
    'audience_score': NotRequired[ModelRottentomatoesScore],
    'cast': NotRequired[list[ModelRottentomatoesPerson]],
    'content_rating': NotRequired[str],
    'critics_score': NotRequired[ModelRottentomatoesScore],
    'description': NotRequired[str],
    'directors': NotRequired[list[ModelRottentomatoesPerson]],
    'ems_id': NotRequired[str],
    'end_date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'genres': NotRequired[list[str]],
    'image_url': NotRequired[str],
    'lifecycle': NotRequired[str],
    'media_type': NotRequired[str],
    'number_of_seasons': NotRequired[int],
    'path': NotRequired[str],
    'producers': NotRequired[list[ModelRottentomatoesPerson]],
    'public_page_derived': NotRequired[bool],
    'seasons': NotRequired[list[ModelRottentomatoesTvseason]],
    'source_url': NotRequired[str],
    'start_date': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesTvseason = TypedDict('ModelRottentomatoesTvseason', {
    'name': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesPerson = TypedDict('ModelRottentomatoesPerson', {
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesScore = TypedDict('ModelRottentomatoesScore', {
    'average_rating': NotRequired[str],
    'banded_rating_count': NotRequired[str],
    'certified': NotRequired[bool],
    'liked_count': NotRequired[int],
    'not_liked_count': NotRequired[int],
    'rating_count': NotRequired[int],
    'review_count': NotRequired[int],
    'reviews_page_url': NotRequired[str],
    'score': NotRequired[int],
    'score_percent': NotRequired[str],
    'score_type': NotRequired[str],
    'sentiment': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelRottentomatoesReviewsResponseDoc = TypedDict('ModelRottentomatoesReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesReviewsResponse = TypedDict('ModelRottentomatoesReviewsResponse', {
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'movie': NotRequired[ModelRottentomatoesReviewMovieSummary],
    'page_info': NotRequired[ModelRottentomatoesReviewPageInfo],
    'public_page_derived': NotRequired[bool],
    'render': NotRequired[ModelRottentomatoesReviewsRenderInfo],
    'render_error': NotRequired[str],
    'reviews': NotRequired[list[ModelRottentomatoesMovieReview]],
    'reviews_api_url': NotRequired[str],
    'source_url': NotRequired[str],
    'subject': NotRequired[ModelRottentomatoesReviewsSubject],
    'transport': NotRequired[Literal['feed_api', 'browser_render', 'public_page']],
    'type': NotRequired[str],
}, total=False)

ModelRottentomatoesReviewsSubject = TypedDict('ModelRottentomatoesReviewsSubject', {
    'ems_id': NotRequired[str],
    'kind': NotRequired[Literal['movie', 'season', 'episode', 'critic', 'publication']],
    'media_type': NotRequired[str],
    'path': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesMovieReview = TypedDict('ModelRottentomatoesMovieReview', {
    'created_at': NotRequired[str],
    'critic_url': NotRequired[str],
    'critic_vanity': NotRequired[str],
    'display_name': NotRequired[str],
    'encrypted_critic_id': NotRequired[str],
    'encrypted_publication_id': NotRequired[str],
    'has_profanity': NotRequired[bool],
    'has_spoilers': NotRequired[bool],
    'id': NotRequired[str],
    'language': NotRequired[str],
    'media': NotRequired[ModelRottentomatoesReviewMedia],
    'original_score': NotRequired[str],
    'publication': NotRequired[str],
    'publication_approved': NotRequired[bool],
    'publication_id': NotRequired[str],
    'publication_review_url': NotRequired[str],
    'rating': NotRequired[float],
    'rating_label': NotRequired[str],
    'review': NotRequired[str],
    'scheduled_at': NotRequired[str],
    'score_sentiment': NotRequired[str],
    'status': NotRequired[str],
    'super_reviewer': NotRequired[bool],
    'tomatometer_approved': NotRequired[bool],
    'top_critic': NotRequired[bool],
    'top_publication': NotRequired[bool],
    'top_review': NotRequired[bool],
    'type': NotRequired[str],
    'updated_at': NotRequired[str],
    'verified': NotRequired[bool],
}, total=False)

ModelRottentomatoesReviewMedia = TypedDict('ModelRottentomatoesReviewMedia', {
    'path': NotRequired[str],
    'poster_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesReviewsRenderInfo = TypedDict('ModelRottentomatoesReviewsRenderInfo', {
    'load_more_clicks': NotRequired[int],
    'pages_fetched': NotRequired[int],
    'total_ms': NotRequired[int],
}, total=False)

ModelRottentomatoesReviewPageInfo = TypedDict('ModelRottentomatoesReviewPageInfo', {
    'end_cursor': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'has_previous_page': NotRequired[bool],
    'start_cursor': NotRequired[str],
}, total=False)

ModelRottentomatoesReviewMovieSummary = TypedDict('ModelRottentomatoesReviewMovieSummary', {
    'ems_id': NotRequired[str],
    'media_type': NotRequired[str],
    'path': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesSeasonResponseDoc = TypedDict('ModelRottentomatoesSeasonResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesSeasonResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesSeasonResponse = TypedDict('ModelRottentomatoesSeasonResponse', {
    'audience_score': NotRequired[ModelRottentomatoesScore],
    'cast': NotRequired[list[ModelRottentomatoesPerson]],
    'critics_score': NotRequired[ModelRottentomatoesScore],
    'description': NotRequired[str],
    'directors': NotRequired[list[ModelRottentomatoesPerson]],
    'ems_id': NotRequired[str],
    'episode_count': NotRequired[int],
    'episodes': NotRequired[list[ModelRottentomatoesSeasonEpisode]],
    'fetched_at': NotRequired[str],
    'genres': NotRequired[list[str]],
    'image_url': NotRequired[str],
    'lifecycle': NotRequired[str],
    'media_type': NotRequired[str],
    'parent_series': NotRequired[ModelRottentomatoesSeriesSummary],
    'path': NotRequired[str],
    'producers': NotRequired[list[ModelRottentomatoesPerson]],
    'public_page_derived': NotRequired[bool],
    'release_date': NotRequired[str],
    'season_number': NotRequired[int],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesSeriesSummary = TypedDict('ModelRottentomatoesSeriesSummary', {
    'ems_id': NotRequired[str],
    'path': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesSeasonEpisode = TypedDict('ModelRottentomatoesSeasonEpisode', {
    'air_date': NotRequired[str],
    'description': NotRequired[str],
    'episode_number': NotRequired[str],
    'path': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesSearchResponseDoc = TypedDict('ModelRottentomatoesSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesSearchResponse = TypedDict('ModelRottentomatoesSearchResponse', {
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelRottentomatoesSearchMovie]],
    'source_url': NotRequired[str],
}, total=False)

ModelRottentomatoesSearchMovie = TypedDict('ModelRottentomatoesSearchMovie', {
    'cast': NotRequired[str],
    'certified_fresh': NotRequired[bool],
    'end_year': NotRequired[str],
    'image_url': NotRequired[str],
    'path': NotRequired[str],
    'release_year': NotRequired[str],
    'start_year': NotRequired[str],
    'title': NotRequired[str],
    'tomatometer_score': NotRequired[int],
    'tomatometer_sentiment': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesPublicationReviewsResponseDoc = TypedDict('ModelRottentomatoesPublicationReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesPublicationResponseDoc = TypedDict('ModelRottentomatoesPublicationResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesPublicationResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesPublicationResponse = TypedDict('ModelRottentomatoesPublicationResponse', {
    'fetched_at': NotRequired[str],
    'publication': NotRequired[ModelRottentomatoesPublication],
}, total=False)

ModelRottentomatoesPublication = TypedDict('ModelRottentomatoesPublication', {
    'critic_count': NotRequired[int],
    'critics': NotRequired[list[ModelRottentomatoesPublicationCritic]],
    'editorial_url': NotRequired[str],
    'encrypted_id': NotRequired[str],
    'followers_count': NotRequired[int],
    'image_url': NotRequired[str],
    'is_top_publication': NotRequired[bool],
    'name': NotRequired[str],
    'review_count': NotRequired[int],
    'tomatometer_approved': NotRequired[bool],
}, total=False)

ModelRottentomatoesPublicationCritic = TypedDict('ModelRottentomatoesPublicationCritic', {
    'display_name': NotRequired[str],
    'encrypted_critic_id': NotRequired[str],
    'image_url': NotRequired[str],
    'initials': NotRequired[str],
    'is_top_critic': NotRequired[bool],
    'rotten_tomatoes_url': NotRequired[str],
    'tomatometer_approved': NotRequired[bool],
    'vanity': NotRequired[str],
}, total=False)

ModelRottentomatoesPersonResponseDoc = TypedDict('ModelRottentomatoesPersonResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesPersonResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesPersonResponse = TypedDict('ModelRottentomatoesPersonResponse', {
    'birth_date': NotRequired[str],
    'birthplace': NotRequired[str],
    'description': NotRequired[str],
    'ems_id': NotRequired[str],
    'fetched_at': NotRequired[str],
    'filmography': NotRequired[list[ModelRottentomatoesPersonCredit]],
    'filmography_api_url': NotRequired[str],
    'highest_rated': NotRequired[ModelRottentomatoesPersonRatedTitle],
    'image_url': NotRequired[str],
    'lowest_rated': NotRequired[ModelRottentomatoesPersonRatedTitle],
    'name': NotRequired[str],
    'page_info': NotRequired[ModelRottentomatoesReviewPageInfo],
    'path': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'source_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesPersonRatedTitle = TypedDict('ModelRottentomatoesPersonRatedTitle', {
    'path': NotRequired[str],
    'score': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelRottentomatoesPersonCredit = TypedDict('ModelRottentomatoesPersonCredit', {
    'audience_score': NotRequired[ModelRottentomatoesScore],
    'credits': NotRequired[str],
    'critics_score': NotRequired[ModelRottentomatoesScore],
    'path': NotRequired[str],
    'position': NotRequired[int],
    'poster_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'years_featured': NotRequired[str],
}, total=False)

ModelRottentomatoesMoviesBatchResponseDoc = TypedDict('ModelRottentomatoesMoviesBatchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesBatchMoviesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesBatchMoviesResponse = TypedDict('ModelRottentomatoesBatchMoviesResponse', {
    'fetched_at': NotRequired[str],
    'movies': NotRequired[list[ModelRottentomatoesBatchMovie]],
    'not_found': NotRequired[list[str]],
}, total=False)

ModelRottentomatoesBatchMovie = TypedDict('ModelRottentomatoesBatchMovie', {
    'audience_consensus': NotRequired[str],
    'audience_score': NotRequired[ModelRottentomatoesScore],
    'call_to_action': NotRequired[ModelRottentomatoesMovieCallToAction],
    'critics_consensus': NotRequired[str],
    'critics_score': NotRequired[ModelRottentomatoesScore],
    'description': NotRequired[str],
    'ems_id': NotRequired[str],
    'fandango_id': NotRequired[str],
    'has_audience_all': NotRequired[bool],
    'has_audience_verified': NotRequired[bool],
    'has_critics_all': NotRequired[bool],
    'has_critics_top': NotRequired[bool],
    'image_url': NotRequired[str],
    'lifecycle': NotRequired[ModelRottentomatoesMovieLifecycle],
    'media_type': NotRequired[str],
    'path': NotRequired[str],
    'poster_url': NotRequired[str],
    'production_companies': NotRequired[list[str]],
    'release_date': NotRequired[str],
    'release_year': NotRequired[str],
    'releases': NotRequired[list[ModelRottentomatoesMovieRelease]],
    'rotten_tomatoes_id': NotRequired[str],
    'runtime_minutes': NotRequired[int],
    'scores': NotRequired[ModelRottentomatoesMovieScoreSet],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'where_to_watch': NotRequired[list[ModelRottentomatoesWatchOffer]],
}, total=False)

ModelRottentomatoesWatchOffer = TypedDict('ModelRottentomatoesWatchOffer', {
    'availability_date': NotRequired[str],
    'license': NotRequired[Literal['stream', 'rent', 'purchase', 'buy tickets', 'preorder']],
    'name': NotRequired[str],
    'preorder': NotRequired[bool],
    'price': NotRequired[str],
    'provider_id': NotRequired[str],
    'quality': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesMovieScoreSet = TypedDict('ModelRottentomatoesMovieScoreSet', {
    'audience_all': NotRequired[ModelRottentomatoesScore],
    'audience_verified': NotRequired[ModelRottentomatoesScore],
    'critics_all': NotRequired[ModelRottentomatoesScore],
    'critics_top': NotRequired[ModelRottentomatoesScore],
}, total=False)

ModelRottentomatoesMovieRelease = TypedDict('ModelRottentomatoesMovieRelease', {
    'country': NotRequired[str],
    'date': NotRequired[str],
    'distributors': NotRequired[list[str]],
    'type': NotRequired[str],
}, total=False)

ModelRottentomatoesMovieLifecycle = TypedDict('ModelRottentomatoesMovieLifecycle', {
    'date': NotRequired[str],
    'lifecycle': NotRequired[str],
}, total=False)

ModelRottentomatoesMovieCallToAction = TypedDict('ModelRottentomatoesMovieCallToAction', {
    'button_text': NotRequired[str],
    'lifecycle_date': NotRequired[str],
    'name': NotRequired[str],
    'window_text': NotRequired[str],
}, total=False)

ModelRottentomatoesMovieVideosResponseDoc = TypedDict('ModelRottentomatoesMovieVideosResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesMovieVideosResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesMovieVideosResponse = TypedDict('ModelRottentomatoesMovieVideosResponse', {
    'fetched_at': NotRequired[str],
    'movie': NotRequired[ModelRottentomatoesReviewMovieSummary],
    'source_url': NotRequired[str],
    'videos': NotRequired[list[ModelRottentomatoesMovieVideo]],
    'videos_api_url': NotRequired[str],
}, total=False)

ModelRottentomatoesMovieVideo = TypedDict('ModelRottentomatoesMovieVideo', {
    'description': NotRequired[str],
    'duration': NotRequired[str],
    'duration_seconds': NotRequired[str],
    'image_url': NotRequired[str],
    'is_default': NotRequired[bool],
    'is_red_band': NotRequired[bool],
    'media_id': NotRequired[str],
    'mpx_id': NotRequired[str],
    'playable_file_url': NotRequired[str],
    'public_id': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'video_page_url': NotRequired[str],
    'video_type': NotRequired[str],
}, total=False)

ModelRottentomatoesMovieResponseDoc = TypedDict('ModelRottentomatoesMovieResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesMovieResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesMovieResponse = TypedDict('ModelRottentomatoesMovieResponse', {
    'audience_reviews': NotRequired[list[ModelRottentomatoesReview]],
    'audience_score': NotRequired[ModelRottentomatoesScore],
    'cast': NotRequired[list[ModelRottentomatoesPerson]],
    'content_rating': NotRequired[str],
    'critics_score': NotRequired[ModelRottentomatoesScore],
    'description': NotRequired[str],
    'directors': NotRequired[list[ModelRottentomatoesPerson]],
    'ems_id': NotRequired[str],
    'fetched_at': NotRequired[str],
    'genres': NotRequired[list[str]],
    'image_url': NotRequired[str],
    'media_type': NotRequired[str],
    'path': NotRequired[str],
    'producers': NotRequired[list[ModelRottentomatoesPerson]],
    'public_page_derived': NotRequired[bool],
    'release_date': NotRequired[str],
    'reviews_url': NotRequired[str],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesReview = TypedDict('ModelRottentomatoesReview', {
    'display_date': NotRequired[str],
    'display_name': NotRequired[str],
    'fandango_review': NotRequired[bool],
    'rating': NotRequired[float],
    'rating_id': NotRequired[str],
    'rating_range': NotRequired[str],
    'review': NotRequired[str],
    'verified': NotRequired[bool],
}, total=False)

ModelRottentomatoesEpisodeResponseDoc = TypedDict('ModelRottentomatoesEpisodeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesEpisodeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesEpisodeResponse = TypedDict('ModelRottentomatoesEpisodeResponse', {
    'air_date': NotRequired[str],
    'audience_score': NotRequired[ModelRottentomatoesScore],
    'cast': NotRequired[list[ModelRottentomatoesPerson]],
    'critics_score': NotRequired[ModelRottentomatoesScore],
    'description': NotRequired[str],
    'directors': NotRequired[list[ModelRottentomatoesPerson]],
    'ems_id': NotRequired[str],
    'episode_number': NotRequired[int],
    'fetched_at': NotRequired[str],
    'genres': NotRequired[list[str]],
    'image_url': NotRequired[str],
    'lifecycle': NotRequired[str],
    'media_type': NotRequired[str],
    'parent_season': NotRequired[ModelRottentomatoesSeasonSummary],
    'parent_series': NotRequired[ModelRottentomatoesSeriesSummary],
    'path': NotRequired[str],
    'producers': NotRequired[list[ModelRottentomatoesPerson]],
    'public_page_derived': NotRequired[bool],
    'season_number': NotRequired[int],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'video': NotRequired[ModelRottentomatoesEpisodeVideo],
}, total=False)

ModelRottentomatoesEpisodeVideo = TypedDict('ModelRottentomatoesEpisodeVideo', {
    'description': NotRequired[str],
    'duration': NotRequired[str],
    'thumbnail': NotRequired[str],
    'title': NotRequired[str],
    'upload_date': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesSeasonSummary = TypedDict('ModelRottentomatoesSeasonSummary', {
    'ems_id': NotRequired[str],
    'path': NotRequired[str],
    'season_number': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialContentTypesResponseDoc = TypedDict('ModelRottentomatoesEditorialContentTypesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesEditorialContentTypesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialContentTypesResponse = TypedDict('ModelRottentomatoesEditorialContentTypesResponse', {
    'public_page_derived': NotRequired[bool],
    'source_url': NotRequired[str],
    'types': NotRequired[list[ModelRottentomatoesEditorialContentType]],
    'verified_at': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialContentType = TypedDict('ModelRottentomatoesEditorialContentType', {
    'label': NotRequired[str],
    'value': NotRequired[Literal['article', 'guide', 'gallery', 'hub-subpage', 'non-rt-publication', 'rt-hub', 'how-to', 'otg-article', 'prev', 'rt_poll', 'pages']],
}, total=False)

ModelRottentomatoesEditorialTermsResponseDoc = TypedDict('ModelRottentomatoesEditorialTermsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesEditorialTermsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialTermsResponse = TypedDict('ModelRottentomatoesEditorialTermsResponse', {
    'fetched_at': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelRottentomatoesEditorialTerm]],
    'search': NotRequired[str],
    'source_url': NotRequired[str],
    'taxonomy': NotRequired[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelRottentomatoesEditorialTerm = TypedDict('ModelRottentomatoesEditorialTerm', {
    'count': NotRequired[int],
    'description': NotRequired[str],
    'id': NotRequired[int],
    'link': NotRequired[str],
    'name': NotRequired[str],
    'parent': NotRequired[int],
    'slug': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialTaxonomiesResponseDoc = TypedDict('ModelRottentomatoesEditorialTaxonomiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesEditorialTaxonomiesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialTaxonomiesResponse = TypedDict('ModelRottentomatoesEditorialTaxonomiesResponse', {
    'public_page_derived': NotRequired[bool],
    'source_url': NotRequired[str],
    'taxonomies': NotRequired[list[ModelRottentomatoesEditorialTaxonomy]],
    'verified_at': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialTaxonomy = TypedDict('ModelRottentomatoesEditorialTaxonomy', {
    'hierarchical': NotRequired[bool],
    'label': NotRequired[str],
    'types': NotRequired[list[str]],
    'value': NotRequired[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
}, total=False)

ModelRottentomatoesEditorialSectionResponseDoc = TypedDict('ModelRottentomatoesEditorialSectionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesEditorialSectionResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialSectionResponse = TypedDict('ModelRottentomatoesEditorialSectionResponse', {
    'fetched_at': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'page': NotRequired[int],
    'path': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelRottentomatoesEditorialSectionItem]],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'total_pages': NotRequired[int],
}, total=False)

ModelRottentomatoesEditorialSectionItem = TypedDict('ModelRottentomatoesEditorialSectionItem', {
    'image_url': NotRequired[str],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialSearchResponseDoc = TypedDict('ModelRottentomatoesEditorialSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesEditorialSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialSearchResponse = TypedDict('ModelRottentomatoesEditorialSearchResponse', {
    'fetched_at': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'public_page_derived': NotRequired[bool],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelRottentomatoesEditorialSearchResult]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelRottentomatoesEditorialSearchResult = TypedDict('ModelRottentomatoesEditorialSearchResult', {
    'id': NotRequired[int],
    'subtype': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialDetailResponseDoc = TypedDict('ModelRottentomatoesEditorialDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesEditorialDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialDetailResponse = TypedDict('ModelRottentomatoesEditorialDetailResponse', {
    'body_html': NotRequired[str],
    'fetched_at': NotRequired[str],
    'headings': NotRequired[list[str]],
    'image_url': NotRequired[str],
    'images': NotRequired[list[str]],
    'links': NotRequired[list[ModelRottentomatoesEditorialDetailLink]],
    'modified_at': NotRequired[str],
    'paragraphs': NotRequired[list[str]],
    'path': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'published_at': NotRequired[str],
    'source_url': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[Literal['article', 'gallery', 'guide', 'otg-article', 'prev']],
    'video_urls': NotRequired[list[str]],
}, total=False)

ModelRottentomatoesEditorialDetailLink = TypedDict('ModelRottentomatoesEditorialDetailLink', {
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialContentResponseDoc = TypedDict('ModelRottentomatoesEditorialContentResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesEditorialContentResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesEditorialContentResponse = TypedDict('ModelRottentomatoesEditorialContentResponse', {
    'fetched_at': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'limit': NotRequired[int],
    'operator': NotRequired[Literal['AND', 'OR']],
    'page': NotRequired[int],
    'public_page_derived': NotRequired[bool],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelRottentomatoesEditorialContentItem]],
    'source_url': NotRequired[str],
    'taxonomy': NotRequired[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'term_ids': NotRequired[list[int]],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
    'type': NotRequired[Literal['article', 'guide', 'gallery', 'hub-subpage', 'non-rt-publication', 'rt-hub', 'how-to', 'otg-article', 'prev', 'rt_poll', 'pages']],
}, total=False)

ModelRottentomatoesEditorialContentItem = TypedDict('ModelRottentomatoesEditorialContentItem', {
    'author_id': NotRequired[int],
    'excerpt': NotRequired[str],
    'featured_media_id': NotRequired[int],
    'id': NotRequired[int],
    'modified_at': NotRequired[str],
    'published_at': NotRequired[str],
    'term_ids': NotRequired[list[int]],
    'title': NotRequired[str],
    'type': NotRequired[Literal['article', 'guide', 'gallery', 'hub-subpage', 'non-rt-publication', 'rt-hub', 'how-to', 'otg-article', 'prev', 'rt_poll', 'page']],
    'url': NotRequired[str],
}, total=False)

ModelRottentomatoesCriticsAuthorsResponseDoc = TypedDict('ModelRottentomatoesCriticsAuthorsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesCriticsAuthorsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesCriticsAuthorsResponse = TypedDict('ModelRottentomatoesCriticsAuthorsResponse', {
    'after': NotRequired[str],
    'authors': NotRequired[list[ModelRottentomatoesCriticAuthor]],
    'before': NotRequired[str],
    'fetched_at': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'has_previous_page': NotRequired[bool],
    'inactive': NotRequired[bool],
    'letter': NotRequired[str],
    'limit': NotRequired[int],
    'next_cursor': NotRequired[str],
    'previous_cursor': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'search': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelRottentomatoesCriticAuthor = TypedDict('ModelRottentomatoesCriticAuthor', {
    'badges': NotRequired[list[str]],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'publication_label': NotRequired[str],
    'publications': NotRequired[list[ModelRottentomatoesCriticAuthorPublication]],
}, total=False)

ModelRottentomatoesCriticAuthorPublication = TypedDict('ModelRottentomatoesCriticAuthorPublication', {
    'editorial_url': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
}, total=False)

ModelRottentomatoesCriticPublicationsResponseDoc = TypedDict('ModelRottentomatoesCriticPublicationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesCriticPublicationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesCriticPublicationsResponse = TypedDict('ModelRottentomatoesCriticPublicationsResponse', {
    'critic': NotRequired[ModelRottentomatoesReviewsSubject],
    'fetched_at': NotRequired[str],
    'page_info': NotRequired[ModelRottentomatoesReviewPageInfo],
    'publications': NotRequired[list[ModelRottentomatoesCriticPublication]],
    'source_url': NotRequired[str],
}, total=False)

ModelRottentomatoesCriticPublication = TypedDict('ModelRottentomatoesCriticPublication', {
    'editorial_url': NotRequired[str],
    'encrypted_publication_id': NotRequired[str],
    'image_url': NotRequired[str],
    'is_top_publication': NotRequired[bool],
    'name': NotRequired[str],
    'publication_id': NotRequired[str],
    'tomatometer_approved': NotRequired[bool],
}, total=False)

ModelRottentomatoesCriticResponseDoc = TypedDict('ModelRottentomatoesCriticResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesCriticResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesCriticResponse = TypedDict('ModelRottentomatoesCriticResponse', {
    'biography': NotRequired[str],
    'critics_groups': NotRequired[list[str]],
    'display_name': NotRequired[str],
    'encrypted_critic_id': NotRequired[str],
    'fetched_at': NotRequired[str],
    'followers_count': NotRequired[int],
    'following_count': NotRequired[int],
    'initials': NotRequired[str],
    'is_top_critic': NotRequired[bool],
    'path': NotRequired[str],
    'publication_count': NotRequired[int],
    'publications': NotRequired[list[ModelRottentomatoesCriticPublication]],
    'recent_reviews': NotRequired[list[ModelRottentomatoesMovieReview]],
    'review_count': NotRequired[int],
    'source_url': NotRequired[str],
    'tomatometer_approved': NotRequired[bool],
    'url': NotRequired[str],
    'vanity': NotRequired[str],
    'website_url': NotRequired[str],
}, total=False)

ModelRottentomatoesBrowseResponseDoc = TypedDict('ModelRottentomatoesBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesBrowseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesBrowseResponse = TypedDict('ModelRottentomatoesBrowseResponse', {
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelRottentomatoesBrowseItem]],
    'limit': NotRequired[int],
    'list': NotRequired[str],
    'page_info': NotRequired[ModelRottentomatoesReviewPageInfo],
    'public_page_derived': NotRequired[bool],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelRottentomatoesBrowseItem = TypedDict('ModelRottentomatoesBrowseItem', {
    'critics_review_count': NotRequired[int],
    'date_created': NotRequired[str],
    'image_url': NotRequired[str],
    'media_type': NotRequired[str],
    'path': NotRequired[str],
    'position': NotRequired[int],
    'title': NotRequired[str],
    'tomatometer_score': NotRequired[int],
    'url': NotRequired[str],
    'video': NotRequired[ModelRottentomatoesEpisodeVideo],
}, total=False)

ModelRottentomatoesBrowseFiltersResponseDoc = TypedDict('ModelRottentomatoesBrowseFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRottentomatoesBrowseFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRottentomatoesBrowseFiltersResponse = TypedDict('ModelRottentomatoesBrowseFiltersResponse', {
    'fetched_at': NotRequired[str],
    'filters': NotRequired[list[ModelRottentomatoesBrowseFilter]],
    'list': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'source_url': NotRequired[str],
}, total=False)

ModelRottentomatoesBrowseFilter = TypedDict('ModelRottentomatoesBrowseFilter', {
    'key': NotRequired[str],
    'label': NotRequired[str],
    'values': NotRequired[list[ModelRottentomatoesBrowseFilterValue]],
}, total=False)

ModelRottentomatoesBrowseFilterValue = TypedDict('ModelRottentomatoesBrowseFilterValue', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

RottentomatoesBrowseFiltersResponse = ModelRottentomatoesBrowseFiltersResponseDoc
RottentomatoesBrowseFiltersParams = TypedDict('RottentomatoesBrowseFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'list': NotRequired[Literal['movies_in_theaters', 'movies_at_home', 'movies_coming_soon', 'tv_series_browse']],
}, total=False)

RottentomatoesBrowseMoviesResponse = ModelRottentomatoesBrowseResponseDoc
RottentomatoesBrowseMoviesParams = TypedDict('RottentomatoesBrowseMoviesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'list': NotRequired[Literal['movies_in_theaters', 'movies_at_home', 'movies_coming_soon']],
    'sort': NotRequired[Literal['popular', 'newest', 'top_box_office', 'a_z', 'critic_highest', 'critic_lowest', 'audience_highest', 'audience_lowest']],
    'genres': NotRequired[Literal['action', 'adventure', 'animation', 'anime', 'biography', 'comedy', 'crime', 'documentary', 'drama', 'entertainment', 'faith_and_spirituality', 'fantasy', 'game_show', 'lgbtq', 'health_and_wellness', 'history', 'holiday', 'horror', 'house_and_garden', 'kids_and_family', 'music', 'musical', 'mystery_and_thriller', 'nature', 'news', 'reality', 'romance', 'sci_fi', 'short', 'soap', 'special_interest', 'sports', 'stand_up', 'talk_show', 'travel', 'variety', 'war', 'western']],
    'ratings': NotRequired[Literal['g', 'pg', 'pg_13', 'r', 'nc_17', 'nr', 'ur']],
    'audience': NotRequired[Literal['verified_hot', 'upright', 'spilled']],
    'critics': NotRequired[Literal['certified_fresh', 'fresh', 'rotten']],
    'affiliates': NotRequired[Literal['theaters', 'fandango', 'apple-tv-plus', 'netflix', 'prime-video', 'disney-plus', 'max', 'peacock', 'hulu', 'paramount-plus', 'amc-plus', 'acorn-tv', 'apple-tv']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesBrowseTvResponse = ModelRottentomatoesBrowseResponseDoc
RottentomatoesBrowseTvParams = TypedDict('RottentomatoesBrowseTvParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'list': NotRequired[Literal['tv_series_browse']],
    'sort': NotRequired[Literal['popular', 'newest', 'a_z', 'critic_highest', 'critic_lowest', 'audience_highest', 'audience_lowest']],
    'genres': NotRequired[Literal['action', 'adventure', 'animation', 'anime', 'biography', 'comedy', 'crime', 'documentary', 'drama', 'entertainment', 'faith_and_spirituality', 'fantasy', 'game_show', 'lgbtq', 'health_and_wellness', 'history', 'holiday', 'horror', 'house_and_garden', 'kids_and_family', 'music', 'musical', 'mystery_and_thriller', 'nature', 'news', 'reality', 'romance', 'sci_fi', 'short', 'soap', 'special_interest', 'sports', 'stand_up', 'talk_show', 'travel', 'variety', 'war', 'western']],
    'ratings': NotRequired[Literal['tvy', 'tvy7', 'tvg', 'tvpg', 'tv14', 'tvma']],
    'audience': NotRequired[Literal['upright', 'spilled']],
    'critics': NotRequired[Literal['fresh', 'rotten']],
    'affiliates': NotRequired[Literal['theaters', 'fandango', 'apple-tv-plus', 'netflix', 'prime-video', 'disney-plus', 'max', 'peacock', 'hulu', 'paramount-plus', 'amc-plus', 'acorn-tv', 'apple-tv']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesCriticResponse = ModelRottentomatoesCriticResponseDoc
RottentomatoesCriticParams = TypedDict('RottentomatoesCriticParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesCriticPublicationsResponse = ModelRottentomatoesCriticPublicationsResponseDoc
RottentomatoesCriticPublicationsParams = TypedDict('RottentomatoesCriticPublicationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesCriticReviewsResponse = ModelRottentomatoesReviewsResponseDoc
RottentomatoesCriticReviewsParams = TypedDict('RottentomatoesCriticReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesCriticsAuthorsResponse = ModelRottentomatoesCriticsAuthorsResponseDoc
RottentomatoesCriticsAuthorsParams = TypedDict('RottentomatoesCriticsAuthorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'letter': NotRequired[Literal['#', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']],
    'search': NotRequired[str],
    'inactive': NotRequired[bool],
    'after': NotRequired[str],
    'before': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesEditorialContentResponse = ModelRottentomatoesEditorialContentResponseDoc
RottentomatoesEditorialContentParams = TypedDict('RottentomatoesEditorialContentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['article', 'guide', 'gallery', 'hub-subpage', 'non-rt-publication', 'rt-hub', 'how-to', 'otg-article', 'prev', 'rt_poll', 'pages']],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'taxonomy': NotRequired[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'term_ids': NotRequired[str],
    'operator': NotRequired[Literal['AND', 'OR']],
    'include_children': NotRequired[bool],
}, total=False)

RottentomatoesEditorialDetailResponse = ModelRottentomatoesEditorialDetailResponseDoc
RottentomatoesEditorialDetailParams = TypedDict('RottentomatoesEditorialDetailParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

RottentomatoesEditorialSearchResponse = ModelRottentomatoesEditorialSearchResponseDoc
RottentomatoesEditorialSearchParams = TypedDict('RottentomatoesEditorialSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesEditorialSectionResponse = ModelRottentomatoesEditorialSectionResponseDoc
RottentomatoesEditorialSectionParams = TypedDict('RottentomatoesEditorialSectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

RottentomatoesEditorialTaxonomiesResponse = ModelRottentomatoesEditorialTaxonomiesResponseDoc
RottentomatoesEditorialTaxonomiesParams = TypedDict('RottentomatoesEditorialTaxonomiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

RottentomatoesEditorialTermsResponse = ModelRottentomatoesEditorialTermsResponseDoc
RottentomatoesEditorialTermsParams = TypedDict('RottentomatoesEditorialTermsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'taxonomy': Required[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'search': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'hide_empty': NotRequired[bool],
    'order': NotRequired[Literal['asc', 'desc']],
    'orderby': NotRequired[Literal['id', 'include', 'name', 'slug', 'include_slugs', 'term_group', 'description', 'count']],
    'include': NotRequired[str],
    'exclude': NotRequired[str],
    'slug': NotRequired[str],
    'post': NotRequired[int],
    'offset': NotRequired[int],
    'parent': NotRequired[int],
}, total=False)

RottentomatoesEditorialTypesResponse = ModelRottentomatoesEditorialContentTypesResponseDoc
RottentomatoesEditorialTypesParams = TypedDict('RottentomatoesEditorialTypesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

RottentomatoesEpisodeResponse = ModelRottentomatoesEpisodeResponseDoc
RottentomatoesEpisodeParams = TypedDict('RottentomatoesEpisodeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesEpisodeReviewsResponse = ModelRottentomatoesReviewsResponseDoc
RottentomatoesEpisodeReviewsParams = TypedDict('RottentomatoesEpisodeReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesMovieResponse = ModelRottentomatoesMovieResponseDoc
RottentomatoesMovieParams = TypedDict('RottentomatoesMovieParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesMovieReviewsResponse = ModelRottentomatoesReviewsResponseDoc
RottentomatoesMovieReviewsParams = TypedDict('RottentomatoesMovieReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience', 'verified-audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesMovieVideosResponse = ModelRottentomatoesMovieVideosResponseDoc
RottentomatoesMovieVideosParams = TypedDict('RottentomatoesMovieVideosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesMoviesResponse = ModelRottentomatoesMoviesBatchResponseDoc
RottentomatoesMoviesParams = TypedDict('RottentomatoesMoviesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ids': NotRequired[str],
    'paths': NotRequired[str],
}, total=False)

RottentomatoesPersonResponse = ModelRottentomatoesPersonResponseDoc
RottentomatoesPersonParams = TypedDict('RottentomatoesPersonParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'media_type': NotRequired[Literal['movie', 'tv']],
    'sort': NotRequired[Literal['newest', 'oldest', 'audience_highest', 'audience_lowest', 'critic_highest', 'critic_lowest']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesPublicationResponse = ModelRottentomatoesPublicationResponseDoc
RottentomatoesPublicationParams = TypedDict('RottentomatoesPublicationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

RottentomatoesPublicationReviewsResponse = ModelRottentomatoesPublicationReviewsResponseDoc
RottentomatoesPublicationReviewsParams = TypedDict('RottentomatoesPublicationReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesSearchResponse = ModelRottentomatoesSearchResponseDoc
RottentomatoesSearchParams = TypedDict('RottentomatoesSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesSeasonResponse = ModelRottentomatoesSeasonResponseDoc
RottentomatoesSeasonParams = TypedDict('RottentomatoesSeasonParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesSeasonReviewsResponse = ModelRottentomatoesReviewsResponseDoc
RottentomatoesSeasonReviewsParams = TypedDict('RottentomatoesSeasonReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesSeriesResponse = ModelRottentomatoesSeriesResponseDoc
RottentomatoesSeriesParams = TypedDict('RottentomatoesSeriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesSitemapUrlsResponse = ModelRottentomatoesSitemapUrlresponseDoc
RottentomatoesSitemapUrlsParams = TypedDict('RottentomatoesSitemapUrlsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'name': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesSitemapsResponse = ModelRottentomatoesSitemapIndexResponseDoc
RottentomatoesSitemapsParams = TypedDict('RottentomatoesSitemapsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class RottentomatoesGroup:
    @overload
    def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersTextResponseParams]) -> str: ...
    @overload
    def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersDefaultParams]) -> RottentomatoesBrowseFiltersResponse: ...
    @overload
    def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesStreamParams]) -> BinaryIO: ...
    @overload
    def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesTextResponseParams]) -> str: ...
    @overload
    def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesDefaultParams]) -> RottentomatoesBrowseMoviesResponse: ...
    @overload
    def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvStreamParams]) -> BinaryIO: ...
    @overload
    def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvTextResponseParams]) -> str: ...
    @overload
    def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvDefaultParams]) -> RottentomatoesBrowseTvResponse: ...
    @overload
    def critic(self, **params: Unpack[RottentomatoesCriticStreamParams]) -> BinaryIO: ...
    @overload
    def critic(self, **params: Unpack[RottentomatoesCriticTextResponseParams]) -> str: ...
    @overload
    def critic(self, **params: Unpack[RottentomatoesCriticDefaultParams]) -> RottentomatoesCriticResponse: ...
    @overload
    def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsStreamParams]) -> BinaryIO: ...
    @overload
    def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsTextResponseParams]) -> str: ...
    @overload
    def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsDefaultParams]) -> RottentomatoesCriticPublicationsResponse: ...
    @overload
    def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsTextResponseParams]) -> str: ...
    @overload
    def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsDefaultParams]) -> RottentomatoesCriticReviewsResponse: ...
    @overload
    def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsStreamParams]) -> BinaryIO: ...
    @overload
    def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsTextResponseParams]) -> str: ...
    @overload
    def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsDefaultParams]) -> RottentomatoesCriticsAuthorsResponse: ...
    @overload
    def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentTextResponseParams]) -> str: ...
    @overload
    def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentDefaultParams]) -> RottentomatoesEditorialContentResponse: ...
    @overload
    def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailTextResponseParams]) -> str: ...
    @overload
    def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailDefaultParams]) -> RottentomatoesEditorialDetailResponse: ...
    @overload
    def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchTextResponseParams]) -> str: ...
    @overload
    def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchDefaultParams]) -> RottentomatoesEditorialSearchResponse: ...
    @overload
    def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionTextResponseParams]) -> str: ...
    @overload
    def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionDefaultParams]) -> RottentomatoesEditorialSectionResponse: ...
    @overload
    def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesTextResponseParams]) -> str: ...
    @overload
    def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesDefaultParams]) -> RottentomatoesEditorialTaxonomiesResponse: ...
    @overload
    def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsTextResponseParams]) -> str: ...
    @overload
    def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsDefaultParams]) -> RottentomatoesEditorialTermsResponse: ...
    @overload
    def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesTextResponseParams]) -> str: ...
    @overload
    def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesDefaultParams]) -> RottentomatoesEditorialTypesResponse: ...
    @overload
    def episode(self, **params: Unpack[RottentomatoesEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    def episode(self, **params: Unpack[RottentomatoesEpisodeTextResponseParams]) -> str: ...
    @overload
    def episode(self, **params: Unpack[RottentomatoesEpisodeDefaultParams]) -> RottentomatoesEpisodeResponse: ...
    @overload
    def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsTextResponseParams]) -> str: ...
    @overload
    def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsDefaultParams]) -> RottentomatoesEpisodeReviewsResponse: ...
    @overload
    def movie(self, **params: Unpack[RottentomatoesMovieStreamParams]) -> BinaryIO: ...
    @overload
    def movie(self, **params: Unpack[RottentomatoesMovieTextResponseParams]) -> str: ...
    @overload
    def movie(self, **params: Unpack[RottentomatoesMovieDefaultParams]) -> RottentomatoesMovieResponse: ...
    @overload
    def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsTextResponseParams]) -> str: ...
    @overload
    def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsDefaultParams]) -> RottentomatoesMovieReviewsResponse: ...
    @overload
    def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosStreamParams]) -> BinaryIO: ...
    @overload
    def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosTextResponseParams]) -> str: ...
    @overload
    def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosDefaultParams]) -> RottentomatoesMovieVideosResponse: ...
    @overload
    def movies(self, **params: Unpack[RottentomatoesMoviesStreamParams]) -> BinaryIO: ...
    @overload
    def movies(self, **params: Unpack[RottentomatoesMoviesTextResponseParams]) -> str: ...
    @overload
    def movies(self, **params: Unpack[RottentomatoesMoviesDefaultParams]) -> RottentomatoesMoviesResponse: ...
    @overload
    def person(self, **params: Unpack[RottentomatoesPersonStreamParams]) -> BinaryIO: ...
    @overload
    def person(self, **params: Unpack[RottentomatoesPersonTextResponseParams]) -> str: ...
    @overload
    def person(self, **params: Unpack[RottentomatoesPersonDefaultParams]) -> RottentomatoesPersonResponse: ...
    @overload
    def publication(self, **params: Unpack[RottentomatoesPublicationStreamParams]) -> BinaryIO: ...
    @overload
    def publication(self, **params: Unpack[RottentomatoesPublicationTextResponseParams]) -> str: ...
    @overload
    def publication(self, **params: Unpack[RottentomatoesPublicationDefaultParams]) -> RottentomatoesPublicationResponse: ...
    @overload
    def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsTextResponseParams]) -> str: ...
    @overload
    def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsDefaultParams]) -> RottentomatoesPublicationReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[RottentomatoesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[RottentomatoesSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[RottentomatoesSearchDefaultParams]) -> RottentomatoesSearchResponse: ...
    @overload
    def season(self, **params: Unpack[RottentomatoesSeasonStreamParams]) -> BinaryIO: ...
    @overload
    def season(self, **params: Unpack[RottentomatoesSeasonTextResponseParams]) -> str: ...
    @overload
    def season(self, **params: Unpack[RottentomatoesSeasonDefaultParams]) -> RottentomatoesSeasonResponse: ...
    @overload
    def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsTextResponseParams]) -> str: ...
    @overload
    def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsDefaultParams]) -> RottentomatoesSeasonReviewsResponse: ...
    @overload
    def series(self, **params: Unpack[RottentomatoesSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[RottentomatoesSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[RottentomatoesSeriesDefaultParams]) -> RottentomatoesSeriesResponse: ...
    @overload
    def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsDefaultParams]) -> RottentomatoesSitemapUrlsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[RottentomatoesSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[RottentomatoesSitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[RottentomatoesSitemapsDefaultParams]) -> RottentomatoesSitemapsResponse: ...

OperationId = Literal[
    'rottentomatoes-browse-filters',
    'rottentomatoes-browse-movies',
    'rottentomatoes-browse-tv',
    'rottentomatoes-critic',
    'rottentomatoes-critic-publications',
    'rottentomatoes-critic-reviews',
    'rottentomatoes-critics-authors',
    'rottentomatoes-editorial-content',
    'rottentomatoes-editorial-detail',
    'rottentomatoes-editorial-search',
    'rottentomatoes-editorial-section',
    'rottentomatoes-editorial-taxonomies',
    'rottentomatoes-editorial-terms',
    'rottentomatoes-editorial-types',
    'rottentomatoes-episode',
    'rottentomatoes-episode-reviews',
    'rottentomatoes-movie',
    'rottentomatoes-movie-reviews',
    'rottentomatoes-movie-videos',
    'rottentomatoes-movies',
    'rottentomatoes-person',
    'rottentomatoes-publication',
    'rottentomatoes-publication-reviews',
    'rottentomatoes-search',
    'rottentomatoes-season',
    'rottentomatoes-season-reviews',
    'rottentomatoes-series',
    'rottentomatoes-sitemap-urls',
    'rottentomatoes-sitemaps',
]

class CrawloraClient:
    rottentomatoes: RottentomatoesGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-browse-filters'],
        params: RottentomatoesBrowseFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesBrowseFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-browse-movies'],
        params: RottentomatoesBrowseMoviesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesBrowseMoviesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-browse-tv'],
        params: RottentomatoesBrowseTvParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesBrowseTvResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-critic'],
        params: RottentomatoesCriticParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesCriticResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-critic-publications'],
        params: RottentomatoesCriticPublicationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesCriticPublicationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-critic-reviews'],
        params: RottentomatoesCriticReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesCriticReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-critics-authors'],
        params: RottentomatoesCriticsAuthorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesCriticsAuthorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-editorial-content'],
        params: RottentomatoesEditorialContentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialContentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-editorial-detail'],
        params: RottentomatoesEditorialDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialDetailResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-editorial-search'],
        params: RottentomatoesEditorialSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-editorial-section'],
        params: RottentomatoesEditorialSectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialSectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-editorial-taxonomies'],
        params: RottentomatoesEditorialTaxonomiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialTaxonomiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-editorial-terms'],
        params: RottentomatoesEditorialTermsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialTermsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-editorial-types'],
        params: RottentomatoesEditorialTypesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialTypesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-episode'],
        params: RottentomatoesEpisodeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEpisodeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-episode-reviews'],
        params: RottentomatoesEpisodeReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEpisodeReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-movie'],
        params: RottentomatoesMovieParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesMovieResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-movie-reviews'],
        params: RottentomatoesMovieReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesMovieReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-movie-videos'],
        params: RottentomatoesMovieVideosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesMovieVideosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-movies'],
        params: RottentomatoesMoviesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesMoviesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-person'],
        params: RottentomatoesPersonParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesPersonResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-publication'],
        params: RottentomatoesPublicationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesPublicationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-publication-reviews'],
        params: RottentomatoesPublicationReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesPublicationReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-search'],
        params: RottentomatoesSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-season'],
        params: RottentomatoesSeasonParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSeasonResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-season-reviews'],
        params: RottentomatoesSeasonReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSeasonReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-series'],
        params: RottentomatoesSeriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSeriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-sitemap-urls'],
        params: RottentomatoesSitemapUrlsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSitemapUrlsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['rottentomatoes-sitemaps'],
        params: RottentomatoesSitemapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSitemapsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-browse-filters'],
        params: RottentomatoesBrowseFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesBrowseFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-browse-movies'],
        params: RottentomatoesBrowseMoviesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesBrowseMoviesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-browse-tv'],
        params: RottentomatoesBrowseTvParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesBrowseTvResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-critic'],
        params: RottentomatoesCriticParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesCriticResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-critic-publications'],
        params: RottentomatoesCriticPublicationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesCriticPublicationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-critic-reviews'],
        params: RottentomatoesCriticReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesCriticReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-critics-authors'],
        params: RottentomatoesCriticsAuthorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesCriticsAuthorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-editorial-content'],
        params: RottentomatoesEditorialContentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialContentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-editorial-detail'],
        params: RottentomatoesEditorialDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialDetailResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-editorial-search'],
        params: RottentomatoesEditorialSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-editorial-section'],
        params: RottentomatoesEditorialSectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialSectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-editorial-taxonomies'],
        params: RottentomatoesEditorialTaxonomiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialTaxonomiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-editorial-terms'],
        params: RottentomatoesEditorialTermsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialTermsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-editorial-types'],
        params: RottentomatoesEditorialTypesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEditorialTypesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-episode'],
        params: RottentomatoesEpisodeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEpisodeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-episode-reviews'],
        params: RottentomatoesEpisodeReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesEpisodeReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-movie'],
        params: RottentomatoesMovieParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesMovieResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-movie-reviews'],
        params: RottentomatoesMovieReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesMovieReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-movie-videos'],
        params: RottentomatoesMovieVideosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesMovieVideosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-movies'],
        params: RottentomatoesMoviesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesMoviesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-person'],
        params: RottentomatoesPersonParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesPersonResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-publication'],
        params: RottentomatoesPublicationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesPublicationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-publication-reviews'],
        params: RottentomatoesPublicationReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesPublicationReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-search'],
        params: RottentomatoesSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-season'],
        params: RottentomatoesSeasonParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSeasonResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-season-reviews'],
        params: RottentomatoesSeasonReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSeasonReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-series'],
        params: RottentomatoesSeriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSeriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-sitemap-urls'],
        params: RottentomatoesSitemapUrlsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSitemapUrlsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['rottentomatoes-sitemaps'],
        params: RottentomatoesSitemapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> RottentomatoesSitemapsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class RottenTomatoesClient(CrawloraClient):
    def __enter__(self) -> RottenTomatoesClient: ...
    @overload
    def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersTextResponseParams]) -> str: ...
    @overload
    def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersDefaultParams]) -> RottentomatoesBrowseFiltersResponse: ...
    @overload
    def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesStreamParams]) -> BinaryIO: ...
    @overload
    def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesTextResponseParams]) -> str: ...
    @overload
    def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesDefaultParams]) -> RottentomatoesBrowseMoviesResponse: ...
    @overload
    def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvStreamParams]) -> BinaryIO: ...
    @overload
    def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvTextResponseParams]) -> str: ...
    @overload
    def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvDefaultParams]) -> RottentomatoesBrowseTvResponse: ...
    @overload
    def critic(self, **params: Unpack[RottentomatoesCriticStreamParams]) -> BinaryIO: ...
    @overload
    def critic(self, **params: Unpack[RottentomatoesCriticTextResponseParams]) -> str: ...
    @overload
    def critic(self, **params: Unpack[RottentomatoesCriticDefaultParams]) -> RottentomatoesCriticResponse: ...
    @overload
    def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsStreamParams]) -> BinaryIO: ...
    @overload
    def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsTextResponseParams]) -> str: ...
    @overload
    def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsDefaultParams]) -> RottentomatoesCriticPublicationsResponse: ...
    @overload
    def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsTextResponseParams]) -> str: ...
    @overload
    def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsDefaultParams]) -> RottentomatoesCriticReviewsResponse: ...
    @overload
    def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsStreamParams]) -> BinaryIO: ...
    @overload
    def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsTextResponseParams]) -> str: ...
    @overload
    def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsDefaultParams]) -> RottentomatoesCriticsAuthorsResponse: ...
    @overload
    def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentTextResponseParams]) -> str: ...
    @overload
    def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentDefaultParams]) -> RottentomatoesEditorialContentResponse: ...
    @overload
    def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailTextResponseParams]) -> str: ...
    @overload
    def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailDefaultParams]) -> RottentomatoesEditorialDetailResponse: ...
    @overload
    def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchTextResponseParams]) -> str: ...
    @overload
    def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchDefaultParams]) -> RottentomatoesEditorialSearchResponse: ...
    @overload
    def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionTextResponseParams]) -> str: ...
    @overload
    def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionDefaultParams]) -> RottentomatoesEditorialSectionResponse: ...
    @overload
    def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesTextResponseParams]) -> str: ...
    @overload
    def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesDefaultParams]) -> RottentomatoesEditorialTaxonomiesResponse: ...
    @overload
    def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsTextResponseParams]) -> str: ...
    @overload
    def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsDefaultParams]) -> RottentomatoesEditorialTermsResponse: ...
    @overload
    def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesTextResponseParams]) -> str: ...
    @overload
    def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesDefaultParams]) -> RottentomatoesEditorialTypesResponse: ...
    @overload
    def episode(self, **params: Unpack[RottentomatoesEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    def episode(self, **params: Unpack[RottentomatoesEpisodeTextResponseParams]) -> str: ...
    @overload
    def episode(self, **params: Unpack[RottentomatoesEpisodeDefaultParams]) -> RottentomatoesEpisodeResponse: ...
    @overload
    def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsTextResponseParams]) -> str: ...
    @overload
    def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsDefaultParams]) -> RottentomatoesEpisodeReviewsResponse: ...
    @overload
    def movie(self, **params: Unpack[RottentomatoesMovieStreamParams]) -> BinaryIO: ...
    @overload
    def movie(self, **params: Unpack[RottentomatoesMovieTextResponseParams]) -> str: ...
    @overload
    def movie(self, **params: Unpack[RottentomatoesMovieDefaultParams]) -> RottentomatoesMovieResponse: ...
    @overload
    def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsTextResponseParams]) -> str: ...
    @overload
    def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsDefaultParams]) -> RottentomatoesMovieReviewsResponse: ...
    @overload
    def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosStreamParams]) -> BinaryIO: ...
    @overload
    def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosTextResponseParams]) -> str: ...
    @overload
    def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosDefaultParams]) -> RottentomatoesMovieVideosResponse: ...
    @overload
    def movies(self, **params: Unpack[RottentomatoesMoviesStreamParams]) -> BinaryIO: ...
    @overload
    def movies(self, **params: Unpack[RottentomatoesMoviesTextResponseParams]) -> str: ...
    @overload
    def movies(self, **params: Unpack[RottentomatoesMoviesDefaultParams]) -> RottentomatoesMoviesResponse: ...
    @overload
    def person(self, **params: Unpack[RottentomatoesPersonStreamParams]) -> BinaryIO: ...
    @overload
    def person(self, **params: Unpack[RottentomatoesPersonTextResponseParams]) -> str: ...
    @overload
    def person(self, **params: Unpack[RottentomatoesPersonDefaultParams]) -> RottentomatoesPersonResponse: ...
    @overload
    def publication(self, **params: Unpack[RottentomatoesPublicationStreamParams]) -> BinaryIO: ...
    @overload
    def publication(self, **params: Unpack[RottentomatoesPublicationTextResponseParams]) -> str: ...
    @overload
    def publication(self, **params: Unpack[RottentomatoesPublicationDefaultParams]) -> RottentomatoesPublicationResponse: ...
    @overload
    def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsTextResponseParams]) -> str: ...
    @overload
    def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsDefaultParams]) -> RottentomatoesPublicationReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[RottentomatoesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[RottentomatoesSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[RottentomatoesSearchDefaultParams]) -> RottentomatoesSearchResponse: ...
    @overload
    def season(self, **params: Unpack[RottentomatoesSeasonStreamParams]) -> BinaryIO: ...
    @overload
    def season(self, **params: Unpack[RottentomatoesSeasonTextResponseParams]) -> str: ...
    @overload
    def season(self, **params: Unpack[RottentomatoesSeasonDefaultParams]) -> RottentomatoesSeasonResponse: ...
    @overload
    def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsTextResponseParams]) -> str: ...
    @overload
    def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsDefaultParams]) -> RottentomatoesSeasonReviewsResponse: ...
    @overload
    def series(self, **params: Unpack[RottentomatoesSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[RottentomatoesSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[RottentomatoesSeriesDefaultParams]) -> RottentomatoesSeriesResponse: ...
    @overload
    def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsDefaultParams]) -> RottentomatoesSitemapUrlsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[RottentomatoesSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[RottentomatoesSitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[RottentomatoesSitemapsDefaultParams]) -> RottentomatoesSitemapsResponse: ...

class AsyncRottenTomatoesClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncRottenTomatoesClient: ...
    rottentomatoes: _AsyncRottentomatoesGroup
    @overload
    async def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersTextResponseParams]) -> str: ...
    @overload
    async def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersDefaultParams]) -> RottentomatoesBrowseFiltersResponse: ...
    @overload
    async def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesTextResponseParams]) -> str: ...
    @overload
    async def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesDefaultParams]) -> RottentomatoesBrowseMoviesResponse: ...
    @overload
    async def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvTextResponseParams]) -> str: ...
    @overload
    async def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvDefaultParams]) -> RottentomatoesBrowseTvResponse: ...
    @overload
    async def critic(self, **params: Unpack[RottentomatoesCriticStreamParams]) -> BinaryIO: ...
    @overload
    async def critic(self, **params: Unpack[RottentomatoesCriticTextResponseParams]) -> str: ...
    @overload
    async def critic(self, **params: Unpack[RottentomatoesCriticDefaultParams]) -> RottentomatoesCriticResponse: ...
    @overload
    async def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsStreamParams]) -> BinaryIO: ...
    @overload
    async def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsTextResponseParams]) -> str: ...
    @overload
    async def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsDefaultParams]) -> RottentomatoesCriticPublicationsResponse: ...
    @overload
    async def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsTextResponseParams]) -> str: ...
    @overload
    async def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsDefaultParams]) -> RottentomatoesCriticReviewsResponse: ...
    @overload
    async def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsStreamParams]) -> BinaryIO: ...
    @overload
    async def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsTextResponseParams]) -> str: ...
    @overload
    async def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsDefaultParams]) -> RottentomatoesCriticsAuthorsResponse: ...
    @overload
    async def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentTextResponseParams]) -> str: ...
    @overload
    async def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentDefaultParams]) -> RottentomatoesEditorialContentResponse: ...
    @overload
    async def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailTextResponseParams]) -> str: ...
    @overload
    async def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailDefaultParams]) -> RottentomatoesEditorialDetailResponse: ...
    @overload
    async def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchTextResponseParams]) -> str: ...
    @overload
    async def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchDefaultParams]) -> RottentomatoesEditorialSearchResponse: ...
    @overload
    async def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionTextResponseParams]) -> str: ...
    @overload
    async def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionDefaultParams]) -> RottentomatoesEditorialSectionResponse: ...
    @overload
    async def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesTextResponseParams]) -> str: ...
    @overload
    async def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesDefaultParams]) -> RottentomatoesEditorialTaxonomiesResponse: ...
    @overload
    async def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsTextResponseParams]) -> str: ...
    @overload
    async def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsDefaultParams]) -> RottentomatoesEditorialTermsResponse: ...
    @overload
    async def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesTextResponseParams]) -> str: ...
    @overload
    async def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesDefaultParams]) -> RottentomatoesEditorialTypesResponse: ...
    @overload
    async def episode(self, **params: Unpack[RottentomatoesEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    async def episode(self, **params: Unpack[RottentomatoesEpisodeTextResponseParams]) -> str: ...
    @overload
    async def episode(self, **params: Unpack[RottentomatoesEpisodeDefaultParams]) -> RottentomatoesEpisodeResponse: ...
    @overload
    async def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsTextResponseParams]) -> str: ...
    @overload
    async def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsDefaultParams]) -> RottentomatoesEpisodeReviewsResponse: ...
    @overload
    async def movie(self, **params: Unpack[RottentomatoesMovieStreamParams]) -> BinaryIO: ...
    @overload
    async def movie(self, **params: Unpack[RottentomatoesMovieTextResponseParams]) -> str: ...
    @overload
    async def movie(self, **params: Unpack[RottentomatoesMovieDefaultParams]) -> RottentomatoesMovieResponse: ...
    @overload
    async def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsTextResponseParams]) -> str: ...
    @overload
    async def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsDefaultParams]) -> RottentomatoesMovieReviewsResponse: ...
    @overload
    async def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosTextResponseParams]) -> str: ...
    @overload
    async def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosDefaultParams]) -> RottentomatoesMovieVideosResponse: ...
    @overload
    async def movies(self, **params: Unpack[RottentomatoesMoviesStreamParams]) -> BinaryIO: ...
    @overload
    async def movies(self, **params: Unpack[RottentomatoesMoviesTextResponseParams]) -> str: ...
    @overload
    async def movies(self, **params: Unpack[RottentomatoesMoviesDefaultParams]) -> RottentomatoesMoviesResponse: ...
    @overload
    async def person(self, **params: Unpack[RottentomatoesPersonStreamParams]) -> BinaryIO: ...
    @overload
    async def person(self, **params: Unpack[RottentomatoesPersonTextResponseParams]) -> str: ...
    @overload
    async def person(self, **params: Unpack[RottentomatoesPersonDefaultParams]) -> RottentomatoesPersonResponse: ...
    @overload
    async def publication(self, **params: Unpack[RottentomatoesPublicationStreamParams]) -> BinaryIO: ...
    @overload
    async def publication(self, **params: Unpack[RottentomatoesPublicationTextResponseParams]) -> str: ...
    @overload
    async def publication(self, **params: Unpack[RottentomatoesPublicationDefaultParams]) -> RottentomatoesPublicationResponse: ...
    @overload
    async def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsTextResponseParams]) -> str: ...
    @overload
    async def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsDefaultParams]) -> RottentomatoesPublicationReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[RottentomatoesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[RottentomatoesSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[RottentomatoesSearchDefaultParams]) -> RottentomatoesSearchResponse: ...
    @overload
    async def season(self, **params: Unpack[RottentomatoesSeasonStreamParams]) -> BinaryIO: ...
    @overload
    async def season(self, **params: Unpack[RottentomatoesSeasonTextResponseParams]) -> str: ...
    @overload
    async def season(self, **params: Unpack[RottentomatoesSeasonDefaultParams]) -> RottentomatoesSeasonResponse: ...
    @overload
    async def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsTextResponseParams]) -> str: ...
    @overload
    async def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsDefaultParams]) -> RottentomatoesSeasonReviewsResponse: ...
    @overload
    async def series(self, **params: Unpack[RottentomatoesSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[RottentomatoesSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[RottentomatoesSeriesDefaultParams]) -> RottentomatoesSeriesResponse: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsDefaultParams]) -> RottentomatoesSitemapUrlsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[RottentomatoesSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[RottentomatoesSitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[RottentomatoesSitemapsDefaultParams]) -> RottentomatoesSitemapsResponse: ...

class _AsyncRottentomatoesGroup:
    @overload
    async def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersTextResponseParams]) -> str: ...
    @overload
    async def browse_filters(self, **params: Unpack[RottentomatoesBrowseFiltersDefaultParams]) -> RottentomatoesBrowseFiltersResponse: ...
    @overload
    async def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesTextResponseParams]) -> str: ...
    @overload
    async def browse_movies(self, **params: Unpack[RottentomatoesBrowseMoviesDefaultParams]) -> RottentomatoesBrowseMoviesResponse: ...
    @overload
    async def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvStreamParams]) -> BinaryIO: ...
    @overload
    async def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvTextResponseParams]) -> str: ...
    @overload
    async def browse_tv(self, **params: Unpack[RottentomatoesBrowseTvDefaultParams]) -> RottentomatoesBrowseTvResponse: ...
    @overload
    async def critic(self, **params: Unpack[RottentomatoesCriticStreamParams]) -> BinaryIO: ...
    @overload
    async def critic(self, **params: Unpack[RottentomatoesCriticTextResponseParams]) -> str: ...
    @overload
    async def critic(self, **params: Unpack[RottentomatoesCriticDefaultParams]) -> RottentomatoesCriticResponse: ...
    @overload
    async def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsStreamParams]) -> BinaryIO: ...
    @overload
    async def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsTextResponseParams]) -> str: ...
    @overload
    async def critic_publications(self, **params: Unpack[RottentomatoesCriticPublicationsDefaultParams]) -> RottentomatoesCriticPublicationsResponse: ...
    @overload
    async def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsTextResponseParams]) -> str: ...
    @overload
    async def critic_reviews(self, **params: Unpack[RottentomatoesCriticReviewsDefaultParams]) -> RottentomatoesCriticReviewsResponse: ...
    @overload
    async def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsStreamParams]) -> BinaryIO: ...
    @overload
    async def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsTextResponseParams]) -> str: ...
    @overload
    async def critics_authors(self, **params: Unpack[RottentomatoesCriticsAuthorsDefaultParams]) -> RottentomatoesCriticsAuthorsResponse: ...
    @overload
    async def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentTextResponseParams]) -> str: ...
    @overload
    async def editorial_content(self, **params: Unpack[RottentomatoesEditorialContentDefaultParams]) -> RottentomatoesEditorialContentResponse: ...
    @overload
    async def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailTextResponseParams]) -> str: ...
    @overload
    async def editorial_detail(self, **params: Unpack[RottentomatoesEditorialDetailDefaultParams]) -> RottentomatoesEditorialDetailResponse: ...
    @overload
    async def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchTextResponseParams]) -> str: ...
    @overload
    async def editorial_search(self, **params: Unpack[RottentomatoesEditorialSearchDefaultParams]) -> RottentomatoesEditorialSearchResponse: ...
    @overload
    async def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionTextResponseParams]) -> str: ...
    @overload
    async def editorial_section(self, **params: Unpack[RottentomatoesEditorialSectionDefaultParams]) -> RottentomatoesEditorialSectionResponse: ...
    @overload
    async def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesTextResponseParams]) -> str: ...
    @overload
    async def editorial_taxonomies(self, **params: Unpack[RottentomatoesEditorialTaxonomiesDefaultParams]) -> RottentomatoesEditorialTaxonomiesResponse: ...
    @overload
    async def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsTextResponseParams]) -> str: ...
    @overload
    async def editorial_terms(self, **params: Unpack[RottentomatoesEditorialTermsDefaultParams]) -> RottentomatoesEditorialTermsResponse: ...
    @overload
    async def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesTextResponseParams]) -> str: ...
    @overload
    async def editorial_types(self, **params: Unpack[RottentomatoesEditorialTypesDefaultParams]) -> RottentomatoesEditorialTypesResponse: ...
    @overload
    async def episode(self, **params: Unpack[RottentomatoesEpisodeStreamParams]) -> BinaryIO: ...
    @overload
    async def episode(self, **params: Unpack[RottentomatoesEpisodeTextResponseParams]) -> str: ...
    @overload
    async def episode(self, **params: Unpack[RottentomatoesEpisodeDefaultParams]) -> RottentomatoesEpisodeResponse: ...
    @overload
    async def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsTextResponseParams]) -> str: ...
    @overload
    async def episode_reviews(self, **params: Unpack[RottentomatoesEpisodeReviewsDefaultParams]) -> RottentomatoesEpisodeReviewsResponse: ...
    @overload
    async def movie(self, **params: Unpack[RottentomatoesMovieStreamParams]) -> BinaryIO: ...
    @overload
    async def movie(self, **params: Unpack[RottentomatoesMovieTextResponseParams]) -> str: ...
    @overload
    async def movie(self, **params: Unpack[RottentomatoesMovieDefaultParams]) -> RottentomatoesMovieResponse: ...
    @overload
    async def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsTextResponseParams]) -> str: ...
    @overload
    async def movie_reviews(self, **params: Unpack[RottentomatoesMovieReviewsDefaultParams]) -> RottentomatoesMovieReviewsResponse: ...
    @overload
    async def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosTextResponseParams]) -> str: ...
    @overload
    async def movie_videos(self, **params: Unpack[RottentomatoesMovieVideosDefaultParams]) -> RottentomatoesMovieVideosResponse: ...
    @overload
    async def movies(self, **params: Unpack[RottentomatoesMoviesStreamParams]) -> BinaryIO: ...
    @overload
    async def movies(self, **params: Unpack[RottentomatoesMoviesTextResponseParams]) -> str: ...
    @overload
    async def movies(self, **params: Unpack[RottentomatoesMoviesDefaultParams]) -> RottentomatoesMoviesResponse: ...
    @overload
    async def person(self, **params: Unpack[RottentomatoesPersonStreamParams]) -> BinaryIO: ...
    @overload
    async def person(self, **params: Unpack[RottentomatoesPersonTextResponseParams]) -> str: ...
    @overload
    async def person(self, **params: Unpack[RottentomatoesPersonDefaultParams]) -> RottentomatoesPersonResponse: ...
    @overload
    async def publication(self, **params: Unpack[RottentomatoesPublicationStreamParams]) -> BinaryIO: ...
    @overload
    async def publication(self, **params: Unpack[RottentomatoesPublicationTextResponseParams]) -> str: ...
    @overload
    async def publication(self, **params: Unpack[RottentomatoesPublicationDefaultParams]) -> RottentomatoesPublicationResponse: ...
    @overload
    async def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsTextResponseParams]) -> str: ...
    @overload
    async def publication_reviews(self, **params: Unpack[RottentomatoesPublicationReviewsDefaultParams]) -> RottentomatoesPublicationReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[RottentomatoesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[RottentomatoesSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[RottentomatoesSearchDefaultParams]) -> RottentomatoesSearchResponse: ...
    @overload
    async def season(self, **params: Unpack[RottentomatoesSeasonStreamParams]) -> BinaryIO: ...
    @overload
    async def season(self, **params: Unpack[RottentomatoesSeasonTextResponseParams]) -> str: ...
    @overload
    async def season(self, **params: Unpack[RottentomatoesSeasonDefaultParams]) -> RottentomatoesSeasonResponse: ...
    @overload
    async def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsTextResponseParams]) -> str: ...
    @overload
    async def season_reviews(self, **params: Unpack[RottentomatoesSeasonReviewsDefaultParams]) -> RottentomatoesSeasonReviewsResponse: ...
    @overload
    async def series(self, **params: Unpack[RottentomatoesSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[RottentomatoesSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[RottentomatoesSeriesDefaultParams]) -> RottentomatoesSeriesResponse: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[RottentomatoesSitemapUrlsDefaultParams]) -> RottentomatoesSitemapUrlsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[RottentomatoesSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[RottentomatoesSitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[RottentomatoesSitemapsDefaultParams]) -> RottentomatoesSitemapsResponse: ...

RottentomatoesBrowseFiltersDefaultParams = TypedDict('RottentomatoesBrowseFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'list': NotRequired[Literal['movies_in_theaters', 'movies_at_home', 'movies_coming_soon', 'tv_series_browse']],
}, total=False)

RottentomatoesBrowseFiltersTextResponseParams = TypedDict('RottentomatoesBrowseFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'list': NotRequired[Literal['movies_in_theaters', 'movies_at_home', 'movies_coming_soon', 'tv_series_browse']],
}, total=False)

RottentomatoesBrowseFiltersStreamParams = TypedDict('RottentomatoesBrowseFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'list': NotRequired[Literal['movies_in_theaters', 'movies_at_home', 'movies_coming_soon', 'tv_series_browse']],
}, total=False)

RottentomatoesBrowseMoviesDefaultParams = TypedDict('RottentomatoesBrowseMoviesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'list': NotRequired[Literal['movies_in_theaters', 'movies_at_home', 'movies_coming_soon']],
    'sort': NotRequired[Literal['popular', 'newest', 'top_box_office', 'a_z', 'critic_highest', 'critic_lowest', 'audience_highest', 'audience_lowest']],
    'genres': NotRequired[Literal['action', 'adventure', 'animation', 'anime', 'biography', 'comedy', 'crime', 'documentary', 'drama', 'entertainment', 'faith_and_spirituality', 'fantasy', 'game_show', 'lgbtq', 'health_and_wellness', 'history', 'holiday', 'horror', 'house_and_garden', 'kids_and_family', 'music', 'musical', 'mystery_and_thriller', 'nature', 'news', 'reality', 'romance', 'sci_fi', 'short', 'soap', 'special_interest', 'sports', 'stand_up', 'talk_show', 'travel', 'variety', 'war', 'western']],
    'ratings': NotRequired[Literal['g', 'pg', 'pg_13', 'r', 'nc_17', 'nr', 'ur']],
    'audience': NotRequired[Literal['verified_hot', 'upright', 'spilled']],
    'critics': NotRequired[Literal['certified_fresh', 'fresh', 'rotten']],
    'affiliates': NotRequired[Literal['theaters', 'fandango', 'apple-tv-plus', 'netflix', 'prime-video', 'disney-plus', 'max', 'peacock', 'hulu', 'paramount-plus', 'amc-plus', 'acorn-tv', 'apple-tv']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesBrowseMoviesTextResponseParams = TypedDict('RottentomatoesBrowseMoviesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'list': NotRequired[Literal['movies_in_theaters', 'movies_at_home', 'movies_coming_soon']],
    'sort': NotRequired[Literal['popular', 'newest', 'top_box_office', 'a_z', 'critic_highest', 'critic_lowest', 'audience_highest', 'audience_lowest']],
    'genres': NotRequired[Literal['action', 'adventure', 'animation', 'anime', 'biography', 'comedy', 'crime', 'documentary', 'drama', 'entertainment', 'faith_and_spirituality', 'fantasy', 'game_show', 'lgbtq', 'health_and_wellness', 'history', 'holiday', 'horror', 'house_and_garden', 'kids_and_family', 'music', 'musical', 'mystery_and_thriller', 'nature', 'news', 'reality', 'romance', 'sci_fi', 'short', 'soap', 'special_interest', 'sports', 'stand_up', 'talk_show', 'travel', 'variety', 'war', 'western']],
    'ratings': NotRequired[Literal['g', 'pg', 'pg_13', 'r', 'nc_17', 'nr', 'ur']],
    'audience': NotRequired[Literal['verified_hot', 'upright', 'spilled']],
    'critics': NotRequired[Literal['certified_fresh', 'fresh', 'rotten']],
    'affiliates': NotRequired[Literal['theaters', 'fandango', 'apple-tv-plus', 'netflix', 'prime-video', 'disney-plus', 'max', 'peacock', 'hulu', 'paramount-plus', 'amc-plus', 'acorn-tv', 'apple-tv']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesBrowseMoviesStreamParams = TypedDict('RottentomatoesBrowseMoviesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'list': NotRequired[Literal['movies_in_theaters', 'movies_at_home', 'movies_coming_soon']],
    'sort': NotRequired[Literal['popular', 'newest', 'top_box_office', 'a_z', 'critic_highest', 'critic_lowest', 'audience_highest', 'audience_lowest']],
    'genres': NotRequired[Literal['action', 'adventure', 'animation', 'anime', 'biography', 'comedy', 'crime', 'documentary', 'drama', 'entertainment', 'faith_and_spirituality', 'fantasy', 'game_show', 'lgbtq', 'health_and_wellness', 'history', 'holiday', 'horror', 'house_and_garden', 'kids_and_family', 'music', 'musical', 'mystery_and_thriller', 'nature', 'news', 'reality', 'romance', 'sci_fi', 'short', 'soap', 'special_interest', 'sports', 'stand_up', 'talk_show', 'travel', 'variety', 'war', 'western']],
    'ratings': NotRequired[Literal['g', 'pg', 'pg_13', 'r', 'nc_17', 'nr', 'ur']],
    'audience': NotRequired[Literal['verified_hot', 'upright', 'spilled']],
    'critics': NotRequired[Literal['certified_fresh', 'fresh', 'rotten']],
    'affiliates': NotRequired[Literal['theaters', 'fandango', 'apple-tv-plus', 'netflix', 'prime-video', 'disney-plus', 'max', 'peacock', 'hulu', 'paramount-plus', 'amc-plus', 'acorn-tv', 'apple-tv']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesBrowseTvDefaultParams = TypedDict('RottentomatoesBrowseTvDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'list': NotRequired[Literal['tv_series_browse']],
    'sort': NotRequired[Literal['popular', 'newest', 'a_z', 'critic_highest', 'critic_lowest', 'audience_highest', 'audience_lowest']],
    'genres': NotRequired[Literal['action', 'adventure', 'animation', 'anime', 'biography', 'comedy', 'crime', 'documentary', 'drama', 'entertainment', 'faith_and_spirituality', 'fantasy', 'game_show', 'lgbtq', 'health_and_wellness', 'history', 'holiday', 'horror', 'house_and_garden', 'kids_and_family', 'music', 'musical', 'mystery_and_thriller', 'nature', 'news', 'reality', 'romance', 'sci_fi', 'short', 'soap', 'special_interest', 'sports', 'stand_up', 'talk_show', 'travel', 'variety', 'war', 'western']],
    'ratings': NotRequired[Literal['tvy', 'tvy7', 'tvg', 'tvpg', 'tv14', 'tvma']],
    'audience': NotRequired[Literal['upright', 'spilled']],
    'critics': NotRequired[Literal['fresh', 'rotten']],
    'affiliates': NotRequired[Literal['theaters', 'fandango', 'apple-tv-plus', 'netflix', 'prime-video', 'disney-plus', 'max', 'peacock', 'hulu', 'paramount-plus', 'amc-plus', 'acorn-tv', 'apple-tv']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesBrowseTvTextResponseParams = TypedDict('RottentomatoesBrowseTvTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'list': NotRequired[Literal['tv_series_browse']],
    'sort': NotRequired[Literal['popular', 'newest', 'a_z', 'critic_highest', 'critic_lowest', 'audience_highest', 'audience_lowest']],
    'genres': NotRequired[Literal['action', 'adventure', 'animation', 'anime', 'biography', 'comedy', 'crime', 'documentary', 'drama', 'entertainment', 'faith_and_spirituality', 'fantasy', 'game_show', 'lgbtq', 'health_and_wellness', 'history', 'holiday', 'horror', 'house_and_garden', 'kids_and_family', 'music', 'musical', 'mystery_and_thriller', 'nature', 'news', 'reality', 'romance', 'sci_fi', 'short', 'soap', 'special_interest', 'sports', 'stand_up', 'talk_show', 'travel', 'variety', 'war', 'western']],
    'ratings': NotRequired[Literal['tvy', 'tvy7', 'tvg', 'tvpg', 'tv14', 'tvma']],
    'audience': NotRequired[Literal['upright', 'spilled']],
    'critics': NotRequired[Literal['fresh', 'rotten']],
    'affiliates': NotRequired[Literal['theaters', 'fandango', 'apple-tv-plus', 'netflix', 'prime-video', 'disney-plus', 'max', 'peacock', 'hulu', 'paramount-plus', 'amc-plus', 'acorn-tv', 'apple-tv']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesBrowseTvStreamParams = TypedDict('RottentomatoesBrowseTvStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'list': NotRequired[Literal['tv_series_browse']],
    'sort': NotRequired[Literal['popular', 'newest', 'a_z', 'critic_highest', 'critic_lowest', 'audience_highest', 'audience_lowest']],
    'genres': NotRequired[Literal['action', 'adventure', 'animation', 'anime', 'biography', 'comedy', 'crime', 'documentary', 'drama', 'entertainment', 'faith_and_spirituality', 'fantasy', 'game_show', 'lgbtq', 'health_and_wellness', 'history', 'holiday', 'horror', 'house_and_garden', 'kids_and_family', 'music', 'musical', 'mystery_and_thriller', 'nature', 'news', 'reality', 'romance', 'sci_fi', 'short', 'soap', 'special_interest', 'sports', 'stand_up', 'talk_show', 'travel', 'variety', 'war', 'western']],
    'ratings': NotRequired[Literal['tvy', 'tvy7', 'tvg', 'tvpg', 'tv14', 'tvma']],
    'audience': NotRequired[Literal['upright', 'spilled']],
    'critics': NotRequired[Literal['fresh', 'rotten']],
    'affiliates': NotRequired[Literal['theaters', 'fandango', 'apple-tv-plus', 'netflix', 'prime-video', 'disney-plus', 'max', 'peacock', 'hulu', 'paramount-plus', 'amc-plus', 'acorn-tv', 'apple-tv']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesCriticDefaultParams = TypedDict('RottentomatoesCriticDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesCriticTextResponseParams = TypedDict('RottentomatoesCriticTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesCriticStreamParams = TypedDict('RottentomatoesCriticStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesCriticPublicationsDefaultParams = TypedDict('RottentomatoesCriticPublicationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesCriticPublicationsTextResponseParams = TypedDict('RottentomatoesCriticPublicationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesCriticPublicationsStreamParams = TypedDict('RottentomatoesCriticPublicationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesCriticReviewsDefaultParams = TypedDict('RottentomatoesCriticReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesCriticReviewsTextResponseParams = TypedDict('RottentomatoesCriticReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesCriticReviewsStreamParams = TypedDict('RottentomatoesCriticReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesCriticsAuthorsDefaultParams = TypedDict('RottentomatoesCriticsAuthorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'letter': NotRequired[Literal['#', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']],
    'search': NotRequired[str],
    'inactive': NotRequired[bool],
    'after': NotRequired[str],
    'before': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesCriticsAuthorsTextResponseParams = TypedDict('RottentomatoesCriticsAuthorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'letter': NotRequired[Literal['#', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']],
    'search': NotRequired[str],
    'inactive': NotRequired[bool],
    'after': NotRequired[str],
    'before': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesCriticsAuthorsStreamParams = TypedDict('RottentomatoesCriticsAuthorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'letter': NotRequired[Literal['#', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']],
    'search': NotRequired[str],
    'inactive': NotRequired[bool],
    'after': NotRequired[str],
    'before': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesEditorialContentDefaultParams = TypedDict('RottentomatoesEditorialContentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['article', 'guide', 'gallery', 'hub-subpage', 'non-rt-publication', 'rt-hub', 'how-to', 'otg-article', 'prev', 'rt_poll', 'pages']],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'taxonomy': NotRequired[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'term_ids': NotRequired[str],
    'operator': NotRequired[Literal['AND', 'OR']],
    'include_children': NotRequired[bool],
}, total=False)

RottentomatoesEditorialContentTextResponseParams = TypedDict('RottentomatoesEditorialContentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['article', 'guide', 'gallery', 'hub-subpage', 'non-rt-publication', 'rt-hub', 'how-to', 'otg-article', 'prev', 'rt_poll', 'pages']],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'taxonomy': NotRequired[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'term_ids': NotRequired[str],
    'operator': NotRequired[Literal['AND', 'OR']],
    'include_children': NotRequired[bool],
}, total=False)

RottentomatoesEditorialContentStreamParams = TypedDict('RottentomatoesEditorialContentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['article', 'guide', 'gallery', 'hub-subpage', 'non-rt-publication', 'rt-hub', 'how-to', 'otg-article', 'prev', 'rt_poll', 'pages']],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'taxonomy': NotRequired[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'term_ids': NotRequired[str],
    'operator': NotRequired[Literal['AND', 'OR']],
    'include_children': NotRequired[bool],
}, total=False)

RottentomatoesEditorialDetailDefaultParams = TypedDict('RottentomatoesEditorialDetailDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

RottentomatoesEditorialDetailTextResponseParams = TypedDict('RottentomatoesEditorialDetailTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

RottentomatoesEditorialDetailStreamParams = TypedDict('RottentomatoesEditorialDetailStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

RottentomatoesEditorialSearchDefaultParams = TypedDict('RottentomatoesEditorialSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesEditorialSearchTextResponseParams = TypedDict('RottentomatoesEditorialSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesEditorialSearchStreamParams = TypedDict('RottentomatoesEditorialSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesEditorialSectionDefaultParams = TypedDict('RottentomatoesEditorialSectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

RottentomatoesEditorialSectionTextResponseParams = TypedDict('RottentomatoesEditorialSectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

RottentomatoesEditorialSectionStreamParams = TypedDict('RottentomatoesEditorialSectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
    'page': NotRequired[int],
}, total=False)

RottentomatoesEditorialTaxonomiesDefaultParams = TypedDict('RottentomatoesEditorialTaxonomiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

RottentomatoesEditorialTaxonomiesTextResponseParams = TypedDict('RottentomatoesEditorialTaxonomiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

RottentomatoesEditorialTaxonomiesStreamParams = TypedDict('RottentomatoesEditorialTaxonomiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

RottentomatoesEditorialTermsDefaultParams = TypedDict('RottentomatoesEditorialTermsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'taxonomy': Required[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'search': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'hide_empty': NotRequired[bool],
    'order': NotRequired[Literal['asc', 'desc']],
    'orderby': NotRequired[Literal['id', 'include', 'name', 'slug', 'include_slugs', 'term_group', 'description', 'count']],
    'include': NotRequired[str],
    'exclude': NotRequired[str],
    'slug': NotRequired[str],
    'post': NotRequired[int],
    'offset': NotRequired[int],
    'parent': NotRequired[int],
}, total=False)

RottentomatoesEditorialTermsTextResponseParams = TypedDict('RottentomatoesEditorialTermsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'taxonomy': Required[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'search': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'hide_empty': NotRequired[bool],
    'order': NotRequired[Literal['asc', 'desc']],
    'orderby': NotRequired[Literal['id', 'include', 'name', 'slug', 'include_slugs', 'term_group', 'description', 'count']],
    'include': NotRequired[str],
    'exclude': NotRequired[str],
    'slug': NotRequired[str],
    'post': NotRequired[int],
    'offset': NotRequired[int],
    'parent': NotRequired[int],
}, total=False)

RottentomatoesEditorialTermsStreamParams = TypedDict('RottentomatoesEditorialTermsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'taxonomy': Required[Literal['categories', 'tags', 'related-movie-id', 'related-tv-season-id', 'related-tv-series-id', 'related-tv-episode-id', 'related-celebrity-id', 'publication', 'franchise', 'coauthors']],
    'search': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'hide_empty': NotRequired[bool],
    'order': NotRequired[Literal['asc', 'desc']],
    'orderby': NotRequired[Literal['id', 'include', 'name', 'slug', 'include_slugs', 'term_group', 'description', 'count']],
    'include': NotRequired[str],
    'exclude': NotRequired[str],
    'slug': NotRequired[str],
    'post': NotRequired[int],
    'offset': NotRequired[int],
    'parent': NotRequired[int],
}, total=False)

RottentomatoesEditorialTypesDefaultParams = TypedDict('RottentomatoesEditorialTypesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

RottentomatoesEditorialTypesTextResponseParams = TypedDict('RottentomatoesEditorialTypesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

RottentomatoesEditorialTypesStreamParams = TypedDict('RottentomatoesEditorialTypesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

RottentomatoesEpisodeDefaultParams = TypedDict('RottentomatoesEpisodeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesEpisodeTextResponseParams = TypedDict('RottentomatoesEpisodeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesEpisodeStreamParams = TypedDict('RottentomatoesEpisodeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesEpisodeReviewsDefaultParams = TypedDict('RottentomatoesEpisodeReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesEpisodeReviewsTextResponseParams = TypedDict('RottentomatoesEpisodeReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesEpisodeReviewsStreamParams = TypedDict('RottentomatoesEpisodeReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesMovieDefaultParams = TypedDict('RottentomatoesMovieDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesMovieTextResponseParams = TypedDict('RottentomatoesMovieTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesMovieStreamParams = TypedDict('RottentomatoesMovieStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesMovieReviewsDefaultParams = TypedDict('RottentomatoesMovieReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience', 'verified-audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesMovieReviewsTextResponseParams = TypedDict('RottentomatoesMovieReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience', 'verified-audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesMovieReviewsStreamParams = TypedDict('RottentomatoesMovieReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience', 'verified-audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesMovieVideosDefaultParams = TypedDict('RottentomatoesMovieVideosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesMovieVideosTextResponseParams = TypedDict('RottentomatoesMovieVideosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesMovieVideosStreamParams = TypedDict('RottentomatoesMovieVideosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesMoviesDefaultParams = TypedDict('RottentomatoesMoviesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ids': NotRequired[str],
    'paths': NotRequired[str],
}, total=False)

RottentomatoesMoviesTextResponseParams = TypedDict('RottentomatoesMoviesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ids': NotRequired[str],
    'paths': NotRequired[str],
}, total=False)

RottentomatoesMoviesStreamParams = TypedDict('RottentomatoesMoviesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ids': NotRequired[str],
    'paths': NotRequired[str],
}, total=False)

RottentomatoesPersonDefaultParams = TypedDict('RottentomatoesPersonDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'media_type': NotRequired[Literal['movie', 'tv']],
    'sort': NotRequired[Literal['newest', 'oldest', 'audience_highest', 'audience_lowest', 'critic_highest', 'critic_lowest']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesPersonTextResponseParams = TypedDict('RottentomatoesPersonTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'media_type': NotRequired[Literal['movie', 'tv']],
    'sort': NotRequired[Literal['newest', 'oldest', 'audience_highest', 'audience_lowest', 'critic_highest', 'critic_lowest']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesPersonStreamParams = TypedDict('RottentomatoesPersonStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'media_type': NotRequired[Literal['movie', 'tv']],
    'sort': NotRequired[Literal['newest', 'oldest', 'audience_highest', 'audience_lowest', 'critic_highest', 'critic_lowest']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesPublicationDefaultParams = TypedDict('RottentomatoesPublicationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

RottentomatoesPublicationTextResponseParams = TypedDict('RottentomatoesPublicationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

RottentomatoesPublicationStreamParams = TypedDict('RottentomatoesPublicationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

RottentomatoesPublicationReviewsDefaultParams = TypedDict('RottentomatoesPublicationReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesPublicationReviewsTextResponseParams = TypedDict('RottentomatoesPublicationReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesPublicationReviewsStreamParams = TypedDict('RottentomatoesPublicationReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesSearchDefaultParams = TypedDict('RottentomatoesSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesSearchTextResponseParams = TypedDict('RottentomatoesSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesSearchStreamParams = TypedDict('RottentomatoesSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesSeasonDefaultParams = TypedDict('RottentomatoesSeasonDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesSeasonTextResponseParams = TypedDict('RottentomatoesSeasonTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesSeasonStreamParams = TypedDict('RottentomatoesSeasonStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesSeasonReviewsDefaultParams = TypedDict('RottentomatoesSeasonReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesSeasonReviewsTextResponseParams = TypedDict('RottentomatoesSeasonReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesSeasonReviewsStreamParams = TypedDict('RottentomatoesSeasonReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'type': NotRequired[Literal['critics', 'top-critics', 'audience']],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

RottentomatoesSeriesDefaultParams = TypedDict('RottentomatoesSeriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesSeriesTextResponseParams = TypedDict('RottentomatoesSeriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesSeriesStreamParams = TypedDict('RottentomatoesSeriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

RottentomatoesSitemapUrlsDefaultParams = TypedDict('RottentomatoesSitemapUrlsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'name': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesSitemapUrlsTextResponseParams = TypedDict('RottentomatoesSitemapUrlsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'name': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesSitemapUrlsStreamParams = TypedDict('RottentomatoesSitemapUrlsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'name': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

RottentomatoesSitemapsDefaultParams = TypedDict('RottentomatoesSitemapsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

RottentomatoesSitemapsTextResponseParams = TypedDict('RottentomatoesSitemapsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

RottentomatoesSitemapsStreamParams = TypedDict('RottentomatoesSitemapsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
