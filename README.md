# TMDB CLI Tool

A simple command-line tool to fetch and display popular, top-rated, upcoming,
and now-playing movies from [The Movie Database (TMDB)](https://www.themoviedb.org/) API.

## Prerequisites

- Python 3.10+
- [Poetry](https://python-poetry.org/docs/#installation)
- A TMDB API key — sign up for free at [themoviedb.org](https://www.themoviedb.org/settings/api)

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/tmdb-cli.git
   cd tmdb-cli
   ```

2. Install dependencies:
   ```bash
   poetry install
   ```

3. Create a `.env` file in the project root (copy `.env.example`):
   ```bash
   cp .env.example .env
   ```
   Then add your TMDB API key:
   ```
   TMDB_API_KEY=your_api_key_here
   ```

## Usage

Run the CLI with the `--type` (or `-t`) flag to choose a movie category:

```bash
poetry run tmdb-app --type popular
poetry run tmdb-app --type playing
poetry run tmdb-app --type top
poetry run tmdb-app --type upcoming
```

If you've activated the Poetry shell (`poetry shell`), you can drop the
`poetry run` prefix:

```bash
tmdb-app -t popular
```

### Available `--type` values

| Value     | TMDB Category   |
|-----------|------------------|
| `popular` | Popular movies   |
| `playing` | Now playing      |
| `top`     | Top rated        |
| `upcoming`| Upcoming         |

## Example Output

```
Toy Story 5 (2026-06-17) - ⭐ 7.4
When Bonnie receives a Lilypad tablet as a gift and becomes obsessed,
Buzz, Woody, Jessie and the rest of the gang's jobs become exponentially
harder when they have to go head to head with the all-new threat...

The Shawshank Redemption (1994-09-23) - ⭐ 8.7
Imprisoned in the 1940s for the double murder of his wife and her lover,
upstanding banker Andy Dufresne begins a new life at the Shawshank prison...
```

## Limitations

- Only fetches page 1 of results from TMDB (no pagination support yet)
- Output is capped at the top 10 results per category
- No local caching — every run hits the TMDB API directly
- Language is hardcoded to `en-US`

## Error Handling

- Invalid `--type` values are rejected automatically before any API call is made
- Network failures (timeouts, connection errors) are caught and reported without a stack trace
- An invalid or missing TMDB API key returns a clear message instead of a raw HTTP error

## License

MIT
