# DSA Practice (Python)

123 Python practice problems for data structures, algorithms and technical-assessment prep.
There is one **easy**, one **medium** and one **hard** problem for each course in the
Data Structures & Algorithms path (Stacks all the way to Interview Practice).

Every problem file has a plain-English docstring in a LeetCode-like layout:
the problem, parameters, what to return, examples, a target speed and a hint.

## How it is organised

```
problems/     <- YOUR work. Each file is a stub: read the docstring, write the code.
solutions/    <- My worked answers. Try first, peek later.
tests/        <- One test file per course. They check your answer.
common/       <- Small helper classes (ListNode, TreeNode, ...). No need to edit.
PROGRESS.md   <- A checklist. Tick problems off as you finish them.
```

## Setup (once)

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Solve a problem

1. Open a file, for example `problems/step_1_data_structures_part_1/01_stack/easy_balanced_brackets.py`.
2. Read the docstring. Replace `raise NotImplementedError` with your code.
3. Run that course's tests from the repo root:

```bash
pytest tests/test_01_stack.py -v
pytest tests/test_01_stack.py -k easy       # only the easy one
pytest -k "heap"                            # anything with "heap" in its name
```

Do not run the problem files directly with `python file.py`: the tests are what run them.

Stuck? Look at the matching file in `solutions/`. To check that a solution passes:

```bash
DSA_SOLUTIONS=1 pytest tests/test_01_stack.py        # Windows PowerShell: $env:DSA_SOLUTIONS=1; pytest ...
```

## Put it on GitHub (once)

Create an empty repo on github.com, then in this folder:

```bash
git init
git add .
git commit -m "Add DSA practice repo"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

## Suggested git workflow (one problem = one commit)

```bash
git add problems/step_1_data_structures_part_1/01_stack/easy_balanced_brackets.py PROGRESS.md
git commit -m "Solve easy: balanced brackets"
git push
```

## Notes

- Sorting functions return a **new** list instead of changing the input, so they are easy to test.
- Linked list and tree problems get `ListNode` / `TreeNode` objects. The docstring examples show them as plain lists.
- Steps 1-5 follow each course's topic. The Step 6 interview packs are themed around classic interview patterns
  (two pointers, sliding window, intervals, matrices, and so on). They are not copies of anyone's course material.
- The "Aim for" line is the speed a good solution reaches. A slower answer that passes is still a fine first step.
# dsa-practice-python
