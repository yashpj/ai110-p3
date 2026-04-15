"""
Command line runner for the Music Recommender Simulation.

Run with:
    python -m src.main
"""

from src.recommender import load_songs, recommend_songs

SEPARATOR = "-" * 50


def print_recommendations(profile_name: str, user_prefs: dict, songs: list, k: int = 5) -> None:
    """Print top-k recommendations for a named user profile."""
    print(f"\n{'=' * 50}")
    print(f"  Profile: {profile_name}")
    print(f"  Preferences: genre={user_prefs['genre']}, mood={user_prefs['mood']}, energy={user_prefs['energy']}")
    print(f"{'=' * 50}")

    recommendations = recommend_songs(user_prefs, songs, k=k)

    if not recommendations:
        print("  No recommendations found.")
        return

    for rank, (song, score, explanation) in enumerate(recommendations, start=1):
        print(f"\n  #{rank}  {song['title']}  —  {song['artist']}")
        print(f"       Genre: {song['genre']} | Mood: {song['mood']} | Energy: {song['energy']}")
        print(f"       Score: {score:.2f}")
        print(f"       Why:   {explanation}")


def main() -> None:
    songs = load_songs("data/songs.csv")
    print(f"Loaded {len(songs)} songs from catalog.\n")

    profiles = {
        "High-Energy Pop": {
            "genre": "pop",
            "mood": "happy",
            "energy": 0.8,
        },
        "Chill Lofi Study": {
            "genre": "lofi",
            "mood": "chill",
            "energy": 0.38,
            "likes_acoustic": True,
        },
        "Intense Rock": {
            "genre": "rock",
            "mood": "intense",
            "energy": 0.92,
        },
        "Acoustic Jazz Evening": {
            "genre": "jazz",
            "mood": "relaxed",
            "energy": 0.35,
            "likes_acoustic": True,
        },
    }

    for name, prefs in profiles.items():
        print_recommendations(name, prefs, songs, k=5)

    print(f"\n{'=' * 50}\n")


if __name__ == "__main__":
    main()
