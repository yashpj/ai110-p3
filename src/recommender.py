import csv
from typing import List, Dict, Tuple
from dataclasses import dataclass


@dataclass
class Song:
    """Represents a song and its audio attributes."""
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float


@dataclass
class UserProfile:
    """Represents a user's taste preferences."""
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool


def _score_song_obj(user: UserProfile, song: Song) -> Tuple[float, List[str]]:
    """Compute a weighted score and reasons for a Song object against a UserProfile."""
    score = 0.0
    reasons = []

    # Genre match: highest weight — genre is the strongest content signal
    if song.genre == user.favorite_genre:
        score += 2.0
        reasons.append("genre match (+2.0)")

    # Mood match: second-highest — emotional context matters for listening intent
    if song.mood == user.favorite_mood:
        score += 1.0
        reasons.append("mood match (+1.0)")

    # Energy proximity: continuous score up to +1.0
    energy_gap = abs(song.energy - user.target_energy)
    energy_score = round(max(0.0, 1.0 - energy_gap), 2)
    score += energy_score
    reasons.append(f"energy similarity (+{energy_score:.2f})")

    # Acousticness bonus: only applied when the user prefers acoustic sound
    if user.likes_acoustic:
        acoustic_score = round(song.acousticness * 0.5, 2)
        score += acoustic_score
        reasons.append(f"acousticness (+{acoustic_score:.2f})")

    return round(score, 2), reasons


class Recommender:
    """OOP interface for scoring and ranking songs against a UserProfile."""

    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Return the top-k songs ranked by weighted score for the given user."""
        scored = [
            (song, _score_song_obj(user, song)[0])
            for song in self.songs
        ]
        scored.sort(key=lambda x: x[1], reverse=True)
        return [song for song, _ in scored[:k]]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Return a human-readable explanation of why a song was recommended."""
        _, reasons = _score_song_obj(user, song)
        return "; ".join(reasons) if reasons else "No specific match found"


def load_songs(csv_path: str) -> List[Dict]:
    """Load songs from a CSV file and return a list of dicts with typed numeric fields."""
    songs = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["id"] = int(row["id"])
            row["energy"] = float(row["energy"])
            row["tempo_bpm"] = float(row["tempo_bpm"])
            row["valence"] = float(row["valence"])
            row["danceability"] = float(row["danceability"])
            row["acousticness"] = float(row["acousticness"])
            songs.append(row)
    return songs


def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, str]:
    """Score a single song dict against user preference dict; return (score, explanation)."""
    score = 0.0
    reasons = []

    if song["genre"] == user_prefs.get("genre", ""):
        score += 2.0
        reasons.append("genre match (+2.0)")

    if song["mood"] == user_prefs.get("mood", ""):
        score += 1.0
        reasons.append("mood match (+1.0)")

    energy_gap = abs(song["energy"] - user_prefs.get("energy", 0.5))
    energy_score = round(max(0.0, 1.0 - energy_gap), 2)
    score += energy_score
    reasons.append(f"energy similarity (+{energy_score:.2f})")

    if user_prefs.get("likes_acoustic", False):
        acoustic_score = round(song["acousticness"] * 0.5, 2)
        score += acoustic_score
        reasons.append(f"acousticness (+{acoustic_score:.2f})")

    return round(score, 2), "; ".join(reasons)


def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Rank all songs by score and return the top-k as (song, score, explanation) tuples."""
    scored = [
        (song, *score_song(user_prefs, song))
        for song in songs
    ]
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:k]
