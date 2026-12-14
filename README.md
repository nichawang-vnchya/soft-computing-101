# Soft Computing 101

**Digital Twin Lab** และโค้ดประกอบคลาส Soft Computing 101 สำหรับเด็กที่เริ่มเขียนโค้ดจากศูนย์

An interactive digital twin lab and Python code for a beginner Soft Computing class (Hill Climbing and Genetic Algorithms), in English and Thai.

## Digital Twin Lab

Open `index.html` in a browser, or visit the GitHub Pages site once it is on (see below).

The lab has three twins:

| Twin | Algorithm | What students can change |
| --- | --- | --- |
| Robot on a hill | Hill Climbing | Hill formula, start, step size, `>` or `<`, switch lines on and off |
| Evolve your name | Genetic Algorithm | Target word, family size, parents, mutation, how a child gets its letters |
| Lemonade stand | Hill Climbing | Customer formula, profit formula, start price |

Every twin includes:

- A code panel. The line that is running lights up while the twin moves.
- Click any line to see what it does (English and Thai).
- Predict mode (in the robot and lemonade twins): guess before each step.
- 13 auto-checked challenges. Progress is saved in this browser only.
- **Copy as Python**: copies the student's own version of the code, ready to run in Google Colab.

Random numbers in the lab come from their own generator, so they differ from Python’s. The code from Copy as Python gives the real Python result.

ตัวเลขสุ่มใน Lab ไม่ตรงกับ Python ทุกตัว แต่โค้ดจากปุ่ม Copy as Python รันใน Colab ได้ผลจริง

## Python files

Run these in [Google Colab](https://colab.research.google.com) or any Python 3 with `matplotlib`.

| File | What it does | Result with the seed in the file |
| --- | --- | --- |
| `python/01_guess_game.py` | Guess the number, 7 turns | Interactive |
| `python/02_robot_hill_climbing.py` | Robot climbs a hill, with a chart | Stops at x = 7.18 |
| `python/03_evolve_your_name.py` | Random words evolve into `HELLO`, with a chart | Done in generation 34 |
| `python/04_lemonade_stand.py` | Best lemonade price | 15 baht, profit 400 |
| `python/05_snack_box.py` | Yummiest snack box for 50 baht | Yum score 24 (the true best of all 256 boxes) |

## Turn on GitHub Pages

1. In the repository, open **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, branch `main`, folder `/ (root)`, then **Save**.
3. After a minute the lab is live at `https://<your-username>.github.io/soft-computing-101/`.

## Folder

```
soft-computing-101/
├── index.html      Digital Twin Lab (one file, no build step)
├── README.md
└── python/         Class code, one file per case
```

---

Made for Kongming Upskill Academy · Soft Computing Level 1
