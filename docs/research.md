# 📚 Research References — PsychPicker

Detailed breakdown of the psychology studies that power this tool's scoring algorithm.

---

## Study 1 — Yale University: The Predominance of Seven

**Citation:**
Kubovy, M. & Psotka, J. (1976). *The predominance of seven and the apparent spontaneity of numerical choices.* Journal of Experimental Psychology: Human Perception and Performance, 2(2), 291–294.

**What they did:**
558 people on the Yale campus were asked to say the first digit that comes to mind.

**Key finding:**
- **28.4% chose 7** — nearly 3× what pure chance would predict (~10%)
- When the range was shifted (e.g., "pick a number between 6 and 15"), people still gravitated toward 7's equivalent position in that range
- This confirmed it is not just the digit 7 itself — it is the *feeling* of 7 that people seek

**How it's used in PsychPicker:**
Digit 7 receives the highest base score (10/10) in Digit Mode.

---

## Study 2 — Veritasium: 200,000 Participant Survey

**Source:**
Veritasium YouTube channel. "Randomness is Random" survey conducted alongside the video. ~200,000 respondents asked to pick a number between 1 and 100.

**Key findings:**
- **37 and 73** were the most chosen numbers when people tried to pick "the least likely number"
- **7, 37, 73, 77** were consistently over-represented
- The actual least-chosen numbers were **multiples of 10** (30, 40, 50, 60, 70, 80, 90) — people consider round numbers "too obvious" so others will avoid them, but ironically everyone thinks this way
- Numbers containing 7 dominated the top picks

**The "37 Rule":**
37 is roughly 37% into the 1–100 range. This maps to the general finding that humans prefer numbers about **1/3 of the way into any given range** — not too low, not too high, not the center.

**How it's used in PsychPicker:**
The entire Whole Mode scoring is based on this: sweet spot bonuses at ~33% and ~67% of the file's range, with penalties at extremes and center.

---

## Study 3 — r/DataIsBeautiful: 8,500 Students

**Source:**
Reddit r/DataIsBeautiful post — classroom study where 8,500 students were asked to pick a random digit 0–9.

**Key findings:**
- **7 was the clear winner** by a wide margin
- **0 and 10** were the least chosen — confirms "avoid extremes" bias
- Odd numbers consistently outperformed even numbers

**How it's used in PsychPicker:**
Reinforces digit scoring: odd digits score higher than even, 0 scores lowest (1/10).

---

## Study 4 — Brugger (1997): Review of ~300 Papers

**Citation:**
Brugger, P. (1997). *Variables that influence the generation of random sequences: An update.* Perceptual and Motor Skills, 84(2), 627–661.

**What it covers:**
A comprehensive meta-review of nearly 300 research papers on human random number generation. Key patterns identified across all studies:

- Humans avoid **repetition** even when repetition is statistically expected in true random sequences
- Humans avoid **sequential patterns** (ascending or descending runs)
- **Working memory load** affects how "random" people's choices appear
- Mental health status correlates with randomness quality

**How it's used in PsychPicker:**
Repeat penalty and sequential pattern penalty in both modes.

---

## Study 5 — Towse & Neil (1998)

**Citation:**
Towse, J. N. & Neil, D. (1998). *Analyzing human random generation behavior: A review of methods used and a computer program for describing performance.* Behavior Research Methods, Instruments, & Computers, 30(4), 583–591.

**Key contribution:**
Established that position within a number sequence matters — people weight certain positions differently. Middle positions in a sequence feel "more random" than the first or last position.

**How it's used in PsychPicker:**
Position weighting in Digit Mode — index positions 2, 3, 4 (middle) get weight 1.2×, while position 0 gets 0.8×.

---

## The Subjective Randomness Bias — Summary

All studies point to the same core phenomenon:

> **Humans confuse "random" with "unpredictable."**

They try to *look* random rather than *be* random. This means:

| What humans avoid | Why |
|---|---|
| Round numbers (10, 50, 100) | "Too obvious, everyone picks these" |
| Extremes (1, 100) | "Too easy, too predictable" |
| The center (50) | "Too obvious" |
| Repeated digits (111, 888) | "Looks like a pattern" |
| Sequential (1234) | "Clearly not random" |

| What humans prefer | Why |
|---|---|
| Digit 7 | Feels "quirky," prime-like |
| Odd numbers | Feel less "even/structured" |
| Prime numbers | Don't appear in daily life, feel unique |
| ~1/3 of range | Unconscious middle-of-the-left-half preference |
| Numbers with variety | More digits = more "chaos" = feels random |

---

*This document is maintained as part of the PsychPicker open source project.*
*Contributions and additional study references welcome via GitHub Issues.*
