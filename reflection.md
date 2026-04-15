# Reflection: Profile Comparison Notes

This file compares the recommendations produced by each user profile and explains what changed, why it changed, and whether the output matches real musical intuition.

---

## Profile 1 vs. Profile 2: High-Energy Pop vs. Chill Lofi Study

**High-Energy Pop** (genre: pop, mood: happy, energy: 0.8) returns Sunrise City, Gym Hero, and Rooftop Lights at the top — all genuinely upbeat pop tracks with energy above 0.75. The system rewards the genre + mood double match heavily.

**Chill Lofi Study** (genre: lofi, mood: chill, energy: 0.38, likes_acoustic: True) returns Library Rain, Midnight Coding, and Focus Flow first — three slow, acoustic-leaning lofi tracks ideal for background studying.

**What changed:** Everything. Genre, mood, and energy all flipped direction simultaneously, which produced maximally divergent results. There is no song overlap between the two top-5 lists.

**Why it makes sense:** These two profiles represent opposite ends of the energy and context spectrum. A pop/happy listener and a lofi/chill listener would almost never want the same music. The scoring rule captured this correctly — the two catalogs of "winners" are completely different subsets of the 20 songs.

---

## Profile 2 vs. Profile 4: Chill Lofi Study vs. Acoustic Jazz Evening

**Chill Lofi Study** returns lofi tracks first, then acoustic songs from other genres (Mountain Echo, Coffee Shop Stories) because the acousticness bonus elevates them.

**Acoustic Jazz Evening** (genre: jazz, mood: relaxed, energy: 0.35, likes_acoustic: True) returns Coffee Shop Stories and Velvet Smoke first (jazz genre matches), then highly acoustic tracks from classical and folk.

**What changed:** The genre anchor shifted from lofi to jazz. Both profiles want low energy and acoustic sound, so they share some songs in the lower ranks (Coffee Shop Stories appears in both). The top results diverge because genre match (+2.0) separates lofi songs from jazz songs decisively.

**Why it makes sense:** A lofi study listener and a jazz dinner listener overlap in "vibe" (quiet, acoustic, relaxed) but have genuinely different genre tastes. It is realistic that they share some songs but not the top pick. This is a case where the system's genre-first logic is correct — genre is a real taste boundary even when energy is similar.

---

## Profile 1 vs. Profile 3: High-Energy Pop vs. Intense Rock

**High-Energy Pop** returns Sunrise City first (energy 0.82, pop match) with score ~3.98.

**Intense Rock** (genre: rock, mood: intense, energy: 0.92) returns Storm Runner first (the only rock song in the catalog, energy 0.91). After that, the system surfaces high-energy songs from other genres — Neon Freefall (electronic), Thunder Riff (metal), Gym Hero (pop) — because energy similarity carries them up after no second rock song exists.

**What changed:** The top pick is completely different. But the 3rd–5th results overlap more than expected between the two profiles because both share high energy targets (~0.8–0.92).

**Why it makes sense:** The "Intense Rock" profile exposed a catalog limitation — with only one rock song, the recommender cannot stay within genre for the full top 5 and falls back to energy matching. This is realistic: a small streaming catalog with few rock songs genuinely struggles to serve rock fans. It also shows that Gym Hero (pop/intense, energy 0.93) is musically closer to "Intense Rock" on numeric features than any other available track, which feels right even though the genre label differs.

---

## Profile 3 vs. Profile 4: Intense Rock vs. Acoustic Jazz Evening

These are the most extreme opposites in the test set.

**Intense Rock** maximizes energy (0.92) and selects zero acoustic songs (likes_acoustic=False). **Acoustic Jazz Evening** minimizes energy (0.35) and maximizes acoustic preference.

**What changed:** Not a single song appears in both top-5 lists. The score components pull in completely opposite directions — high energy reward vs. high acoustic reward, hard genre mismatch in both directions.

**Why it makes sense:** These profiles represent categorically different listening contexts: a gym session vs. a quiet dinner. The system correctly produces completely non-overlapping results, which validates that the scoring weights are differentiated enough to handle extreme user types without collapsing into the same generic recommendations for everyone.

---

## Overall Takeaway

The biggest lesson from comparing profiles is that genre weight (2.0) acts as a hard partition — any profile difference in genre produces a mostly non-overlapping result set, even when mood and energy are similar. This is appropriate for a first version but would feel limiting to a real user who wants to discover music outside their stated genre. The energy score acts as a "second sort" within genre, and the acousticness bonus is a meaningful tiebreaker for acoustic-preferring profiles. The system behaves predictably and transparently, which is the right property for a teaching tool — but predictability at this level is also what creates filter bubbles in production systems.
