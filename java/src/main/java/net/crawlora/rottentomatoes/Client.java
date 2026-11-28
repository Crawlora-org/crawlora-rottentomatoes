package net.crawlora.rottentomatoes;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Rotten Tomatoes endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 29;
    public static final List<String> OPERATION_IDS = List.of(
            "rottentomatoes-browse-filters",
            "rottentomatoes-browse-movies",
            "rottentomatoes-browse-tv",
            "rottentomatoes-critic",
            "rottentomatoes-critic-publications",
            "rottentomatoes-critic-reviews",
            "rottentomatoes-critics-authors",
            "rottentomatoes-editorial-content",
            "rottentomatoes-editorial-detail",
            "rottentomatoes-editorial-search",
            "rottentomatoes-editorial-section",
            "rottentomatoes-editorial-taxonomies",
            "rottentomatoes-editorial-terms",
            "rottentomatoes-editorial-types",
            "rottentomatoes-episode",
            "rottentomatoes-episode-reviews",
            "rottentomatoes-movie",
            "rottentomatoes-movie-reviews",
            "rottentomatoes-movie-videos",
            "rottentomatoes-movies",
            "rottentomatoes-person",
            "rottentomatoes-publication",
            "rottentomatoes-publication-reviews",
            "rottentomatoes-search",
            "rottentomatoes-season",
            "rottentomatoes-season-reviews",
            "rottentomatoes-series",
            "rottentomatoes-sitemap-urls",
            "rottentomatoes-sitemaps"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("rottentomatoes-browse-filters", new Operation("rottentomatoes-browse-filters", "GET", "/rottentomatoes/browse/filters", Map.ofEntries(Map.entry("list", new Param("list", "query", false, "string", List.of("movies_in_theaters", "movies_at_home", "movies_coming_soon", "tv_series_browse"), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-browse-movies", new Operation("rottentomatoes-browse-movies", "GET", "/rottentomatoes/browse/movies", Map.ofEntries(Map.entry("list", new Param("list", "query", false, "string", List.of("movies_in_theaters", "movies_at_home", "movies_coming_soon"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("popular", "newest", "top_box_office", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"), "csv")), Map.entry("genres", new Param("genres", "query", false, "string", List.of("action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"), "csv")), Map.entry("ratings", new Param("ratings", "query", false, "string", List.of("g", "pg", "pg_13", "r", "nc_17", "nr", "ur"), "csv")), Map.entry("audience", new Param("audience", "query", false, "string", List.of("verified_hot", "upright", "spilled"), "csv")), Map.entry("critics", new Param("critics", "query", false, "string", List.of("certified_fresh", "fresh", "rotten"), "csv")), Map.entry("affiliates", new Param("affiliates", "query", false, "string", List.of("theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-browse-tv", new Operation("rottentomatoes-browse-tv", "GET", "/rottentomatoes/browse/tv", Map.ofEntries(Map.entry("list", new Param("list", "query", false, "string", List.of("tv_series_browse"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("popular", "newest", "a_z", "critic_highest", "critic_lowest", "audience_highest", "audience_lowest"), "csv")), Map.entry("genres", new Param("genres", "query", false, "string", List.of("action", "adventure", "animation", "anime", "biography", "comedy", "crime", "documentary", "drama", "entertainment", "faith_and_spirituality", "fantasy", "game_show", "lgbtq", "health_and_wellness", "history", "holiday", "horror", "house_and_garden", "kids_and_family", "music", "musical", "mystery_and_thriller", "nature", "news", "reality", "romance", "sci_fi", "short", "soap", "special_interest", "sports", "stand_up", "talk_show", "travel", "variety", "war", "western"), "csv")), Map.entry("ratings", new Param("ratings", "query", false, "string", List.of("tvy", "tvy7", "tvg", "tvpg", "tv14", "tvma"), "csv")), Map.entry("audience", new Param("audience", "query", false, "string", List.of("upright", "spilled"), "csv")), Map.entry("critics", new Param("critics", "query", false, "string", List.of("fresh", "rotten"), "csv")), Map.entry("affiliates", new Param("affiliates", "query", false, "string", List.of("theaters", "fandango", "apple-tv-plus", "netflix", "prime-video", "disney-plus", "max", "peacock", "hulu", "paramount-plus", "amc-plus", "acorn-tv", "apple-tv"), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-critic", new Operation("rottentomatoes-critic", "GET", "/rottentomatoes/critic", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-critic-publications", new Operation("rottentomatoes-critic-publications", "GET", "/rottentomatoes/critic/publications", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-critic-reviews", new Operation("rottentomatoes-critic-reviews", "GET", "/rottentomatoes/critic/reviews", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-critics-authors", new Operation("rottentomatoes-critics-authors", "GET", "/rottentomatoes/critics/authors", Map.ofEntries(Map.entry("letter", new Param("letter", "query", false, "string", List.of("#", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"), "csv")), Map.entry("search", new Param("search", "query", false, "string", List.of(), "csv")), Map.entry("inactive", new Param("inactive", "query", false, "boolean", List.of(), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv")), Map.entry("before", new Param("before", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-editorial-content", new Operation("rottentomatoes-editorial-content", "GET", "/rottentomatoes/editorial/content", Map.ofEntries(Map.entry("type", new Param("type", "query", true, "string", List.of("article", "guide", "gallery", "hub-subpage", "non-rt-publication", "rt-hub", "how-to", "otg-article", "prev", "rt_poll", "pages"), "csv")), Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("taxonomy", new Param("taxonomy", "query", false, "string", List.of("categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"), "csv")), Map.entry("term_ids", new Param("term_ids", "query", false, "string", List.of(), "csv")), Map.entry("operator", new Param("operator", "query", false, "string", List.of("AND", "OR"), "csv")), Map.entry("include_children", new Param("include_children", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-editorial-detail", new Operation("rottentomatoes-editorial-detail", "GET", "/rottentomatoes/editorial/detail", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-editorial-search", new Operation("rottentomatoes-editorial-search", "GET", "/rottentomatoes/editorial/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-editorial-section", new Operation("rottentomatoes-editorial-section", "GET", "/rottentomatoes/editorial/section", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-editorial-taxonomies", new Operation("rottentomatoes-editorial-taxonomies", "GET", "/rottentomatoes/editorial/taxonomies", Map.of(), List.of("application/json")));
        operations.put("rottentomatoes-editorial-terms", new Operation("rottentomatoes-editorial-terms", "GET", "/rottentomatoes/editorial/terms", Map.ofEntries(Map.entry("taxonomy", new Param("taxonomy", "query", true, "string", List.of("categories", "tags", "related-movie-id", "related-tv-season-id", "related-tv-series-id", "related-tv-episode-id", "related-celebrity-id", "publication", "franchise", "coauthors"), "csv")), Map.entry("search", new Param("search", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("hide_empty", new Param("hide_empty", "query", false, "boolean", List.of(), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("orderby", new Param("orderby", "query", false, "string", List.of("id", "include", "name", "slug", "include_slugs", "term_group", "description", "count"), "csv")), Map.entry("include", new Param("include", "query", false, "string", List.of(), "csv")), Map.entry("exclude", new Param("exclude", "query", false, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("post", new Param("post", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("parent", new Param("parent", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-editorial-types", new Operation("rottentomatoes-editorial-types", "GET", "/rottentomatoes/editorial/types", Map.of(), List.of("application/json")));
        operations.put("rottentomatoes-episode", new Operation("rottentomatoes-episode", "GET", "/rottentomatoes/episode", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-episode-reviews", new Operation("rottentomatoes-episode-reviews", "GET", "/rottentomatoes/episode/reviews", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("critics", "top-critics", "audience"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-movie", new Operation("rottentomatoes-movie", "GET", "/rottentomatoes/movie", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-movie-reviews", new Operation("rottentomatoes-movie-reviews", "GET", "/rottentomatoes/movie/reviews", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("critics", "top-critics", "audience", "verified-audience"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-movie-videos", new Operation("rottentomatoes-movie-videos", "GET", "/rottentomatoes/movie/videos", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-movies", new Operation("rottentomatoes-movies", "GET", "/rottentomatoes/movies", Map.ofEntries(Map.entry("ids", new Param("ids", "query", false, "string", List.of(), "csv")), Map.entry("paths", new Param("paths", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-person", new Operation("rottentomatoes-person", "GET", "/rottentomatoes/person", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv")), Map.entry("media_type", new Param("media_type", "query", false, "string", List.of("movie", "tv"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("newest", "oldest", "audience_highest", "audience_lowest", "critic_highest", "critic_lowest"), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-publication", new Operation("rottentomatoes-publication", "GET", "/rottentomatoes/publication", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-publication-reviews", new Operation("rottentomatoes-publication-reviews", "GET", "/rottentomatoes/publication/reviews", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-search", new Operation("rottentomatoes-search", "GET", "/rottentomatoes/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-season", new Operation("rottentomatoes-season", "GET", "/rottentomatoes/season", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-season-reviews", new Operation("rottentomatoes-season-reviews", "GET", "/rottentomatoes/season/reviews", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("critics", "top-critics", "audience"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-series", new Operation("rottentomatoes-series", "GET", "/rottentomatoes/series", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-sitemap-urls", new Operation("rottentomatoes-sitemap-urls", "GET", "/rottentomatoes/sitemap/urls", Map.ofEntries(Map.entry("name", new Param("name", "query", true, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("rottentomatoes-sitemaps", new Operation("rottentomatoes-sitemaps", "GET", "/rottentomatoes/sitemaps", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Rotten Tomatoes operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object browseFilters(Map<String, ?> params) { return request("rottentomatoes-browse-filters", params); }
    public Object browseMovies(Map<String, ?> params) { return request("rottentomatoes-browse-movies", params); }
    public Object browseTv(Map<String, ?> params) { return request("rottentomatoes-browse-tv", params); }
    public Object critic(Map<String, ?> params) { return request("rottentomatoes-critic", params); }
    public Object criticPublications(Map<String, ?> params) { return request("rottentomatoes-critic-publications", params); }
    public Object criticReviews(Map<String, ?> params) { return request("rottentomatoes-critic-reviews", params); }
    public Object criticsAuthors(Map<String, ?> params) { return request("rottentomatoes-critics-authors", params); }
    public Object editorialContent(Map<String, ?> params) { return request("rottentomatoes-editorial-content", params); }
    public Object editorialDetail(Map<String, ?> params) { return request("rottentomatoes-editorial-detail", params); }
    public Object editorialSearch(Map<String, ?> params) { return request("rottentomatoes-editorial-search", params); }
    public Object editorialSection(Map<String, ?> params) { return request("rottentomatoes-editorial-section", params); }
    public Object editorialTaxonomies(Map<String, ?> params) { return request("rottentomatoes-editorial-taxonomies", params); }
    public Object editorialTerms(Map<String, ?> params) { return request("rottentomatoes-editorial-terms", params); }
    public Object editorialTypes(Map<String, ?> params) { return request("rottentomatoes-editorial-types", params); }
    public Object episode(Map<String, ?> params) { return request("rottentomatoes-episode", params); }
    public Object episodeReviews(Map<String, ?> params) { return request("rottentomatoes-episode-reviews", params); }
    public Object movie(Map<String, ?> params) { return request("rottentomatoes-movie", params); }
    public Object movieReviews(Map<String, ?> params) { return request("rottentomatoes-movie-reviews", params); }
    public Object movieVideos(Map<String, ?> params) { return request("rottentomatoes-movie-videos", params); }
    public Object movies(Map<String, ?> params) { return request("rottentomatoes-movies", params); }
    public Object person(Map<String, ?> params) { return request("rottentomatoes-person", params); }
    public Object publication(Map<String, ?> params) { return request("rottentomatoes-publication", params); }
    public Object publicationReviews(Map<String, ?> params) { return request("rottentomatoes-publication-reviews", params); }
    public Object search(Map<String, ?> params) { return request("rottentomatoes-search", params); }
    public Object season(Map<String, ?> params) { return request("rottentomatoes-season", params); }
    public Object seasonReviews(Map<String, ?> params) { return request("rottentomatoes-season-reviews", params); }
    public Object series(Map<String, ?> params) { return request("rottentomatoes-series", params); }
    public Object sitemapUrls(Map<String, ?> params) { return request("rottentomatoes-sitemap-urls", params); }
    public Object sitemaps(Map<String, ?> params) { return request("rottentomatoes-sitemaps", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
