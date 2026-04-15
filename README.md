# Music Recommender Simulation

## Project Summary

This project simulates a content-based music recommendation system inspired by how platforms like Spotify surface personalized tracks. Instead of tracking listening history across millions of users, the system uses a small catalog of 20 songs and a user "taste profile" to compute a weighted relevance score for each track. The top-scored songs become the recommendation.

The system demonstrates that even a simple scoring rule — matching genre, mood, and energy level — can produce intuitively correct suggestions, and that the same logic also reveals real-world problems like filter bubbles and genre imbalance.

---

## How The System Works

### Song Features Used

Each `Song` object stores ten attributes loaded directly from `data/songs.csv`:

| Field | Type | What it captures |
|---|---|---|
| `genre` | string | Broad style category (pop, lofi, rock, jazz, etc.) |
| `mood` | string | Emotional tone (happy, chill, intense, moody, etc.) |
| `energy` | float 0–1 | Intensity and perceived loudness |
| `tempo_bpm` | float | Beats per minute (60–168 in this catalog) |
| `valence` | float 0–1 | Musical positivity |
| `danceability` | float 0–1 | Rhythmic suitability |
| `acousticness` | float 0–1 | Acoustic vs. electronic character |

### UserProfile

Each `UserProfile` stores four preference values:

- `favorite_genre` — the genre category to match against
- `favorite_mood` — the emotional tone to target
- `target_energy` — ideal energy level (0.0 to 1.0)
- `likes_acoustic` — boolean flag that activates an acousticness bonus

### Scoring Rule (Algorithm Recipe)

For every song in the catalog, the recommender computes a score using this formula:

```
score = genre_match(+2.0) + mood_match(+1.0) + energy_similarity(0–1.0) + acousticness_bonus(optional)
```

| Component | Rule | Max points |
|---|---|---|
| Genre match | +2.0 if `song.genre == user.favorite_genre` | 2.0 |
| Mood match | +1.0 if `song.mood == user.favorite_mood` | 1.0 |
| Energy similarity | `1.0 - abs(song.energy - target_energy)` | 1.0 |
| Acousticness bonus | `song.acousticness × 0.5` (only if `likes_acoustic=True`) | 0.5 |
| **Max total** | | **4.5** |

### Ranking Rule

After every song is scored, they are sorted descending by score. The top `k` songs (default 5) are returned as `(song, score, explanation)` tuples. The explanation is a human-readable string listing each component that contributed points.

### Data Flow

```
Input (user_prefs dict)
        ↓
load_songs("data/songs.csv")   → list of 20 song dicts
        ↓
score_song(user_prefs, song)   → (score, explanation) for each
        ↓
sorted by score descending
        ↓
Output: top-k (song, score, explanation) tuples printed to terminal
```

---

## Getting Started

### Setup

1. Create a virtual environment (recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac / Linux
   .venv\Scripts\activate         # Windows
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the recommender:

   ```bash
   python -m src.main
   ```

### Running Tests

```bash
pytest
```

---

## Experiments You Tried

### Experiment 1 — Weight shift (genre 2.0 → 0.5)

Halving the genre weight caused the "Intense Rock" profile to surface synthwave and electronic tracks ahead of rock songs. The energy signal dominated when genre was weakened, which felt less accurate — a listener looking for rock guitar does not want synthwave just because both are high-energy. This confirmed that genre deserved the highest single weight.

### Experiment 2 — Removing mood from the score

Commenting out the mood check caused the "Chill Lofi Study" profile to rank "Library Rain" and "Midnight Coding" identically, since both are lofi with similar energy. Mood was the differentiator — without it, the system could not distinguish "focused" from "chill." Mood provides signal that pure audio features alone miss.

### Experiment 3 — Adding `likes_acoustic` flag

For the "Acoustic Jazz Evening" profile, enabling `likes_acoustic=True` pushed "Coffee Shop Stories" and "Quiet Sunday" to the top, displacing some mid-energy jazz tracks. The acousticness bonus rewarded genuinely acoustic-sounding music, which matched the profile's intent well.

### Experiment 4 — Testing an adversarial profile

Profile: `{"genre": "rock", "mood": "chill", "energy": 0.9}` — a conflict (rock/intense and chill rarely coexist in this catalog). The top result was "Storm Runner" (rock/intense, energy 0.91) because the genre + energy match outweighed the mood mismatch. The system ranked it correctly given the weights but could not know the user's intent was contradictory. This is a real limitation.

---

## Limitations and Risks

- **Small catalog**: 20 songs means genre diversity is thin. Any genre with only one or two songs will over-represent those specific tracks regardless of quality.
- **No collaborative signal**: The system knows nothing about what other users with similar tastes enjoy. It can only compare song attributes, so it misses cross-genre discoveries.
- **Filter bubble risk**: Every recommendation for a pop/happy profile will be pop/happy. The system never surfaces "you might also like jazz" the way Spotify's collaborative engine does.
- **Genre weight dominance**: With genre at 2.0, a genre match alone beats a perfect mood + energy match from a different genre. A great song in a slightly different genre is penalized heavily.
- **No lyric or language understanding**: Two songs can have identical audio features but completely different lyrical themes. The system is blind to this.

See `model_card.md` for a full bias analysis.

---

## Reflection

Building this recommender made clear how much weight a single design decision carries. Assigning genre a score of 2.0 vs. 1.0 completely changes which songs surface — and there is no mathematically "correct" answer. Real platforms like Spotify learn these weights from billions of implicit signals (plays, skips, playlist adds). Our system fixes them by hand, which is simultaneously simpler to understand and far less accurate.

The filter bubble issue surprised me most. The system is doing exactly what you tell it to: find songs most similar to the user's stated preferences. But that is also the problem — similarity maximization will always produce a narrower and narrower loop. Real discovery requires intentionally injecting diversity, which means the system has to sometimes recommend things the user *did not* ask for. That tension between relevance and exploration is the central challenge every recommendation team faces.

See [model_card.md](model_card.md) for the full model documentation.
