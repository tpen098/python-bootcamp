# Day 4 · Advanced Topics

Install the packages once, from the repository's root folder:

```sh
python -m pip install -r modules/04-advanced/requirements.txt
```

Or add Flask, pytest, requests, and guizero under the interpreter settings in PyCharm.

Each topic has a folder in `notes/`, and a folder in `exercises/` when it has exercises:

| Folder | Topic |
| --- | --- |
| `01_module/` | Modules, packages, and `__name__ == "__main__"` |
| `02_library/` | The standard library, pip, and requests |
| `03_multiple_tasks/` | Threads, processes, and the Task Processing Simulator in `exercises/03_multiple_tasks/simulator/` |
| `04_best_practices/` | Names, PEP 8, docstrings, and type hints |
| `05_testing/` | Debugging and pytest |
| `06_web/` | Flask, HTML, CSS, and templates, in `exercises/06_web/`: `sample.py`, `first_site.py`, and shared `templates/` and `static/app.css` |
| `07_web_forms/` | Forms that send data back with POST |
| `example/` | The employee app the slides build, one folder per step |
| `tracks/` | In `exercises/tracks/`: your Day 3 app, and a ready web folder for each track |

The day's `solution.zip` has the solutions to every exercise and every track step. Unzip it in `modules/04-advanced/` to get `solutions/`.

## Tracks

Each track has two folders in `exercises/tracks/`:

| Folder | Use it for |
| --- | --- |
| `<track>/` | Your Day 3 app in `desktop.py`. Split it into a `models` package and `main.py`, then add tests |
| `<track>_web/` | The website. The classes, `create_sample_...()`, every page, and `app.css` are ready. Add the routes to `web.py` and fill in the TODOs |

If you fall behind, unzip `solution.zip` and copy the matching step from `solutions/tracks/`.

| Folder | Steps |
| --- | --- |
| `<track>/` | `01_modules`, `02_tests` |
| `<track>_web/` | `01_home`, `02_details`, `03_list`, `04_conditions`, `05_actions`, `06_not_found`, `07_messages` |

Run the desktop app with `main.py`, the website with `web.py`, and the tests with `python -m pytest` inside the track folder.
