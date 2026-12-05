# Set up your computer for pylearn

Read this first. The lessons are Python files, and Python has to be on your computer before you can run one. This guide takes a brand new Mac or Windows computer to the point where you can run your first lesson, with an AI instructor sitting next to you in your editor.

It takes about 30 minutes. Each step says why it is there before it says what to do. Where Mac and Windows differ, you get two short sections. Do only the one for your computer.

When you finish you will have:

1. Python 3.12 or newer
2. VS Code, the editor you will read and run lessons in
3. the course folder on your computer
4. a virtual environment for the course
5. `learn.py progress` running
6. Claude in VS Code as your instructor

## Step 1. Open a terminal

A terminal is a window where you type a command and press Enter. You will use one for every step below, and the course runner (`learn.py`) is started from it.

**macOS.** Press Command+Space, type `Terminal`, and press Enter.

**Windows.** Press the Windows key, type `PowerShell`, and press Enter. Use "Windows PowerShell" (the blue window). Do not use the older "Command Prompt", because the commands in this guide are written for PowerShell.

Anything in a box that starts with `$` is a command you type. Leave the `$` out and press Enter at the end of the line.

## Step 2. Install Python

First, check whether you already have it. Type this and press Enter:

macOS:

```
$ python3 --version
```

Windows:

```
$ py --version
```

If you see `Python 3.12.0` or any higher number (3.13, 3.14), skip to step 3. If you see a lower number, an error, or a window that opens the Microsoft Store, install Python with the steps below.

### macOS

1. Go to https://www.python.org/downloads/ and click the yellow "Download Python 3.x" button. Pick the newest version.
2. Open the downloaded `.pkg` file and click Continue until it finishes.
3. Close the terminal window and open a new one. This matters: an old terminal does not know about the new Python.
4. Check it:

```
$ python3 --version
```

On a Mac the command is `python3`. The plain command `python` often does not exist, and that is normal.

### Windows

1. Go to https://www.python.org/downloads/ and click the yellow "Download Python 3.x" button.
2. Open the downloaded `.exe` file.
3. On the first screen, tick the box **Add python.exe to PATH** at the bottom. This box is why a Windows terminal can find Python at all. If you skip it, you will get "command not found" later.
4. Click "Install Now" and wait for "Setup was successful".
5. Close PowerShell and open a new one. An old window does not know about the new Python.
6. Check it:

```
$ python --version
```

On Windows both `python` and `py` work. `py` is the Python launcher, which also finds Python if the PATH box was missed. This guide writes `python`. If `python` fails for you and `py` works, type `py` instead everywhere.

The version must say 3.12 or higher. If it says something lower, you have two Pythons. See "It did not work", problem 2.

## Step 3. Install VS Code

VS Code is a free editor from Microsoft. You read each lesson in it, and the AI instructor in step 7 lives inside it.

1. Go to https://code.visualstudio.com/ and download the version for your system (the big blue button picks the right one).
2. macOS: open the downloaded zip, then drag Visual Studio Code into your Applications folder. Windows: run the installer and accept the defaults.
3. Start VS Code.

Now add the Python extension, which lets VS Code understand and run Python:

1. Click the Extensions icon on the left side (four squares), or press Command+Shift+X (macOS) or Ctrl+Shift+X (Windows).
2. Type `Python` in the search box.
3. Install the one named **Python** whose publisher is **Microsoft**.

## Step 4. Get the course folder

The lessons, `learn.py` and `toolkit.py` all live in one folder called `pylearn`. You need it on your computer, in a place you can find again, such as your Documents folder.

The course is at https://github.com/roycekim99/pylearn. Pick one of the two ways below. The zip is the easier one if you have not used Git.

### Download the zip

1. Open https://github.com/roycekim99/pylearn in your web browser.
2. Click the green **Code** button, then **Download ZIP**. You get a file called `pylearn-main.zip`.
3. macOS: open your Downloads folder and double-click the zip if it is not unzipped already. Windows: right-click the zip, choose **Extract All**, and click Extract.
4. You now have a folder called `pylearn-main`. On Windows there may be a second `pylearn-main` folder inside the first one. Take the one that has `learn.py` directly inside it.
5. Rename that folder to `pylearn` and move it into your Documents folder.

### Or use git clone

This needs Git on your computer. macOS offers to install it the first time you type `git`. On Windows, install it from https://git-scm.com/downloads and open a new PowerShell window afterwards.

macOS:

```
$ cd ~/Documents
$ git clone https://github.com/roycekim99/pylearn.git
```

Windows:

```
$ cd $HOME\Documents
$ git clone https://github.com/roycekim99/pylearn.git
```

If Windows says it cannot find that path, your Documents folder may be inside OneDrive. Run `cd $HOME` instead, and the `pylearn` folder will be made in your user folder.

### Open the folder in VS Code

1. In VS Code choose File, then Open Folder.
2. Pick the `pylearn` folder, the one that has `learn.py` directly inside it.
3. If VS Code asks "Do you trust the authors of the files in this folder?", choose Yes.

The folder name in the left panel should be `pylearn`, and `learn.py` should be right below it. If you see one more `pylearn` folder inside it, open that inner one instead.

## Step 5. Make a virtual environment

Python programs you install later (for example in chapter 08) go into one shared place by default. A virtual environment is a private copy of Python for one project, so what you install for the course cannot break anything else. Making one now is a habit worth having from day one. Chapter 08, lesson 04 (`08_modules_and_packages/04_venv_pip_pyproject.py`) explains how it works. For now you only need to make one and turn it on.

In VS Code, open its built-in terminal with Terminal, then New Terminal. It opens already inside your `pylearn` folder, which is what you want. (You can also use the terminal from step 1 if you first move into the folder with `cd`.)

### macOS

```
$ python3 -m venv .venv
$ source .venv/bin/activate
```

### Windows

```
$ python -m venv .venv
$ .venv\Scripts\Activate.ps1
```

If PowerShell answers with a red error that says "running scripts is disabled on this system", Windows is blocking the activation script for safety. Allow your own user to run scripts, then try the activate line again:

```
$ Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Type `Y` if it asks to confirm. This only changes things for your user account.

### Both systems

When it worked, your prompt starts with `(.venv)`. That means the environment is on. Each time you open a new terminal for the course, run the activate line again. Python is now the copy inside `.venv`, and on both systems you can type `python` from here on.

Tell VS Code to use it too. Press Command+Shift+P (macOS) or Ctrl+Shift+P (Windows), type `Python: Select Interpreter`, and pick the one that has `.venv` in its path. VS Code may also pop up a box offering to use the new environment: click Yes.

## Step 6. Run your first lesson

In the terminal, with `(.venv)` showing:

```
$ python learn.py progress
```

The runner runs every lesson quietly and prints a scoreboard. It takes 10 to 30 seconds. It should look like this:

```
pylearn — progress (this runs every lesson quietly; be patient)

  00  Start here                                 0/17  .................
  01  Basics                                     0/42  ..........
  ...
  total: 0/732
```

The zeros are right. You have not solved any exercises yet. The numbers on your screen may differ a little as lessons are added.

Now run the setup check lesson:

```
$ python learn.py 00 1
```

Read its output from the top. Every line starting with `>` is a line from the lesson file, echoed so you can match output to code. You should see your Python version, `inside_venv -> True`, and the number of chapter folders (18 or more). The last box says `exercises: 0/7 passing`. Then open `00_start_here/01_check_your_setup.py` in VS Code, read it, and solve the three exercises. The lesson's last box turns to `exercises: 7/7 passing` when you are done.

If the lesson says "You are NOT inside a virtual environment", redo step 5. If it prints a traceback, go to "It did not work".

## Step 7. Claude as your instructor

This part gives you an AI helper inside VS Code that knows the course. It explains things, asks you questions, and gives hints. The guide for it is a separate file: open `00_start_here/AI_INSTRUCTOR.md` and follow it.

## It did not work

**1. "command not found", "not recognized", or a Microsoft Store window opens.** Your terminal cannot find Python.
- Close the terminal and open a new one. Installing changes what a terminal knows, and only new terminals see it.
- macOS: type `python3`, not `python`.
- Windows: try `py --version`. If that works, Python is installed but was not added to PATH. Use `py` for now, or run the installer again, choose Modify, and tick **Add python.exe to PATH**.
- If the Microsoft Store opens, Windows is redirecting an empty `python` shortcut. Install Python from python.org as in step 2.

**2. The version is lower than 3.12.** You have an older Python as well as the new one, and the terminal found the old one first.
- macOS: type `python3.13 --version` (or `python3.12`). If that works, use it to make your environment in step 5.
- Windows: type `py -3.13 --version` (or `py -3.12`) and use that instead of `python` in step 5. Once the environment is on, `python` is the right one.
- The runner `learn.py` also tells you this in plain words if the version is too old.

**3. The activate line is blocked (Windows).** See the red error text in step 5 and run the `Set-ExecutionPolicy` line there.

**4. `python: can't open file '...learn.py'` or "No such file".** You are in the wrong folder. Type `pwd` and read the path. It must end in `pylearn`. If it does not, use `cd` to go into the folder, or open a new VS Code terminal after step 4. The setup lesson prints 0 chapter folders in this case.

**5. There is no `(.venv)` in the prompt.** The environment is off. Run the activate line from step 5 again. A new terminal always starts with it off.

**6. Still stuck.** Copy the exact error text and the command that caused it into Claude (step 7 once it is set up), or search the error message online.

## Where these steps come from

Python installers: https://docs.python.org/3/using/mac.html and https://docs.python.org/3/using/windows.html. VS Code and the Python extension: https://code.visualstudio.com/docs/python/python-tutorial. Virtual environments: https://docs.python.org/3/library/venv.html. PowerShell execution policy: https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_execution_policies.
