# Installation

## Requirements

+ OS: Windows, macOS or Linux
+ Python 3.8 to 3.13 (tested on Python 3.12)
+ pygame 2.6 (installed in the steps below)
+ A screen that fits a __1120 x 864__ window
+ About 20 MB of disk space

## 1. Check that Python is installed

Open a terminal (PowerShell on Windows) and run:

```shell
python --version
```

On macOS and Linux, use `python3` instead of `python` here and in the steps below.

If you see `Python 3.8` or newer (up to 3.13), you're ready. If not, download Python from [python.org](https://www.python.org/downloads/). On Windows, tick __"Add python.exe to PATH"__ in the installer.

## 2. Get the game

Clone the repository:

```shell
git clone https://github.com/ckobayashi714/DinoMaze.git
cd DinoMaze
```

Or, on the GitHub page, click __Code__ > __Download ZIP__, extract it, and open a terminal in the extracted `DinoMaze` folder.

## 3. Create a virtual environment and install pygame

A virtual environment keeps pygame inside this project instead of installing it for your whole computer.

__Windows (PowerShell):__

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell refuses to run `Activate.ps1`, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again.

__macOS / Linux:__

```shell
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

When the environment is active, your prompt starts with `(.venv)`.

## 4. Run the game

From the `DinoMaze` folder, with the environment active:

```shell
python game.py
```

Run it from inside the `DinoMaze` folder: the game loads its images and sounds from paths relative to that folder.

If you see the __DINO MAZE__ title screen and hear music, the installation worked. Have fun!

## Playing again later

You only need to install once. Next time, open a terminal in the `DinoMaze` folder, activate the environment (step 3, second line) and run `python game.py`.

## Using VS Code

The repository includes `.vscode/settings.json`, which points VS Code at the `.venv` interpreter on Windows. On macOS or Linux, or if VS Code picks a different Python, open the command palette and run __Python: Select Interpreter__, then choose the one in `.venv`.

## Troubleshooting

+ __`No module named pygame`__: the virtual environment isn't active, or pygame wasn't installed into it. Activate it (step 3) and run `pip install -r requirements.txt` again.
+ __`FileNotFoundError` for an image or sound__: you started the game from another folder. `cd` into `DinoMaze` first.
+ __pip tries to build pygame from source and fails__: your Python is newer than the pygame release supports. Install Python 3.12 or 3.13 and create the virtual environment with it.
