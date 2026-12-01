# Crawlora Rotten Tomatoes API client for PHP (`crawlora/rottentomatoes`)

This PHP package calls Crawlora's hosted Rotten Tomatoes API at `https://api.crawlora.net/api/v1`. It exposes 29 endpoints covering movie and TV discovery, browse filters, critic profiles, reviews, and title details. It does not call or scrape Rotten Tomatoes directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-php-pricing)

## Install

```sh
composer require crawlora/rottentomatoes
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Rottentomatoes\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("rottentomatoes-search", ['query' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 29 API operations.

## Supported Rotten Tomatoes API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-rottentomatoes/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-rottentomatoes). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-rottentomatoes/blob/main/docs/usage.md).
