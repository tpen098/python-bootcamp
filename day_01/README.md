# Day 1: Python basics

Slides: <https://python1.tpen.dev>

## Before Day 1

Do this at home so the first morning is not spent installing:

1. Install Python 3.12 or later from <https://www.python.org/downloads/>. On Windows, tick "Add python.exe to PATH".
2. Install PyCharm Community (or VS Code with the Python extension).
3. Install Git and create a GitHub account.
4. Fork this repository, clone your fork, and open the folder in your editor.
5. Run `sample.py`. If it prints, you are ready.

We spend 15 minutes at the start of Day 1 checking that everyone's setup works.

## How the exercises work

Each storyline is **one file** with numbered **steps**. You stay in the same file and the slide tells you which step you are on. Every step is tagged:

- **Core**: the whole class does it in class time.
- **Stretch**: for fast finishers, experienced learners or homework. Skipping it never blocks a later step.

Fell behind? Every step has a finished copy of the file in `06_solution/`. `step_3.py` is the file with steps 1 to 3 done. Copy it over your file and carry on with step 4.

## Exercise files in teaching order

| Section | File | Steps (Core in bold) | Finished copies |
| --- | --- | --- | --- |
| Introduction, Basics | `01_basics/exercise/01_hello.py` | **1 print**, 2 variables | `06_solution/01_basics/01_hello/` |
| Basics | `01_basics/exercise/02_cafe_menu.py` | 1 counter, 2 wishlist, 3 string + and \*, 4 +=, 5 format() | `06_solution/01_basics/02_cafe_menu/` |
| All day | `00_sales_tracker/sales_tracker.py` | **1–4** in Basics, **5–6** in Control flow, **7** in Functions, **8** in Error handling | `06_solution/00_sales_tracker/` |
| Control flow | `02_control_flow/exercise/01_login_system.py` | 1 >=, 2 chained, 3 ==, 4 if, **5 elif**, 6 else, **7 if/else**, **8 and**, 9 or | `06_solution/02_control_flow/01_login_system/` |
| Control flow | `02_control_flow/exercise/02_bookmarks.py` | 1 list, **2 for**, 3 repeat, **4 range**, 5 start/stop, 6 step, 7 break, 8 continue | `06_solution/02_control_flow/02_bookmarks/` |
| Functions | `03_functions/exercise/01_product.py` | 1 def, 2 parameter, **3 product**, 4 default, **5 return** | `06_solution/03_functions/01_product/` |
| Lab | `05_lab_session/exercise/` | **Multiplication Table**; Positive Input and Quick Draw are Stretch | `06_solution/05_lab_session/` |

The Sales Tracker is the program you grow all day. It starts as three `input()` calls and ends as a command loop with functions and error handling.

The `notes/` folders hold the runnable examples shown on the slides.
