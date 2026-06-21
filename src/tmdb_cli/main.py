import requests
import os
from dotenv import load_dotenv
import click

load_dotenv()
API_KEY = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"

ENDPOINTS = {
    "popular": "/movie/popular",
    "playing": "/movie/now_playing",
    "top": "/movie/top_rated",
    "upcoming": "/movie/upcoming",
}

@click.command()
@click.option('--type', '-t', 'movie_type', required=True, type=click.Choice(ENDPOINTS.keys()))
def call_tmdb(movie_type):
    endpoint = ENDPOINTS.get(movie_type)
    params = {
        "api_key": API_KEY,
        "language": "en-US",
        "page": 1,
    }

    try:
        response = requests.get(f"{BASE_URL}{endpoint}", params=params, timeout=5)
    except requests.exceptions.RequestException as e:
        click.echo(f"Network error: {e}")
        return
    except Exception as e:
        click.echo(f"Exception: {e}")
        return

    if response.status_code == 401:
        click.echo("Invalid API key. Check your .env file.")
        return
    elif response.status_code != 200:
        click.echo(f"TMDB API error: {response.status_code}")
        return

    data = response.json()
    results = data.get("results")
    for result in results[:10]:
        title = result.get("title")
        release_date = result.get("release_date")
        vote_average = result.get("vote_average")
        overview = result.get("overview") or ""
        overview_short = overview[:150] + "..." if len(overview) > 150 else overview

        click.echo(f"{title} ({release_date}) - ⭐ {round(vote_average, 1)}\n{overview_short}\n\n")

if __name__ == '__main__':
    call_tmdb()