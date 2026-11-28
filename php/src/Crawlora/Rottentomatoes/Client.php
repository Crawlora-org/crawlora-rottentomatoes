<?php

declare(strict_types=1);

namespace Crawlora\Rottentomatoes;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'rottentomatoes';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 29;
    public const OPERATION_IDS = ["rottentomatoes-browse-filters", "rottentomatoes-browse-movies", "rottentomatoes-browse-tv", "rottentomatoes-critic", "rottentomatoes-critic-publications", "rottentomatoes-critic-reviews", "rottentomatoes-critics-authors", "rottentomatoes-editorial-content", "rottentomatoes-editorial-detail", "rottentomatoes-editorial-search", "rottentomatoes-editorial-section", "rottentomatoes-editorial-taxonomies", "rottentomatoes-editorial-terms", "rottentomatoes-editorial-types", "rottentomatoes-episode", "rottentomatoes-episode-reviews", "rottentomatoes-movie", "rottentomatoes-movie-reviews", "rottentomatoes-movie-videos", "rottentomatoes-movies", "rottentomatoes-person", "rottentomatoes-publication", "rottentomatoes-publication-reviews", "rottentomatoes-search", "rottentomatoes-season", "rottentomatoes-season-reviews", "rottentomatoes-series", "rottentomatoes-sitemap-urls", "rottentomatoes-sitemaps"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"rottentomatoes-browse-filters": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-browse-filters", "method": "GET", "params": [{"description": "Browse list: movies_in_theaters, movies_at_home, movies_coming_soon, tv_series_browse", "enum": ["movies_in_theaters", "movies_at_home", "movies_coming_soon", "tv_series_browse"], "in": "query", "name": "list", "type": "string", "x-example": "movies_in_theaters"}], "path": "/rottentomatoes/browse/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["movies_in_theaters", "movies_at_home", "movies_coming_soon", "tv_series_browse"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-browse-movies": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-browse-movies", "method": "GET", "params": [{"description": "Movie browse list: movies_in_theaters, movies_at_home, movies_coming_soon", "enum": ["movies_in_theaters", "movies_at_home", "movies_coming_soon"], "in": "query", "name": "list", "type": "string", "x-example": "movies_in_theaters"}, {"description": "Sort value from the selected list's browse/filters response", "enum": ["popular", "newest", "top_box_office", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"], "in": "query", "name": "sort", "type": "string", "x-example": "popular"}, {"description": "Comma-separated genre values from browse/filters", "enum": ["action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"], "in": "query", "name": "genres", "type": "string", "x-example": "action,drama"}, {"description": "Comma-separated content ratings from browse/filters", "enum": ["g", "pg", "pg_13", "r", "nc_17", "nr", "ur"], "in": "query", "name": "ratings", "type": "string", "x-example": "pg_13"}, {"description": "Comma-separated Popcornmeter values from browse/filters", "enum": ["verified_hot", "upright", "spilled"], "in": "query", "name": "audience", "type": "string", "x-example": "upright"}, {"description": "Comma-separated Tomatometer values from browse/filters", "enum": ["certified_fresh", "fresh", "rotten"], "in": "query", "name": "critics", "type": "string", "x-example": "certified_fresh"}, {"description": "Comma-separated streaming/service values from browse/filters", "enum": ["theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"], "in": "query", "name": "affiliates", "type": "string", "x-example": "netflix"}, {"description": "Opaque next-page cursor returned in data.page_info.end_cursor", "in": "query", "name": "after", "type": "string", "x-example": "Mjk="}, {"description": "Rows to return, default 30 (one full page), max 30. The cursor always moves past the whole 30-row page, so keep the default when paging", "in": "query", "name": "limit", "type": "integer", "x-example": 30}], "path": "/rottentomatoes/browse/movies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["movies_in_theaters", "movies_at_home", "movies_coming_soon"], "in": "query", "name": "list", "type": "string"}, {"enum": ["popular", "newest", "top_box_office", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"], "in": "query", "name": "genres", "type": "string"}, {"enum": ["g", "pg", "pg_13", "r", "nc_17", "nr", "ur"], "in": "query", "name": "ratings", "type": "string"}, {"enum": ["verified_hot", "upright", "spilled"], "in": "query", "name": "audience", "type": "string"}, {"enum": ["certified_fresh", "fresh", "rotten"], "in": "query", "name": "critics", "type": "string"}, {"enum": ["theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"], "in": "query", "name": "affiliates", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-browse-tv": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-browse-tv", "method": "GET", "params": [{"description": "TV browse list: tv_series_browse", "enum": ["tv_series_browse"], "in": "query", "name": "list", "type": "string", "x-example": "tv_series_browse"}, {"description": "Sort value from browse/filters", "enum": ["popular", "newest", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"], "in": "query", "name": "sort", "type": "string", "x-example": "popular"}, {"description": "Comma-separated genre values from browse/filters", "enum": ["action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"], "in": "query", "name": "genres", "type": "string", "x-example": "action,drama"}, {"description": "Comma-separated content ratings from browse/filters", "enum": ["tvy", "tvy7", "tvg", "tvpg", "tv14", "tvma"], "in": "query", "name": "ratings", "type": "string", "x-example": "tv14"}, {"description": "Comma-separated Popcornmeter values from browse/filters", "enum": ["upright", "spilled"], "in": "query", "name": "audience", "type": "string", "x-example": "upright"}, {"description": "Comma-separated Tomatometer values from browse/filters", "enum": ["fresh", "rotten"], "in": "query", "name": "critics", "type": "string", "x-example": "fresh"}, {"description": "Comma-separated streaming/service values from browse/filters", "enum": ["theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"], "in": "query", "name": "affiliates", "type": "string", "x-example": "netflix"}, {"description": "Opaque next-page cursor returned in data.page_info.end_cursor", "in": "query", "name": "after", "type": "string", "x-example": "Mjk="}, {"description": "Rows to return, default 30 (one full page), max 30. The cursor always moves past the whole 30-row page, so keep the default when paging", "in": "query", "name": "limit", "type": "integer", "x-example": 30}], "path": "/rottentomatoes/browse/tv", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["tv_series_browse"], "in": "query", "name": "list", "type": "string"}, {"enum": ["popular", "newest", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"], "in": "query", "name": "genres", "type": "string"}, {"enum": ["tvy", "tvy7", "tvg", "tvpg", "tv14", "tvma"], "in": "query", "name": "ratings", "type": "string"}, {"enum": ["upright", "spilled"], "in": "query", "name": "audience", "type": "string"}, {"enum": ["fresh", "rotten"], "in": "query", "name": "critics", "type": "string"}, {"enum": ["theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"], "in": "query", "name": "affiliates", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-critic": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-critic", "method": "GET", "params": [{"description": "Rotten Tomatoes critic path: /critic/{slug}. /critics/{slug} (the form critics/authors returns) and /profiles/critic/{slug} are accepted too", "in": "query", "name": "path", "type": "string", "x-example": "/critic/mark-kermode"}, {"description": "Absolute https://www.rottentomatoes.com critic URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/critic/mark-kermode"}], "path": "/rottentomatoes/critic", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-critic-publications": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-critic-publications", "method": "GET", "params": [{"description": "Rotten Tomatoes critic path: /critic/{slug}. /critics/{slug} (the form critics/authors returns) and /profiles/critic/{slug} are accepted too", "in": "query", "name": "path", "type": "string", "x-example": "/critic/mark-kermode"}, {"description": "Absolute https://www.rottentomatoes.com critic URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/critic/mark-kermode"}], "path": "/rottentomatoes/critic/publications", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-critic-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-critic-reviews", "method": "GET", "params": [{"description": "Rotten Tomatoes critic path: /critic/{slug}. /critics/{slug} (the form critics/authors returns) and /profiles/critic/{slug} are accepted too", "in": "query", "name": "path", "type": "string", "x-example": "/critic/mark-kermode"}, {"description": "Absolute https://www.rottentomatoes.com critic URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/critic/mark-kermode"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk: the cursor is a page index times this value.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response, with the same limit. Lists can be paged through the available reviews.", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/critic/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-critics-authors": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-critics-authors", "method": "GET", "params": [{"description": "Directory letter. Omit when using search; default a.", "enum": ["#", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"], "in": "query", "name": "letter", "type": "string", "x-example": "a"}, {"description": "Search critics by name; cannot be combined with letter", "in": "query", "name": "search", "type": "string", "x-example": "Mae Abdulbaki"}, {"description": "Include the site's inactive critics list", "in": "query", "name": "inactive", "type": "boolean", "x-example": false}, {"description": "Opaque cursor from data.next_cursor", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}, {"description": "Opaque cursor from data.previous_cursor; cannot be combined with after", "in": "query", "name": "before", "type": "string", "x-example": "MA=="}, {"description": "Rows per page, default 100, range 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}], "path": "/rottentomatoes/critics/authors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["#", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"], "in": "query", "name": "letter", "type": "string"}, {"in": "query", "name": "search", "type": "string"}, {"in": "query", "name": "inactive", "type": "boolean"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "before", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-content": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-content", "method": "GET", "params": [{"description": "Editorial content type", "enum": ["article", "guide", "gallery", "hub-subpage", "non-rt-publication", "rt-hub", "how-to", "otg-article", "prev", "rt_poll", "pages"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "guide"}, {"description": "Optional text filter; maximum 200 bytes", "in": "query", "name": "query", "type": "string", "x-example": "horror"}, {"description": "One-based result page from 1 to 10000; default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page, default 20, range 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Optional editorial taxonomy; discover type support from /rottentomatoes/editorial/taxonomies", "enum": ["categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"], "in": "query", "name": "taxonomy", "type": "string", "x-example": "related-movie-id"}, {"description": "Comma-separated positive term IDs; required with taxonomy", "in": "query", "name": "term_ids", "type": "string", "x-example": "121877,121876"}, {"description": "Whether any or all selected terms must match; default OR", "enum": ["AND", "OR"], "in": "query", "name": "operator", "type": "string", "x-example": "OR"}, {"description": "For categories only, include child categories; default false", "in": "query", "name": "include_children", "type": "boolean", "x-example": false}], "path": "/rottentomatoes/editorial/content", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["article", "guide", "gallery", "hub-subpage", "non-rt-publication", "rt-hub", "how-to", "otg-article", "prev", "rt_poll", "pages"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"], "in": "query", "name": "taxonomy", "type": "string"}, {"in": "query", "name": "term_ids", "type": "string"}, {"enum": ["AND", "OR"], "in": "query", "name": "operator", "type": "string"}, {"in": "query", "name": "include_children", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-detail": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-detail", "method": "GET", "params": [{"description": "Discovered Editorial content path", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/guide/all-brad-pitt-movies-ranked-by-tomatometer/"}], "path": "/rottentomatoes/editorial/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-search": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-search", "method": "GET", "params": [{"description": "Editorial search text; maximum 200 bytes", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "horror"}, {"description": "One-based result page from 1 to 10000; default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page, default 10, range 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/rottentomatoes/editorial/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-section": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-section", "method": "GET", "params": [{"description": "Discovered editorial section path", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/countdown/"}, {"description": "One-based page, default 1", "in": "query", "name": "page", "type": "integer", "x-example": 2}], "path": "/rottentomatoes/editorial/section", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-taxonomies": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-taxonomies", "method": "GET", "params": [], "path": "/rottentomatoes/editorial/taxonomies", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-terms": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-terms", "method": "GET", "params": [{"description": "Editorial taxonomy value", "enum": ["categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"], "in": "query", "name": "taxonomy", "required": true, "type": "string", "x-example": "coauthors"}, {"description": "Optional term search; maximum 200 bytes", "in": "query", "name": "search", "type": "string", "x-example": "RT Staff"}, {"description": "One-based page, default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Terms per page, default 20, range 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "When true, omit terms with no assigned content", "in": "query", "name": "hide_empty", "type": "boolean", "x-example": true}, {"description": "Term sort direction", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string", "x-example": "desc"}, {"description": "Term sort key", "enum": ["id", "include", "name", "slug", "include_slugs", "term_group", "description", "count"], "in": "query", "name": "orderby", "type": "string", "x-example": "count"}, {"description": "Comma-separated positive term IDs to include", "in": "query", "name": "include", "type": "string", "x-example": "10732,10733"}, {"description": "Comma-separated positive term IDs to exclude", "in": "query", "name": "exclude", "type": "string", "x-example": "10733"}, {"description": "Optional term slug or comma-separated slugs", "in": "query", "name": "slug", "type": "string", "x-example": "cap-rt-staff"}, {"description": "Filter to terms assigned to this content record", "in": "query", "name": "post", "type": "integer", "x-example": 297765}, {"description": "Zero-based offset; accepted except for categories", "in": "query", "name": "offset", "type": "integer", "x-example": 100}, {"description": "Category parent ID; accepted only for categories", "in": "query", "name": "parent", "type": "integer", "x-example": 0}], "path": "/rottentomatoes/editorial/terms", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"], "in": "query", "name": "taxonomy", "required": true, "type": "string"}, {"in": "query", "name": "search", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "hide_empty", "type": "boolean"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"enum": ["id", "include", "name", "slug", "include_slugs", "term_group", "description", "count"], "in": "query", "name": "orderby", "type": "string"}, {"in": "query", "name": "include", "type": "string"}, {"in": "query", "name": "exclude", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "post", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "parent", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-types": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-types", "method": "GET", "params": [], "path": "/rottentomatoes/editorial/types", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "rottentomatoes-episode": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-episode", "method": "GET", "params": [{"description": "Rotten Tomatoes episode path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad/s01/e01"}, {"description": "Absolute https://www.rottentomatoes.com episode URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad/s01/e01"}], "path": "/rottentomatoes/episode", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-episode-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-episode-reviews", "method": "GET", "params": [{"description": "Rotten Tomatoes episode path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad/s01/e01"}, {"description": "Absolute https://www.rottentomatoes.com episode URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad/s01/e01"}, {"description": "Review list: critics (default), top-critics or audience.", "enum": ["critics", "top-critics", "audience"], "in": "query", "name": "type", "type": "string", "x-example": "critics"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk: the cursor is a page index times this value.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response, with the same limit. Critic cursors are base64 page indexes; audience cursors are opaque keyset values that should be passed back unchanged. The feed has no 500-review ceiling; browser fallback is capped at five pages.", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/episode/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["critics", "top-critics", "audience"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-movie": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-movie", "method": "GET", "params": [{"description": "Rotten Tomatoes movie path", "in": "query", "name": "path", "type": "string", "x-example": "/m/inception"}, {"description": "Absolute https://www.rottentomatoes.com movie URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/m/inception"}], "path": "/rottentomatoes/movie", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-movie-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-movie-reviews", "method": "GET", "params": [{"description": "Rotten Tomatoes movie path", "in": "query", "name": "path", "type": "string", "x-example": "/m/inception"}, {"description": "Absolute https://www.rottentomatoes.com movie URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/m/inception"}, {"description": "Review type: critics, top-critics, audience, verified-audience", "enum": ["critics", "top-critics", "audience", "verified-audience"], "in": "query", "name": "type", "type": "string", "x-example": "critics"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk: the critic cursor is a page index times this value.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response. Critic cursors are base64 page indexes; audience cursors are opaque keyset values that should be passed back unchanged. The feed has no 500-review ceiling; browser fallback is capped at five pages. Invalid cursors are rejected before upstream work.", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/movie/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["critics", "top-critics", "audience", "verified-audience"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-movie-videos": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-movie-videos", "method": "GET", "params": [{"description": "Rotten Tomatoes movie path", "in": "query", "name": "path", "type": "string", "x-example": "/m/clayface"}, {"description": "Absolute https://www.rottentomatoes.com movie URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/m/clayface"}], "path": "/rottentomatoes/movie/videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-movies": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-movies", "method": "GET", "params": [{"description": "Comma-separated Rotten Tomatoes ems_id values, 1 to 20", "in": "query", "name": "ids", "type": "string", "x-example": "d5639ed5-2dfe-44a3-8ed2-1cb3ea99855f"}, {"description": "Comma-separated Rotten Tomatoes movie paths or URLs, 1 to 20", "in": "query", "name": "paths", "type": "string", "x-example": "/m/clayface"}], "path": "/rottentomatoes/movies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "type": "string"}, {"in": "query", "name": "paths", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-person": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-person", "method": "GET", "params": [{"description": "Rotten Tomatoes person path", "in": "query", "name": "path", "type": "string", "x-example": "/celebrity/christopher_nolan"}, {"description": "Absolute https://www.rottentomatoes.com person URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/celebrity/christopher_nolan"}, {"description": "Filmography list to page: movie or tv. Omit to use the page's embedded first page.", "enum": ["movie", "tv"], "in": "query", "name": "media_type", "type": "string", "x-example": "movie"}, {"description": "Filmography sort order. Omit for newest.", "enum": ["newest", "oldest", "audience_highest", "audience_lowest", "critic_highest", "critic_lowest"], "in": "query", "name": "sort", "type": "string", "x-example": "newest"}, {"description": "Filmography pagination cursor: pass data.page_info.end_cursor from the previous response.", "in": "query", "name": "after", "type": "string", "x-example": "MjM="}, {"description": "Filmography page size. Defaults to 20; a value above 100 is lowered to 100; a negative value is rejected.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/rottentomatoes/person", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["movie", "tv"], "in": "query", "name": "media_type", "type": "string"}, {"enum": ["newest", "oldest", "audience_highest", "audience_lowest", "critic_highest", "critic_lowest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-publication": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-publication", "method": "GET", "params": [{"description": "Publication id: encrypted_publication_id or publication_id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "ld6ANN0Z"}], "path": "/rottentomatoes/publication", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-publication-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-publication-reviews", "method": "GET", "params": [{"description": "Publication id: encrypted_publication_id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "ld6ANN0Z"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/publication/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-search": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "inception"}, {"description": "Rows to return, default 10, max 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/rottentomatoes/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-season": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-season", "method": "GET", "params": [{"description": "Rotten Tomatoes season path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad/s01"}, {"description": "Absolute https://www.rottentomatoes.com season URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad/s01"}], "path": "/rottentomatoes/season", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-season-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-season-reviews", "method": "GET", "params": [{"description": "Rotten Tomatoes season path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad/s01"}, {"description": "Absolute https://www.rottentomatoes.com season URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad/s01"}, {"description": "Review list: critics (default), top-critics or audience.", "enum": ["critics", "top-critics", "audience"], "in": "query", "name": "type", "type": "string", "x-example": "critics"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk: the cursor is a page index times this value.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response. Critic cursors are base64 page indexes; audience cursors are opaque keyset values that should be passed back unchanged. The feed has no 500-review ceiling; browser fallback is capped at five pages.", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/season/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["critics", "top-critics", "audience"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-series": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-series", "method": "GET", "params": [{"description": "Rotten Tomatoes series path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad"}, {"description": "Absolute https://www.rottentomatoes.com series URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad"}], "path": "/rottentomatoes/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-sitemap-urls": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-sitemap-urls", "method": "GET", "params": [{"description": "Sitemap name returned by /rottentomatoes/sitemaps", "in": "query", "name": "name", "required": true, "type": "string", "x-example": "movie_0"}, {"description": "Zero-based offset, default 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}, {"description": "URLs to return, default 100, max 500", "in": "query", "name": "limit", "type": "integer", "x-example": 100}], "path": "/rottentomatoes/sitemap/urls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "name", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-sitemaps": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-sitemaps", "method": "GET", "params": [], "path": "/rottentomatoes/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-rottentomatoes-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function browse_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-browse-filters", $params, $responseType);
    }
    public function browse_movies(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-browse-movies", $params, $responseType);
    }
    public function browse_tv(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-browse-tv", $params, $responseType);
    }
    public function critic(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-critic", $params, $responseType);
    }
    public function critic_publications(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-critic-publications", $params, $responseType);
    }
    public function critic_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-critic-reviews", $params, $responseType);
    }
    public function critics_authors(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-critics-authors", $params, $responseType);
    }
    public function editorial_content(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-editorial-content", $params, $responseType);
    }
    public function editorial_detail(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-editorial-detail", $params, $responseType);
    }
    public function editorial_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-editorial-search", $params, $responseType);
    }
    public function editorial_section(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-editorial-section", $params, $responseType);
    }
    public function editorial_taxonomies(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-editorial-taxonomies", $params, $responseType);
    }
    public function editorial_terms(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-editorial-terms", $params, $responseType);
    }
    public function editorial_types(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-editorial-types", $params, $responseType);
    }
    public function episode(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-episode", $params, $responseType);
    }
    public function episode_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-episode-reviews", $params, $responseType);
    }
    public function movie(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-movie", $params, $responseType);
    }
    public function movie_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-movie-reviews", $params, $responseType);
    }
    public function movie_videos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-movie-videos", $params, $responseType);
    }
    public function movies(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-movies", $params, $responseType);
    }
    public function person(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-person", $params, $responseType);
    }
    public function publication(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-publication", $params, $responseType);
    }
    public function publication_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-publication-reviews", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-search", $params, $responseType);
    }
    public function season(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-season", $params, $responseType);
    }
    public function season_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-season-reviews", $params, $responseType);
    }
    public function series(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-series", $params, $responseType);
    }
    public function sitemap_urls(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-sitemap-urls", $params, $responseType);
    }
    public function sitemaps(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("rottentomatoes-sitemaps", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
