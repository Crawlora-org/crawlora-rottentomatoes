# crawlora-rottentomatoes — Rotten Tomatoes API client for Python

Python client for Crawlora's hosted Rotten Tomatoes API. It exposes 29 API endpoints covering movie and TV discovery, browse filters, critic profiles, reviews, and title details. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-python-homepage); the package does not run a browser or scrape
Rotten Tomatoes locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Rotten Tomatoes or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-python-pricing)

## Install

```sh
python -m pip install crawlora-rottentomatoes
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_rottentomatoes import RottenTomatoesClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with RottenTomatoesClient(api_key=api_key) as client:
    result_1 = client.browse_filters()
    print(result_1)
    result_2 = client.browse_movies(list='movies_in_theaters')
    print(result_2)
```

The package also exports `Client` as an alias for `RottenTomatoesClient`. Operation
methods are available directly in snake_case and through the `rottentomatoes`
group. The async package client is `AsyncRottenTomatoesClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-rottentomatoes/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-rottentomatoes/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_rottentomatoes import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.browse_filters()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-rottentomatoes/blob/main/examples/python.py) for a complete usage example.

## Supported Rotten Tomatoes API endpoints

This package exposes every route below through direct snake_case methods and the `rottentomatoes` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-rottentomatoes/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
