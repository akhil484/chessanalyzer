import requests

def get_pgn_from_url(game_url):
    """
    User pastes something like:
    https://www.chess.com/game/live/123456789
    We need the archive API instead — easier to just ask for username+month,
    or use the direct game callback endpoint.
    """
    game_id = game_url.rstrip("/").split("/")[-1]
    api_url = f"https://www.chess.com/callback/live/game/{game_id}"
    resp = requests.get(api_url, headers={"User-Agent": "chess-analyzer"})
    resp.raise_for_status()
    data = resp.json()
    return data["game"]["pgn"]


def get_pgn_by_username_and_id(username, year, month, game_id):
    url = f"https://api.chess.com/pub/player/{username}/games/{year}/{month:02d}"
    resp = requests.get(url, headers={"User-Agent": "chess-analyzer"})
    resp.raise_for_status()
    games = resp.json()["games"]

    for g in games:
        if game_id in g["url"]:
            return g["pgn"]  # this is guaranteed clean, standard PGN

    raise ValueError("Game not found in that month's archive")

def get_recent_games(username, year, month):
    url = f"https://api.chess.com/pub/player/{username}/games/{year}/{month:02d}"
    resp = requests.get(url, headers={"User-Agent": "chess-analyzer"})
    resp.raise_for_status()
    return resp.json()["games"]  # list of dicts, each with a "pgn" key