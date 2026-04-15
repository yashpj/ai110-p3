# Model Card: Music Recommender Simulation

## 1. Model Name

**VibeFinder 1.0**

---

## 2. Intended Use

VibeFinder 1.0 is a content-based music recommender designed to suggest songs from a small catalog based on a user's stated genre preference, mood, energy level, and acoustic taste. It is intended for classroom exploration of recommendation system concepts — specifically to demonstrate how weighted scoring rules translate user preferences into ranked results.

This is not a production system. It is not designed for real users, real catalogs, or personalization based on listening history. It assumes the user already knows their preferences and can express them explicitly.

---

## 3. How the Model Works

When a user tells the system their favorite genre, mood, target energy level, and whether they prefer acoustic sound, the system looks at every song in the catalog and gives it a score.

Genre match is worth the most points (2 points) because genre is the broadest and most reliable signal of what a listener wants. Mood is worth 1 point — it narrows things further but matters less than overall style. Energy is scored on a sliding scale: a song with energy exactly matching the user's target gets 1 full point, and songs further away get fewer points. If the user likes acoustic music, songs with higher acousticness values get a small bonus on top.

Once every song has a score, the system sorts them from highest to lowest and returns the top five. Along with each song title it prints a plain-language explanation of exactly which components contributed to the score, so the user can understand why each track was chosen.

---

## 4. Data

The catalog is `data/songs.csv` — 20 songs, expanded from the original 10-song starter dataset. Each song has 10 attributes: id, title, artist, genre, mood, energy, tempo_bpm, valence, danceability, and acousticness. The 10 added songs were designed to fill gaps in genre and mood coverage.

**Genres represented:** pop, lofi, rock, ambient, jazz, synthwave, indie pop, electronic, r&b, metal, classical, country, hip-hop, folk  
**Moods represented:** happy, chill, intense, focused, relaxed, moody, energetic, sad, nostalgic, dreamy, peaceful

The dataset reflects a narrow, Western-centric view of music. There is no representation of K-pop, Latin, Afrobeats, Bollywood, classical Indian, or most other global traditions. Genre labels are broad and subjective — "rock" and "metal" are treated as entirely separate even though they overlap significantly. The data mostly reflects taste preferences common to English-language streaming platforms.

---

## 5. Strengths

VibeFinder works well for users with clear, consistent preferences. When tested with the "Chill Lofi Study" profile (lofi, chill, energy 0.38, likes acoustic), the top results were "Library Rain," "Midnight Coding," and "Focus Flow" — all genuinely fitting tracks for a study session. The acoustic bonus worked as intended, surfacing songs that actually sound acoustic rather than just labeling them that way.

The system is fully transparent: every recommendation includes a printed reason explaining exactly which features contributed points. This is a significant advantage over black-box models — a user can see immediately why "Gym Hero" ranked first for the high-energy pop profile.

The scoring logic is simple enough to audit by hand, which makes it useful for teaching purposes and easy to debug.

---

## 6. Limitations and Bias

**Genre dominance:** A genre match alone (2.0 points) outweighs a perfect mood plus near-perfect energy match from a different genre (~1.9 points). This means a mediocre genre-matched song will beat an excellent cross-genre song. Listeners who discover music across genres are poorly served.

**Filter bubble:** Every recommendation for a pop/happy profile returns pop/happy songs. The system has no diversity mechanism. Over repeated use, this would lock users into an increasingly narrow loop — the same problem that makes real recommendation engines controversial.

**Pop over-representation in the original dataset:** 4 of the 20 songs are pop (pop + indie pop), making it statistically more likely that pop users get strong matches. A lofi listener with 3 catalog entries has fewer options to differentiate between.

**Adversarial profiles fail silently:** A user who enters contradictory preferences (e.g., rock + chill + high energy) receives results without any warning that the preferences conflict. The system treats the request as valid and returns the best partial match.

**No temporal or contextual awareness:** The system cannot distinguish between a user's "morning commute" context and their "late night study" context. A single static profile represents the user at all times.

---

## 7. Evaluation

Four distinct user profiles were tested:

1. **High-Energy Pop** — genre: pop, mood: happy, energy: 0.8  
   Top results: Sunrise City, Gym Hero, Rooftop Lights. Exactly what you'd expect. The system correctly separated the upbeat pop tracks from all other genres.

2. **Chill Lofi Study** — genre: lofi, mood: chill, energy: 0.38, likes_acoustic: True  
   Top results: Library Rain, Midnight Coding, Focus Flow, then acoustic non-lofi tracks. The acoustic bonus rewarded genuinely acoustic-sounding songs even outside the lofi genre.

3. **Intense Rock** — genre: rock, mood: intense, energy: 0.92  
   Top result: Storm Runner (the only rock song). After that, metal and high-energy electronic tracks surfaced because energy similarity pulled them up. This exposed the small-catalog problem: one rock song cannot generate five diverse rock recommendations.

4. **Acoustic Jazz Evening** — genre: jazz, mood: relaxed, energy: 0.35, likes_acoustic: True  
   Top results: Coffee Shop Stories, Velvet Smoke, then highly acoustic tracks from other genres (Quiet Sunday, Mountain Echo). Reasonable results, though the system cannot tell the difference between jazz and classical acoustically — both score similarly.

One experiment removed the mood component entirely. Rankings for the Chill Lofi profile flattened — lofi songs that were "chill" vs. "focused" ranked identically, confirming mood is a meaningful differentiator even in a small catalog.

---

## 8. Future Work

- **Learn weights from feedback:** Instead of hardcoded weights (genre=2.0, mood=1.0), collect implicit signals (skips, replays, saves) and use them to tune weights per user. This converts the system from content-based to hybrid.
- **Add diversity forcing:** Cap how many songs from the same genre can appear in any one recommendation list. For example, never return more than 2 songs of the same genre in a top-5 list, to break the filter bubble.
- **Expand the feature set:** Incorporate `valence` and `danceability` into the score. Valence captures happy-vs-melancholic nuance that mood labels miss (two "chill" songs can have very different emotional tones). Normalizing `tempo_bpm` and including it would improve rhythm-based matching.
- **Support multi-context profiles:** Allow a user to define different profiles per context (working, working out, winding down) and switch between them rather than using one static profile.
- **Collaborative layer:** Pair this content model with a simple user-user similarity layer. If two users have liked the same three songs, surface songs the first user has not heard yet from the second user's history.

---

## 9. Personal Reflection

The most surprising thing was how quickly a simple number — the genre weight — controlled almost everything. Setting genre to 2.0 made genre the dominant filter. Setting it to 0.5 made energy dominant. The entire personality of the recommender changed with one constant. Real platforms spend enormous engineering effort learning these weights automatically from user behavior because a wrong weight costs them engagement at scale.

Building this also made me understand why filter bubbles are structurally hard to fix. The system is doing exactly the right thing mathematically — maximizing similarity to stated preferences — but that is precisely what creates the bubble. A recommender that always gives you what you ask for never surprises you. The fix (injecting diversity) requires the system to sometimes do the "wrong" thing by its own metric. That is a genuinely difficult design tension, not just a technical bug.

Finally, I was struck by how much information is missing from audio features alone. Two songs can have identical energy, tempo, and acousticness and still feel completely different because of their lyrics, cultural context, or production era. VibeFinder is blind to all of that. Real music recommendation is partly an unsolved problem precisely because the most important parts of why a song resonates with a person are hard to quantify.
