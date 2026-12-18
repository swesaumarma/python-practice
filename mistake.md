# Git & Terminal Mistakes Log

## 1. `ls -a` Not Working in VS Code Terminal
- **Issue:** `ls -a` works in Git Bash, but gives an error in the default VS Code terminal (PowerShell).
- **Cause:** Git Bash is a Linux-style terminal, whereas VS Code uses Windows PowerShell by default.
- **Fix:**
  - To view hidden files in PowerShell, run:
    ```powershell
    ls -Force
    ```
  - Or change the default VS Code terminal to **Git Bash** (click the down arrow next to `+` -> `Select Default Profile` -> `Git Bash`).

---

## 2. Running `git add` on Filenames with Spaces
- **Issue:** Running `git add hello world.py` returns `fatal: pathspec 'hello' did not match any files`.
- **Cause:** Git treats spaces as separators for multiple files, and filenames are case-sensitive.
- **Fix:**
  - Wrap the filename in quotes: `git add "Hello world.py"`
  - Or stage all files at once: `git add .`
  - **Best Practice:** Use underscores (`_`) instead of spaces in filenames (e.g., `hello_world.py`).
