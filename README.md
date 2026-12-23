# Python Fundamentals

Python notes, exercises, and solutions by Stephen Singer.

| Day | Slides | PDF |
| --- | --- | --- |
| 1 · Python basics | [python1.tpen.dev](https://python1.tpen.dev) | [Download](day_01/day_01_introduction.pdf) |
| 2 · Data structures | [python2.tpen.dev](https://python2.tpen.dev) | [Download](day_02/day_02_data_structures.pdf) |
| 3 · Object-oriented programming | [python3.tpen.dev](https://python3.tpen.dev) | [Download](day_03/day_03_oop.pdf) |
| 4 · Advanced topics | [python4.tpen.dev](https://python4.tpen.dev) | [Download](day_04/day_04_advanced.pdf) |

Open the relevant `day_01/` through `day_04/` folder in PyCharm and use a Python 3.10 or newer interpreter. Start with the notes, try the exercises, then check the solutions.

Days 1 to 3 each have two folders: `notes`, numbered in teaching order, and `exercise`, which holds every exercise, the lab session's included. Day 4 keeps one folder per topic, plus `example`, the app the slides build, and `tracks`, the app you grow during the day. Its own [README](day_04/README.md) lists the folders and the track steps.

Each day's solutions are in `solution.zip`. Unzip it in the day's folder to get a `solution` folder.

Day 3's desktop apps use guizero. Install it once with `pip install guizero`, or add it under the interpreter settings in PyCharm. Day 4 adds Flask, pytest, and requests: `pip install -r day_04/requirements.txt` installs all four.

Run pytest from the folder that holds the tests, for example `day_04/05_testing/exercise/discount/`. Running it from the repository root stops with errors.

For more practice, [lab_session](lab_session/) has 26 exercises in three levels: warm-up, intermediate, and advanced. Each exercise has a matching solution in `lab_session/solution.zip`. Unzip it in `lab_session/` to get a `solution` folder.

## Bonus

For after the four days. Each folder has `notes`, `exercise`, and `solution.zip`, like Days 1 to 3.

| Folder | Topic | Slides | PDF |
| --- | --- | --- | --- |
| [`01_python_plus`](bonus/01_python_plus/) | Shortcuts, common surprises, decorators, generators, `match`, and more of the standard library | [bonus1.tpen.dev](https://bonus1.tpen.dev) | [Download](bonus/01_python_plus/bonus_01_python_plus.pdf) |
| [`02_data`](bonus/02_data/) | SQLAlchemy, Excel, Pandas, Streamlit, and Beautiful Soup | [bonus2.tpen.dev](https://bonus2.tpen.dev) | [Download](bonus/02_data/bonus_02_data.pdf) |
| [`03_prompting`](bonus/03_prompting/) | Prompting AI for clean, tested Python | [bonus3.tpen.dev](https://bonus3.tpen.dev) | [Download](bonus/03_prompting/bonus_03_prompting.pdf) |

Install the packages for `02_data` once: `pip install -r bonus/02_data/requirements.txt`. Run each file from its own folder. The `batched` examples need Python 3.12 or newer.

The original bonus slides are in the [bonus PDF](bonus/bonus.pdf).

[MIT License](LICENSE)
