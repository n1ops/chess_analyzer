import requests

HEADERS = {
    "User-Agent": "chess-analyzer/1.0 (contact: local-dev)"
}

def fetch_last_rapid_games(username, limit=50):
    archives_url = f"https://api.chess.com/pub/player/{username}/games/archives"
    resp = requests.get(archives_url, headers=HEADERS, timeout=10)

    if resp.status_code != 200:
        raise RuntimeError(
            f"Failed to fetch archives for {username}. "
            f"HTTP {resp.status_code}"
        )

    try:
        archives = resp.json().get("archives", [])
    except ValueError:
        raise RuntimeError(
            "Chess.com API did not return JSON.\n"
            f"Response was:\n{resp.text[:300]}"
        )

    games = []

    for archive in reversed(archives):
        if len(games) >= limit:
            break

        month_resp = requests.get(archive, headers=HEADERS, timeout=10)
        if month_resp.status_code != 200:
            continue

        try:
            month_games = month_resp.json().get("games", [])
        except ValueError:
            continue

        for game in reversed(month_games):
            if game.get("time_class") == "rapid":
                games.append(game)
                if len(games) == limit:
                    break

    if not games:
        raise RuntimeError("No rapid games found.")

    return games
