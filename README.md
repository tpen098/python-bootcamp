# Python Fundamentals

Python notes, exercises, and solutions by Stephen Singer.

| Day | Online slides | Original slides | Original PDF |
| --- | --- | --- | --- |
| 1 · Python basics | [Open](https://python1.tpen.dev) | [Open](https://old.python1.tpen.dev) | [Download](day_01/day_01_introduction.pdf) |
| 2 · Data structures | [Open](https://python2.tpen.dev) | [Open](https://old.python2.tpen.dev) | [Download](day_02/day_02_data_structures.pdf) |
| 3 · Object-oriented programming | [Open](https://python3.tpen.dev) | [Open](https://old.python3.tpen.dev) | [Download](day_03/day_03_oop.pdf) |
| 4 · Advanced topics | [Open](https://python4.tpen.dev) | [Open](https://old.python4.tpen.dev) | [Download](day_04/day_04_advanced.pdf) |

Open the relevant `day_01/` through `day_04/` folder in PyCharm and use a Python 3.10 or newer interpreter. Start with the notes, try the exercises, then check the solutions.

Each day has one folder per topic with `notes` and, for most topics, `exercise`, then a lab session folder and a solution folder. Days 3 and 4 also have `example`, the app the slides build, and `tracks`, the app you grow during the day. Day 4 has its own [README](day_04/README.md) with the track steps.

Day 3's desktop apps use guizero. Install it once with `pip install guizero`, or add it under the interpreter settings in PyCharm. Day 4 adds Flask, pytest, and requests: `pip install -r day_04/requirements.txt` installs all four.

Run pytest from the folder that holds the tests, for example `day_04/05_testing/exercise/05_discount/`. Running it from the repository root stops with errors.

For more practice, [lab_session](lab_session/) has 26 exercises in three levels: warm-up, intermediate, and advanced. Each exercise has a matching solution.

Additional material is in [day_04/bonus](day_04/bonus/) and the [bonus PDF](bonus/bonus.pdf).

[MIT License](LICENSE)
