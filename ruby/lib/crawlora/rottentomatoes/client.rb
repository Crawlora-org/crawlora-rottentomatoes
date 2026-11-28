require "json"
require "net/http"
require "uri"

module Crawlora
  module Rottentomatoes
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"rottentomatoes-browse-filters": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-browse-filters", "method": "GET", "params": [{"description": "Browse list: movies_in_theaters, movies_at_home, movies_coming_soon, tv_series_browse", "enum": ["movies_in_theaters", "movies_at_home", "movies_coming_soon", "tv_series_browse"], "in": "query", "name": "list", "type": "string", "x-example": "movies_in_theaters"}], "path": "/rottentomatoes/browse/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["movies_in_theaters", "movies_at_home", "movies_coming_soon", "tv_series_browse"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-browse-movies": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-browse-movies", "method": "GET", "params": [{"description": "Movie browse list: movies_in_theaters, movies_at_home, movies_coming_soon", "enum": ["movies_in_theaters", "movies_at_home", "movies_coming_soon"], "in": "query", "name": "list", "type": "string", "x-example": "movies_in_theaters"}, {"description": "Sort value from the selected list's browse/filters response", "enum": ["popular", "newest", "top_box_office", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"], "in": "query", "name": "sort", "type": "string", "x-example": "popular"}, {"description": "Comma-separated genre values from browse/filters", "enum": ["action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"], "in": "query", "name": "genres", "type": "string", "x-example": "action,drama"}, {"description": "Comma-separated content ratings from browse/filters", "enum": ["g", "pg", "pg_13", "r", "nc_17", "nr", "ur"], "in": "query", "name": "ratings", "type": "string", "x-example": "pg_13"}, {"description": "Comma-separated Popcornmeter values from browse/filters", "enum": ["verified_hot", "upright", "spilled"], "in": "query", "name": "audience", "type": "string", "x-example": "upright"}, {"description": "Comma-separated Tomatometer values from browse/filters", "enum": ["certified_fresh", "fresh", "rotten"], "in": "query", "name": "critics", "type": "string", "x-example": "certified_fresh"}, {"description": "Comma-separated streaming/service values from browse/filters", "enum": ["theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"], "in": "query", "name": "affiliates", "type": "string", "x-example": "netflix"}, {"description": "Opaque next-page cursor returned in data.page_info.end_cursor", "in": "query", "name": "after", "type": "string", "x-example": "Mjk="}, {"description": "Rows to return, default 30 (one full page), max 30. The cursor always moves past the whole 30-row page, so keep the default when paging", "in": "query", "name": "limit", "type": "integer", "x-example": 30}], "path": "/rottentomatoes/browse/movies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["movies_in_theaters", "movies_at_home", "movies_coming_soon"], "in": "query", "name": "list", "type": "string"}, {"enum": ["popular", "newest", "top_box_office", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"], "in": "query", "name": "genres", "type": "string"}, {"enum": ["g", "pg", "pg_13", "r", "nc_17", "nr", "ur"], "in": "query", "name": "ratings", "type": "string"}, {"enum": ["verified_hot", "upright", "spilled"], "in": "query", "name": "audience", "type": "string"}, {"enum": ["certified_fresh", "fresh", "rotten"], "in": "query", "name": "critics", "type": "string"}, {"enum": ["theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"], "in": "query", "name": "affiliates", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-browse-tv": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-browse-tv", "method": "GET", "params": [{"description": "TV browse list: tv_series_browse", "enum": ["tv_series_browse"], "in": "query", "name": "list", "type": "string", "x-example": "tv_series_browse"}, {"description": "Sort value from browse/filters", "enum": ["popular", "newest", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"], "in": "query", "name": "sort", "type": "string", "x-example": "popular"}, {"description": "Comma-separated genre values from browse/filters", "enum": ["action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"], "in": "query", "name": "genres", "type": "string", "x-example": "action,drama"}, {"description": "Comma-separated content ratings from browse/filters", "enum": ["tvy", "tvy7", "tvg", "tvpg", "tv14", "tvma"], "in": "query", "name": "ratings", "type": "string", "x-example": "tv14"}, {"description": "Comma-separated Popcornmeter values from browse/filters", "enum": ["upright", "spilled"], "in": "query", "name": "audience", "type": "string", "x-example": "upright"}, {"description": "Comma-separated Tomatometer values from browse/filters", "enum": ["fresh", "rotten"], "in": "query", "name": "critics", "type": "string", "x-example": "fresh"}, {"description": "Comma-separated streaming/service values from browse/filters", "enum": ["theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"], "in": "query", "name": "affiliates", "type": "string", "x-example": "netflix"}, {"description": "Opaque next-page cursor returned in data.page_info.end_cursor", "in": "query", "name": "after", "type": "string", "x-example": "Mjk="}, {"description": "Rows to return, default 30 (one full page), max 30. The cursor always moves past the whole 30-row page, so keep the default when paging", "in": "query", "name": "limit", "type": "integer", "x-example": 30}], "path": "/rottentomatoes/browse/tv", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["tv_series_browse"], "in": "query", "name": "list", "type": "string"}, {"enum": ["popular", "newest", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"], "in": "query", "name": "genres", "type": "string"}, {"enum": ["tvy", "tvy7", "tvg", "tvpg", "tv14", "tvma"], "in": "query", "name": "ratings", "type": "string"}, {"enum": ["upright", "spilled"], "in": "query", "name": "audience", "type": "string"}, {"enum": ["fresh", "rotten"], "in": "query", "name": "critics", "type": "string"}, {"enum": ["theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"], "in": "query", "name": "affiliates", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-critic": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-critic", "method": "GET", "params": [{"description": "Rotten Tomatoes critic path: /critic/{slug}. /critics/{slug} (the form critics/authors returns) and /profiles/critic/{slug} are accepted too", "in": "query", "name": "path", "type": "string", "x-example": "/critic/mark-kermode"}, {"description": "Absolute https://www.rottentomatoes.com critic URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/critic/mark-kermode"}], "path": "/rottentomatoes/critic", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-critic-publications": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-critic-publications", "method": "GET", "params": [{"description": "Rotten Tomatoes critic path: /critic/{slug}. /critics/{slug} (the form critics/authors returns) and /profiles/critic/{slug} are accepted too", "in": "query", "name": "path", "type": "string", "x-example": "/critic/mark-kermode"}, {"description": "Absolute https://www.rottentomatoes.com critic URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/critic/mark-kermode"}], "path": "/rottentomatoes/critic/publications", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-critic-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-critic-reviews", "method": "GET", "params": [{"description": "Rotten Tomatoes critic path: /critic/{slug}. /critics/{slug} (the form critics/authors returns) and /profiles/critic/{slug} are accepted too", "in": "query", "name": "path", "type": "string", "x-example": "/critic/mark-kermode"}, {"description": "Absolute https://www.rottentomatoes.com critic URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/critic/mark-kermode"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk: the cursor is a page index times this value.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response, with the same limit. Lists can be paged through the available reviews.", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/critic/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-critics-authors": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-critics-authors", "method": "GET", "params": [{"description": "Directory letter. Omit when using search; default a.", "enum": ["#", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"], "in": "query", "name": "letter", "type": "string", "x-example": "a"}, {"description": "Search critics by name; cannot be combined with letter", "in": "query", "name": "search", "type": "string", "x-example": "Mae Abdulbaki"}, {"description": "Include the site's inactive critics list", "in": "query", "name": "inactive", "type": "boolean", "x-example": false}, {"description": "Opaque cursor from data.next_cursor", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}, {"description": "Opaque cursor from data.previous_cursor; cannot be combined with after", "in": "query", "name": "before", "type": "string", "x-example": "MA=="}, {"description": "Rows per page, default 100, range 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}], "path": "/rottentomatoes/critics/authors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["#", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"], "in": "query", "name": "letter", "type": "string"}, {"in": "query", "name": "search", "type": "string"}, {"in": "query", "name": "inactive", "type": "boolean"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "before", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-content": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-content", "method": "GET", "params": [{"description": "Editorial content type", "enum": ["article", "guide", "gallery", "hub-subpage", "non-rt-publication", "rt-hub", "how-to", "otg-article", "prev", "rt_poll", "pages"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "guide"}, {"description": "Optional text filter; maximum 200 bytes", "in": "query", "name": "query", "type": "string", "x-example": "horror"}, {"description": "One-based result page from 1 to 10000; default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page, default 20, range 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Optional editorial taxonomy; discover type support from /rottentomatoes/editorial/taxonomies", "enum": ["categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"], "in": "query", "name": "taxonomy", "type": "string", "x-example": "related-movie-id"}, {"description": "Comma-separated positive term IDs; required with taxonomy", "in": "query", "name": "term_ids", "type": "string", "x-example": "121877,121876"}, {"description": "Whether any or all selected terms must match; default OR", "enum": ["AND", "OR"], "in": "query", "name": "operator", "type": "string", "x-example": "OR"}, {"description": "For categories only, include child categories; default false", "in": "query", "name": "include_children", "type": "boolean", "x-example": false}], "path": "/rottentomatoes/editorial/content", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["article", "guide", "gallery", "hub-subpage", "non-rt-publication", "rt-hub", "how-to", "otg-article", "prev", "rt_poll", "pages"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"], "in": "query", "name": "taxonomy", "type": "string"}, {"in": "query", "name": "term_ids", "type": "string"}, {"enum": ["AND", "OR"], "in": "query", "name": "operator", "type": "string"}, {"in": "query", "name": "include_children", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-detail": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-detail", "method": "GET", "params": [{"description": "Discovered Editorial content path", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/guide/all-brad-pitt-movies-ranked-by-tomatometer/"}], "path": "/rottentomatoes/editorial/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-search": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-search", "method": "GET", "params": [{"description": "Editorial search text; maximum 200 bytes", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "horror"}, {"description": "One-based result page from 1 to 10000; default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page, default 10, range 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/rottentomatoes/editorial/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-section": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-section", "method": "GET", "params": [{"description": "Discovered editorial section path", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/countdown/"}, {"description": "One-based page, default 1", "in": "query", "name": "page", "type": "integer", "x-example": 2}], "path": "/rottentomatoes/editorial/section", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-taxonomies": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-taxonomies", "method": "GET", "params": [], "path": "/rottentomatoes/editorial/taxonomies", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-terms": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-terms", "method": "GET", "params": [{"description": "Editorial taxonomy value", "enum": ["categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"], "in": "query", "name": "taxonomy", "required": true, "type": "string", "x-example": "coauthors"}, {"description": "Optional term search; maximum 200 bytes", "in": "query", "name": "search", "type": "string", "x-example": "RT Staff"}, {"description": "One-based page, default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Terms per page, default 20, range 1 to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "When true, omit terms with no assigned content", "in": "query", "name": "hide_empty", "type": "boolean", "x-example": true}, {"description": "Term sort direction", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string", "x-example": "desc"}, {"description": "Term sort key", "enum": ["id", "include", "name", "slug", "include_slugs", "term_group", "description", "count"], "in": "query", "name": "orderby", "type": "string", "x-example": "count"}, {"description": "Comma-separated positive term IDs to include", "in": "query", "name": "include", "type": "string", "x-example": "10732,10733"}, {"description": "Comma-separated positive term IDs to exclude", "in": "query", "name": "exclude", "type": "string", "x-example": "10733"}, {"description": "Optional term slug or comma-separated slugs", "in": "query", "name": "slug", "type": "string", "x-example": "cap-rt-staff"}, {"description": "Filter to terms assigned to this content record", "in": "query", "name": "post", "type": "integer", "x-example": 297765}, {"description": "Zero-based offset; accepted except for categories", "in": "query", "name": "offset", "type": "integer", "x-example": 100}, {"description": "Category parent ID; accepted only for categories", "in": "query", "name": "parent", "type": "integer", "x-example": 0}], "path": "/rottentomatoes/editorial/terms", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"], "in": "query", "name": "taxonomy", "required": true, "type": "string"}, {"in": "query", "name": "search", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "hide_empty", "type": "boolean"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"enum": ["id", "include", "name", "slug", "include_slugs", "term_group", "description", "count"], "in": "query", "name": "orderby", "type": "string"}, {"in": "query", "name": "include", "type": "string"}, {"in": "query", "name": "exclude", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "post", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "parent", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-editorial-types": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-editorial-types", "method": "GET", "params": [], "path": "/rottentomatoes/editorial/types", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "rottentomatoes-episode": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-episode", "method": "GET", "params": [{"description": "Rotten Tomatoes episode path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad/s01/e01"}, {"description": "Absolute https://www.rottentomatoes.com episode URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad/s01/e01"}], "path": "/rottentomatoes/episode", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-episode-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-episode-reviews", "method": "GET", "params": [{"description": "Rotten Tomatoes episode path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad/s01/e01"}, {"description": "Absolute https://www.rottentomatoes.com episode URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad/s01/e01"}, {"description": "Review list: critics (default), top-critics or audience.", "enum": ["critics", "top-critics", "audience"], "in": "query", "name": "type", "type": "string", "x-example": "critics"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk: the cursor is a page index times this value.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response, with the same limit. Critic cursors are base64 page indexes; audience cursors are opaque keyset values that should be passed back unchanged. The feed has no 500-review ceiling; browser fallback is capped at five pages.", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/episode/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["critics", "top-critics", "audience"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-movie": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-movie", "method": "GET", "params": [{"description": "Rotten Tomatoes movie path", "in": "query", "name": "path", "type": "string", "x-example": "/m/inception"}, {"description": "Absolute https://www.rottentomatoes.com movie URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/m/inception"}], "path": "/rottentomatoes/movie", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-movie-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-movie-reviews", "method": "GET", "params": [{"description": "Rotten Tomatoes movie path", "in": "query", "name": "path", "type": "string", "x-example": "/m/inception"}, {"description": "Absolute https://www.rottentomatoes.com movie URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/m/inception"}, {"description": "Review type: critics, top-critics, audience, verified-audience", "enum": ["critics", "top-critics", "audience", "verified-audience"], "in": "query", "name": "type", "type": "string", "x-example": "critics"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk: the critic cursor is a page index times this value.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response. Critic cursors are base64 page indexes; audience cursors are opaque keyset values that should be passed back unchanged. The feed has no 500-review ceiling; browser fallback is capped at five pages. Invalid cursors are rejected before upstream work.", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/movie/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["critics", "top-critics", "audience", "verified-audience"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-movie-videos": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-movie-videos", "method": "GET", "params": [{"description": "Rotten Tomatoes movie path", "in": "query", "name": "path", "type": "string", "x-example": "/m/clayface"}, {"description": "Absolute https://www.rottentomatoes.com movie URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/m/clayface"}], "path": "/rottentomatoes/movie/videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-movies": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-movies", "method": "GET", "params": [{"description": "Comma-separated Rotten Tomatoes ems_id values, 1 to 20", "in": "query", "name": "ids", "type": "string", "x-example": "d5639ed5-2dfe-44a3-8ed2-1cb3ea99855f"}, {"description": "Comma-separated Rotten Tomatoes movie paths or URLs, 1 to 20", "in": "query", "name": "paths", "type": "string", "x-example": "/m/clayface"}], "path": "/rottentomatoes/movies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "type": "string"}, {"in": "query", "name": "paths", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-person": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-person", "method": "GET", "params": [{"description": "Rotten Tomatoes person path", "in": "query", "name": "path", "type": "string", "x-example": "/celebrity/christopher_nolan"}, {"description": "Absolute https://www.rottentomatoes.com person URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/celebrity/christopher_nolan"}, {"description": "Filmography list to page: movie or tv. Omit to use the page's embedded first page.", "enum": ["movie", "tv"], "in": "query", "name": "media_type", "type": "string", "x-example": "movie"}, {"description": "Filmography sort order. Omit for newest.", "enum": ["newest", "oldest", "audience_highest", "audience_lowest", "critic_highest", "critic_lowest"], "in": "query", "name": "sort", "type": "string", "x-example": "newest"}, {"description": "Filmography pagination cursor: pass data.page_info.end_cursor from the previous response.", "in": "query", "name": "after", "type": "string", "x-example": "MjM="}, {"description": "Filmography page size. Defaults to 20; a value above 100 is lowered to 100; a negative value is rejected.", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/rottentomatoes/person", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["movie", "tv"], "in": "query", "name": "media_type", "type": "string"}, {"enum": ["newest", "oldest", "audience_highest", "audience_lowest", "critic_highest", "critic_lowest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-publication": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-publication", "method": "GET", "params": [{"description": "Publication id: encrypted_publication_id or publication_id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "ld6ANN0Z"}], "path": "/rottentomatoes/publication", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-publication-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-publication-reviews", "method": "GET", "params": [{"description": "Publication id: encrypted_publication_id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "ld6ANN0Z"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/publication/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-search": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "inception"}, {"description": "Rows to return, default 10, max 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/rottentomatoes/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-season": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-season", "method": "GET", "params": [{"description": "Rotten Tomatoes season path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad/s01"}, {"description": "Absolute https://www.rottentomatoes.com season URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad/s01"}], "path": "/rottentomatoes/season", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-season-reviews": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-season-reviews", "method": "GET", "params": [{"description": "Rotten Tomatoes season path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad/s01"}, {"description": "Absolute https://www.rottentomatoes.com season URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad/s01"}, {"description": "Review list: critics (default), top-critics or audience.", "enum": ["critics", "top-critics", "audience"], "in": "query", "name": "type", "type": "string", "x-example": "critics"}, {"description": "Reviews per page, default 10, max 20. Keep it the same on every page of one walk: the cursor is a page index times this value.", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Pagination cursor: pass data.page_info.end_cursor from the previous response. Critic cursors are base64 page indexes; audience cursors are opaque keyset values that should be passed back unchanged. The feed has no 500-review ceiling; browser fallback is capped at five pages.", "in": "query", "name": "after", "type": "string", "x-example": "MQ=="}], "path": "/rottentomatoes/season/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["critics", "top-critics", "audience"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-series": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-series", "method": "GET", "params": [{"description": "Rotten Tomatoes series path", "in": "query", "name": "path", "type": "string", "x-example": "/tv/breaking_bad"}, {"description": "Absolute https://www.rottentomatoes.com series URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.rottentomatoes.com/tv/breaking_bad"}], "path": "/rottentomatoes/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-sitemap-urls": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-sitemap-urls", "method": "GET", "params": [{"description": "Sitemap name returned by /rottentomatoes/sitemaps", "in": "query", "name": "name", "required": true, "type": "string", "x-example": "movie_0"}, {"description": "Zero-based offset, default 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}, {"description": "URLs to return, default 100, max 500", "in": "query", "name": "limit", "type": "integer", "x-example": 100}], "path": "/rottentomatoes/sitemap/urls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "name", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "rottentomatoes-sitemaps": {"bodyParam": null, "bodyRequired": false, "id": "rottentomatoes-sitemaps", "method": "GET", "params": [], "path": "/rottentomatoes/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["rottentomatoes-browse-filters", "rottentomatoes-browse-movies", "rottentomatoes-browse-tv", "rottentomatoes-critic", "rottentomatoes-critic-publications", "rottentomatoes-critic-reviews", "rottentomatoes-critics-authors", "rottentomatoes-editorial-content", "rottentomatoes-editorial-detail", "rottentomatoes-editorial-search", "rottentomatoes-editorial-section", "rottentomatoes-editorial-taxonomies", "rottentomatoes-editorial-terms", "rottentomatoes-editorial-types", "rottentomatoes-episode", "rottentomatoes-episode-reviews", "rottentomatoes-movie", "rottentomatoes-movie-reviews", "rottentomatoes-movie-videos", "rottentomatoes-movies", "rottentomatoes-person", "rottentomatoes-publication", "rottentomatoes-publication-reviews", "rottentomatoes-search", "rottentomatoes-season", "rottentomatoes-season-reviews", "rottentomatoes-series", "rottentomatoes-sitemap-urls", "rottentomatoes-sitemaps"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-rottentomatoes-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('browse_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-browse-filters', params, response_type: response_type)
      end
      define_method('browse_movies') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-browse-movies', params, response_type: response_type)
      end
      define_method('browse_tv') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-browse-tv', params, response_type: response_type)
      end
      define_method('critic') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-critic', params, response_type: response_type)
      end
      define_method('critic_publications') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-critic-publications', params, response_type: response_type)
      end
      define_method('critic_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-critic-reviews', params, response_type: response_type)
      end
      define_method('critics_authors') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-critics-authors', params, response_type: response_type)
      end
      define_method('editorial_content') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-editorial-content', params, response_type: response_type)
      end
      define_method('editorial_detail') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-editorial-detail', params, response_type: response_type)
      end
      define_method('editorial_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-editorial-search', params, response_type: response_type)
      end
      define_method('editorial_section') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-editorial-section', params, response_type: response_type)
      end
      define_method('editorial_taxonomies') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-editorial-taxonomies', params, response_type: response_type)
      end
      define_method('editorial_terms') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-editorial-terms', params, response_type: response_type)
      end
      define_method('editorial_types') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-editorial-types', params, response_type: response_type)
      end
      define_method('episode') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-episode', params, response_type: response_type)
      end
      define_method('episode_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-episode-reviews', params, response_type: response_type)
      end
      define_method('movie') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-movie', params, response_type: response_type)
      end
      define_method('movie_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-movie-reviews', params, response_type: response_type)
      end
      define_method('movie_videos') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-movie-videos', params, response_type: response_type)
      end
      define_method('movies') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-movies', params, response_type: response_type)
      end
      define_method('person') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-person', params, response_type: response_type)
      end
      define_method('publication') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-publication', params, response_type: response_type)
      end
      define_method('publication_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-publication-reviews', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-search', params, response_type: response_type)
      end
      define_method('season') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-season', params, response_type: response_type)
      end
      define_method('season_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-season-reviews', params, response_type: response_type)
      end
      define_method('series') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-series', params, response_type: response_type)
      end
      define_method('sitemap_urls') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-sitemap-urls', params, response_type: response_type)
      end
      define_method('sitemaps') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('rottentomatoes-sitemaps', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
