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
| `06_web/` | Flask, HTML, CSS, and templates: `sample.py`, `first_site.py`, and shared `templates/` and `static/` |
| `07_web_forms/` | Forms that send data back with POST |
| `example/` | The employee app the slides build, one folder per step |
| `tracks/` | Your Day 3 app, ready to grow into a website |
| `solution.zip` | Solutions to every exercise and every track step; unzip it to get `solution/` |

## Track steps

Every track grows in the same folder all day. If you fall behind, unzip `solution.zip`, copy the matching folder from `solution/tracks/<track>/`, and continue from there.

| Step | Adds |
| --- | --- |
| `01_modules` | A `models` package, `desktop.py`, and `main.py` |
| `02_timestamps` | A history of timestamped actions |
| `03_tests` | Docstrings, type hints, and pytest tests |
| `04_web_read` | A Flask site that lists and shows records |
| `05_web_actions` | Forms that change a record |
| `06_web_crud` | Create, edit, and remove records |
| `07_web_complete` | Error messages instead of crashes |

Run the desktop app with `main.py`, the website with `web.py`, and the tests with `python -m pytest` inside the track folder.
