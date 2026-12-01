# Rotten Tomatoes clients for Crawlora

Official Crawlora client packages for the hosted Rotten Tomatoes API. Access 29 API endpoints covering movie and TV discovery, browse filters, critic profiles, reviews, and title details from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Rotten Tomatoes locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Rotten Tomatoes or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/rottentomatoes`](javascript/README.md)
- Python: [`crawlora-rottentomatoes`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-rottentomatoes`](go.mod)
- Ruby: [`crawlora-rottentomatoes`](ruby/README.md)
- Java: [`net.crawlora:crawlora-rottentomatoes:0.1.0`](java/README.md)
- PHP: [`crawlora/rottentomatoes`](php/README.md)
- Rust: [`crawlora-rottentomatoes`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 29 selected public Rotten Tomatoes API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
