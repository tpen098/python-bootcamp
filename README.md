# Python Fundamentals

Python notes, exercises, and solutions by Stephen Singer.

| Day | Folder | Slides | PDF |
| --- | --- | --- | --- |
| 1 · Python basics | [`01-introduction`](modules/01-introduction/) | [python1.tpen.dev](https://python1.tpen.dev) | [Download](slides/day-01-introduction.pdf) |
| 2 · Data structures | [`02-data-structures`](modules/02-data-structures/) | [python2.tpen.dev](https://python2.tpen.dev) | [Download](slides/day-02-data-structures.pdf) |
| 3 · Object-oriented programming | [`03-oop`](modules/03-oop/) | [python3.tpen.dev](https://python3.tpen.dev) | [Download](slides/day-03-oop.pdf) |
| 4 · Advanced topics | [`04-advanced`](modules/04-advanced/) | [python4.tpen.dev](https://python4.tpen.dev) | [Download](slides/day-04-advanced.pdf) |

Open the relevant day's folder in `modules/` in PyCharm and use a Python 3.10 or newer interpreter. Start with the notes, try the exercises, then check the solutions. [CONTENTS.md](CONTENTS.md) lists every module and what it covers.

Each day has two folders: `notes`, numbered in teaching order, and `exercises`, which holds every exercise, the day's lab included. Day 4 keeps one folder per topic inside both, plus `notes/example`, the app the slides build, and `exercises/tracks`, the app you grow during the day. Its [notes README](modules/04-advanced/notes/README.md) lists the folders and the track steps.

Each day's solutions are in its `solution.zip`. Extract it into a folder of its own inside the day's folder, for example with `unzip solution.zip -d solutions`, so the solutions stay apart from the notes and exercises.

Day 3's desktop apps use guizero. Install it once with `pip install guizero`, or add it under the interpreter settings in PyCharm. Day 4 adds Flask, pytest, and requests: `pip install -r modules/04-advanced/requirements.txt` installs all four.

Run pytest from the folder that holds the tests, for example `modules/04-advanced/exercises/05_testing/discount/`. Running it from the repository root stops with errors.

For more practice, [`05-lab-session`](modules/05-lab-session/) has 26 exercises in three levels: warm-up, intermediate, and advanced. Each exercise has a matching solution in its `solution.zip`.

## Bonus

For after the four days. Each folder has `notes`, `exercises`, and `solution.zip`, like Days 1 to 3.

| Folder | Topic | Slides | PDF |
| --- | --- | --- | --- |
| [`06-bonus-python-plus`](modules/06-bonus-python-plus/) | Shortcuts, common surprises, decorators, generators, `match`, and more of the standard library | [bonus1.tpen.dev](https://bonus1.tpen.dev) | [Download](slides/bonus-01-python-plus.pdf) |
| [`07-bonus-data`](modules/07-bonus-data/) | SQLAlchemy, Excel, Pandas, Streamlit, and Beautiful Soup | [bonus2.tpen.dev](https://bonus2.tpen.dev) | [Download](slides/bonus-02-data.pdf) |
| [`08-bonus-prompting`](modules/08-bonus-prompting/) | Prompting AI for clean, tested Python | [bonus3.tpen.dev](https://bonus3.tpen.dev) | [Download](slides/bonus-03-prompting.pdf) |

Install the packages for `07-bonus-data` once: `pip install -r modules/07-bonus-data/requirements.txt`. Run each file from its own folder. The `batched` examples need Python 3.12 or newer.

The original bonus slides are in the [bonus PDF](extras/original-bonus-slides.pdf).

[MIT License](LICENSE)
