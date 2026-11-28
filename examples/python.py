import os

from crawlora_rottentomatoes import RottenTomatoesClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with RottenTomatoesClient(api_key=api_key) as client:
    browse_filters = client.browse_filters()
    print('browse_filters', browse_filters)
    browse_movies = client.browse_movies(list='movies_in_theaters')
    print('browse_movies', browse_movies)
