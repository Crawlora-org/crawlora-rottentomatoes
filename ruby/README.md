# Crawlora Rotten Tomatoes API client for Ruby (`crawlora-rottentomatoes`)

This Ruby gem calls Crawlora's hosted Rotten Tomatoes API at `https://api.crawlora.net/api/v1`. It exposes 29 endpoints covering movie and TV discovery, browse filters, critic profiles, reviews, and title details; it does not call or scrape Rotten Tomatoes directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-ruby-pricing)

## Install

```ruby
gem "crawlora-rottentomatoes"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/rottentomatoes"

client = Crawlora::Rottentomatoes::Client.new
result = client.request("rottentomatoes-search", JSON.parse("{\"query\": \"sample\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 29 API operations.

```ruby
client = Crawlora::Rottentomatoes::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Rotten Tomatoes API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-rottentomatoes/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/rottentomatoes/browse/filters` | `rottentomatoes-browse-filters` | Rotten Tomatoes browse filter discovery |
| `GET` | `/rottentomatoes/browse/movies` | `rottentomatoes-browse-movies` | Rotten Tomatoes movie discovery rows |
| `GET` | `/rottentomatoes/browse/tv` | `rottentomatoes-browse-tv` | Rotten Tomatoes TV discovery rows |
| `GET` | `/rottentomatoes/critic` | `rottentomatoes-critic` | Rotten Tomatoes critic profile |
| `GET` | `/rottentomatoes/critic/publications` | `rottentomatoes-critic-publications` | Rotten Tomatoes critic publications |
| `GET` | `/rottentomatoes/critic/reviews` | `rottentomatoes-critic-reviews` | Rotten Tomatoes reviews by one critic |
| `GET` | `/rottentomatoes/critics/authors` | `rottentomatoes-critics-authors` | Rotten Tomatoes critic directory |
| `GET` | `/rottentomatoes/editorial/content` | `rottentomatoes-editorial-content` | Rotten Tomatoes editorial content listing |
| `GET` | `/rottentomatoes/editorial/detail` | `rottentomatoes-editorial-detail` | Rotten Tomatoes editorial article detail |
| `GET` | `/rottentomatoes/editorial/search` | `rottentomatoes-editorial-search` | Rotten Tomatoes editorial search |
| `GET` | `/rottentomatoes/editorial/section` | `rottentomatoes-editorial-section` | Rotten Tomatoes editorial section archive |
| `GET` | `/rottentomatoes/editorial/taxonomies` | `rottentomatoes-editorial-taxonomies` | Rotten Tomatoes editorial taxonomy discovery |
| `GET` | `/rottentomatoes/editorial/terms` | `rottentomatoes-editorial-terms` | Rotten Tomatoes editorial taxonomy terms |
| `GET` | `/rottentomatoes/editorial/types` | `rottentomatoes-editorial-types` | Rotten Tomatoes editorial content types |
| `GET` | `/rottentomatoes/episode` | `rottentomatoes-episode` | Rotten Tomatoes episode detail |
| `GET` | `/rottentomatoes/episode/reviews` | `rottentomatoes-episode-reviews` | Rotten Tomatoes TV episode critic reviews |
| `GET` | `/rottentomatoes/movie` | `rottentomatoes-movie` | Rotten Tomatoes movie detail |
| `GET` | `/rottentomatoes/movie/reviews` | `rottentomatoes-movie-reviews` | Rotten Tomatoes movie reviews |
| `GET` | `/rottentomatoes/movie/videos` | `rottentomatoes-movie-videos` | Rotten Tomatoes movie videos and trailers |
| `GET` | `/rottentomatoes/movies` | `rottentomatoes-movies` | Rotten Tomatoes movie details, several at once |
| `GET` | `/rottentomatoes/person` | `rottentomatoes-person` | Rotten Tomatoes person detail and filmography |
| `GET` | `/rottentomatoes/publication` | `rottentomatoes-publication` | Rotten Tomatoes publication profile |
| `GET` | `/rottentomatoes/publication/reviews` | `rottentomatoes-publication-reviews` | Rotten Tomatoes publication reviews |
| `GET` | `/rottentomatoes/search` | `rottentomatoes-search` | Rotten Tomatoes movie search |
| `GET` | `/rottentomatoes/season` | `rottentomatoes-season` | Rotten Tomatoes season detail |
| `GET` | `/rottentomatoes/season/reviews` | `rottentomatoes-season-reviews` | Rotten Tomatoes TV season critic reviews |
| `GET` | `/rottentomatoes/series` | `rottentomatoes-series` | Rotten Tomatoes series detail |
| `GET` | `/rottentomatoes/sitemap/urls` | `rottentomatoes-sitemap-urls` | Rotten Tomatoes sitemap URL page |
| `GET` | `/rottentomatoes/sitemaps` | `rottentomatoes-sitemaps` | Rotten Tomatoes sitemap discovery |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-rottentomatoes) for account setup, the API operation reference, and release history.
