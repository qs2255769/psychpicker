# 🧠 PsychPicker

> **A research-backed CLI tool that scores numbers based on human psychology — finding which numbers humans would most likely pick as "random". Also generates number combinations for bulk analysis.**

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Open Source](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-red)]()
[![No Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)]()

---

## 🤔 What is PsychPicker?

When people are told to "pick a random number," they are anything but random.

Decades of psychology research show that humans follow **predictable patterns** when choosing numbers — avoiding round numbers, preferring certain digits like 7, and gravitating toward specific zones within a range.

**PsychPicker has two core uses:**
1. **Score Mode** — Score and rank numbers from your file based on human psychology
2. **Generate Mode** — Generate all possible combinations of 4, 6, 9, or 10-digit numbers

---

## 🔬 Research Behind This Tool

### Study 1 — The Yale Experiment
558 participants were asked to say the first number that comes to mind.
**28.4% chose the digit 7** — nearly 3× what pure chance would predict (~10%).

### Study 2 — Veritasium Survey (200,000 participants)
The largest study of its kind. **37, 73, 7, and 77** were chosen most often.
Round multiples of 10 were the least chosen — people avoid "obvious" numbers.

### Study 3 — r/DataIsBeautiful (8,500 students)
Students asked to pick a random digit 0–9.
**7 was the runaway winner**, with 0 being the least chosen.

### The Core Insight — Subjective Randomness Bias
Humans confuse **"random"** with **"unpredictable"**. They actively avoid:
- Round numbers (10, 50, 100, 000)
- Repeated digits (111, 888)
- Sequential patterns (1234, 9876)

And they prefer:
- **Digit 7** above all others
- Odd and prime numbers
- Numbers with all unique digits

---

## 📦 Installation

No pip. No setup. Zero dependencies — pure Python standard library only.

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/psychpicker.git

# Enter folder
cd psychpicker

# Run directly
python3 psych_picker.py --help
```

**Works on:**
- Linux / macOS
- Windows (use `python` instead of `python3`)
- Android via Termux (`pkg install python` then run normally)

---

## 🚀 Usage

```
python3 psych_picker.py [file] [options]
```

---

## 📋 All Arguments

### Core Arguments

| Argument | Short | Description | Default |
|---|---|---|---|
| `file` | — | Input .txt file (one number per line) | — |
| `--mode` | `-m` | Scoring mode: `digit`, `whole`, `both` | `digit` |
| `--top N` | — | Output only top N results | All results |
| `--output FILE` | `-o` | Output file name | `result.txt` |
| `--verbose` | `-v` | Show detailed terminal output | Off |

### Feature Arguments

| Argument | Description |
|---|---|
| `-g {4,6,9,10}` | **Generate Mode** — create all combinations of N-digit numbers |
| `-b` / `--best` | **Best Filter** — output ONLY numbers tied at the highest score |
| `-s THRESHOLD` | **Score Filter** — output only numbers scoring ≥ this value |

---

## 💡 Examples

### Score Mode

```bash
# Score file, save ALL results ranked (default digit mode)
python3 psych_picker.py numbers.txt -o results.txt

# Score with verbose terminal output
python3 psych_picker.py numbers.txt -m digit -v

# Output only top 20 results
python3 psych_picker.py numbers.txt --top 20 -o top20.txt

# Output ONLY the absolute best scoring numbers
python3 psych_picker.py numbers.txt -b -o best.txt

# Output only numbers that scored 50 or above
python3 psych_picker.py numbers.txt -s 50 -o high_scores.txt

# Combine filters: best of those scoring above 40, verbose
python3 psych_picker.py numbers.txt -s 40 -b -v -o filtered.txt
```

### Generate Mode

```bash
# Generate all 4-digit combinations (1000–9999) → random_numbers.txt
python3 psych_picker.py -g 4

# Generate all 6-digit combinations (100000–999999)
python3 psych_picker.py -g 6

# Generate all 9-digit combinations
python3 psych_picker.py -g 9

# Generate all 10-digit combinations
python3 psych_picker.py -g 10
```

> ⚠️ **Note:** `-g 9` generates ~900 million lines. `-g 10` generates ~9 billion lines.
> Make sure you have enough disk space before running large generations.

### Combined Workflow

```bash
# Step 1: Generate all 6-digit numbers
python3 psych_picker.py -g 6

# Step 2: Score them and get only the best
python3 psych_picker.py random_numbers.txt -b -o best_6digit.txt

# Step 3: Or get those scoring above 55
python3 psych_picker.py random_numbers.txt -s 55 -o strong_scores.txt
```

---

## 📊 Digit Scoring Table

Each digit in a number is scored individually:

| Digit | Score | Reason |
|---|---|---|
| 7 | 10 | Most "random-feeling" digit globally (Yale + Veritasium) |
| 3 | 8 | Prime, odd — strongly preferred |
| 9 | 7 | Odd, feels unique |
| 1 | 6 | Odd, simple |
| 2 | 4 | Even but small |
| 8 | 4 | Even, culturally "lucky" |
| 4 | 3 | Even — avoided |
| 6 | 3 | Even — avoided |
| 5 | 2 | Round — strongly avoided |
| 0 | 1 | Most round — least chosen of all |

### Bonuses & Penalties

| Rule | Effect |
|---|---|
| Contains digit 7 | +5 bonus |
| All digits unique | +8 bonus |
| Repeated digits | −5 per repeat |
| 40–70% odd digits | +4 bonus (balanced feel) |

---

## 📤 Output Format

The output file lists numbers **ranked from highest score to lowest**:

```
#1. 739184
#2. 731946
#3. 371829
#4. 179364
#5. 317498
...
```

With `--verbose`, terminal shows full stats:

```
==============================================================
  HUMAN PSYCHOLOGY NUMBER PICKER  v3
==============================================================
  Input                 : numbers.txt
  Output                : result.txt
  Threshold Filter (-s) : None
  Best Only Filter (-b) : False
  Final Written Count   : 9000
--------------------------------------------------------------
  TOP SELECTED PREVIEWS (STDOUT)
--------------------------------------------------------------
#1   739184         47.0   has 7 (top digit), all unique digits
#2   731946         47.0   has 7 (top digit), all unique digits
--------------------------------------------------------------
  Score stats (Full Dataset):
    Best    : 47.0  (739184)
    Worst   : 12.0  (500000)
==============================================================
```

---

## 📂 Input Format

Plain text file, one number per line:

```
107690
108790
379142
...
```

Numbers can be any digit length. Non-numeric lines are automatically skipped.

---

## 🗂️ Project Structure

```
psychpicker/
├── psych_picker.py          ← Main tool (single file, no dependencies)
├── README.md                ← This file
├── LICENSE                  ← MIT License
├── .gitignore
├── docs/
│   └── research.md          ← Full research references
└── examples/
    └── sample_numbers.txt   ← Sample input to test with
```

---

## ⚠️ Generation Mode — Disk Space Guide

| Flag | Numbers Generated | Approx. File Size |
|---|---|---|
| `-g 4` | 9,000 | ~54 KB |
| `-g 6` | 900,000 | ~6 MB |
| `-g 9` | 900,000,000 | ~9 GB |
| `-g 10` | 9,000,000,000 | ~99 GB |

---

## 🔭 Roadmap

- [ ] `--mode whole` and `--mode both` full integration
- [ ] CSV / JSON output support
- [ ] Terminal score histogram
- [ ] Batch mode (multiple files at once)
- [ ] Custom digit weight config via JSON

---

## 🤝 Contributing

Pull requests welcome! If you find a psychology study suggesting better scoring weights, open an issue with the source.

1. Fork the repo
2. Create your branch: `git checkout -b feature/improvement`
3. Commit your changes
4. Open a Pull Request

---

## 📚 References

1. Kubovy & Psotka (1976). *The predominance of seven.* Journal of Experimental Psychology.
2. Veritasium (2023). *Random Number Survey* — 200,000 participants.
3. Reddit r/DataIsBeautiful — Random digit study, 8,500 students.
4. Brugger (1997). *Variables that influence random sequence generation.* — Review of ~300 papers.
5. Towse & Neil (1998). *Analyzing human random generation behavior.* Memory & Cognition.

---

## 👤 Author

**Muhammad Qasim**
- 📧 lashariyawarabbas@gmail.com
- Open Source | Quetta, Balochistan 🇵🇰

---

## 📄 License

MIT License — free to use, modify, and distribute. See [LICENSE](LICENSE).

---

*"Humans are terrible at being random — and that's exactly what makes them predictable."*
