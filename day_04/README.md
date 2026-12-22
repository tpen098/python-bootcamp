# Day 4 · Advanced Topics

Install the packages once:

```sh
python -m pip install -r day_04/requirements.txt
```

Or add Flask, pytest, requests, and guizero under the interpreter settings in PyCharm.

| Folder | Topic |
| --- | --- |
| `01_module/` | Modules, packages, and `__name__ == "__main__"` |
| `02_library/` | The standard library, pip, and requests |
| `03_multiple_tasks/` | Threads, processes, and the Task Processing Simulator |
| `04_best_practices/` | Names, PEP 8, docstrings, and type hints |
| `05_testing/` | Debugging and pytest |
| `06_web/` | Flask, HTML, CSS, and templates: `sample.py`, `first_site.py`, and shared `templates/` and `static/app.css` |
| `07_web_forms/` | Forms that send data back with POST |
| `example/` | The employee app the slides build, one folder per step |
| `tracks/` | Your Day 3 app, and a ready web folder for each track |
| `solution.zip` | Solutions to every exercise and every track step; unzip it to get `solution/` |

## Tracks

Each track has two folders:

| Folder | Use it for |
| --- | --- |
| `tracks/<track>/` | Your Day 3 app in `desktop.py`. Split it into a `models` package and `main.py`, then add tests |
| `tracks/<track>_web/` | The website. The classes, `create_sample_...()`, every page, and `app.css` are ready. Add the routes to `web.py` and fill in the TODOs |

If you fall behind, unzip `solution.zip` and copy the matching step from `solution/tracks/`.

| Folder | Steps |
| --- | --- |
| `<track>/` | `01_modules`, `02_tests` |
| `<track>_web/` | `01_home`, `02_details`, `03_list`, `04_conditions`, `05_actions`, `06_not_found`, `07_messages` |

Run the desktop app with `main.py`, the website with `web.py`, and the tests with `python -m pytest` inside the track folder.
