# 100 Days of Python

A coding challenge to learn Python by building small projects over 100 consecutive days.

## Overview

This repository tracks my progress through the "100 Days of Python" challenge, where I complete one Python project per day for 100 days. Each day involves learning new concepts, building practical applications, and strengthening my Python skills.

## Project Structure

```
100daysofpython/
├── day000/
│   ├── main.py          # Day 0 project (solution)
│   └── README.md        # Student handout for the project
├── day001/
├── ...
├── day013/
│   ├── main.py          # Day 13 project (solution)
│   ├── art.py           # ASCII art used by the game
│   ├── data.py          # Game data (newer days split code into modules)
│   ├── README.md        # Student handout for the project
│   └── pyproject.toml   # uv project config (newer days)
├── day101/              # Bonus advanced project: enrollment forecast
├── instructions/
│   ├── day000.txt       # Plain-text copy of each student handout
│   └── ...
├── .gitignore
└── README.md
```

## Setup

### Prerequisites
- Python 3.12 or higher (some newer days require Python 3.14 — check the `pyproject.toml` in that day's folder)
- [uv](https://docs.astral.sh/uv/)

### Installation

1. Clone the repository:
```bash
git clone git@github.com:victorhugo81/100daysofpython.git
cd 100daysofpython
```

2. Move into the folder of the day you want to run:
```bash
cd day012
```

3. If the folder has a `pyproject.toml`, install its dependencies with uv:
```bash
uv sync
```

uv creates and manages a virtual environment for that project automatically. Earlier days (without a `pyproject.toml`) use only the standard library and need no install step.

## How to Run

Each day's project runs independently. From inside the day's folder:

```bash
uv run main.py
```

For days without a `pyproject.toml`, plain Python works too:

```bash
python3 main.py
```


## Using This Repo to Teach

Every project comes with a student handout that teachers can give to students who need to build it. Each handout includes:

- **Your Mission:** what to build
- **What You Will Practice:** the Python skills it covers
- **How It Works:** the rules, with example output
- **Step-by-Step Guide:** one function or feature at a time, with hints but no finished code
- **Before You Submit:** a checklist students can use to check their work (and teachers can use for grading)
- **Bonus Challenges:** extensions for students who finish early

The handouts come in two formats:

- `dayXXX/README.md`: formatted for reading on GitHub
- `instructions/dayXXX.txt`: plain text for printing, email or a learning platform

> **Note:** The `main.py` in each folder is a complete solution. Share only the handouts with students if you don't want them to see the answers.

## Topics Covered

- **Days 1-10:** Python Basics (Variables, Data Types, Loops, Conditionals)
- **Days 11-20:** Functions and Modules
- **Days 21-30:** Object-Oriented Programming
- **Days 31-40:** File Handling and Data Processing
- **Days 41-50:** Data Structures and Algorithms
- **Days 51-60:** Web Development
- **Days 61-70:** APIs and Libraries
- **Days 71-80:** Advanced Python Concepts
- **Days 81-90:** Projects and Problem Solving
- **Days 91-100:** Capstone Projects


## Project Index

| Day | Project Level | Project Description | Instructions |
|-----|---------------|---------------------|--------------|
| [000](https://github.com/victorhugo81/100daysofpython/blob/main/day000/main.py) | Beginner | Band Name Generator | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day000/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day000.txt) |
| [001](https://github.com/victorhugo81/100daysofpython/blob/main/day001/main.py) | Beginner | Tip Calculator | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day001/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day001.txt) |
| [002](https://github.com/victorhugo81/100daysofpython/blob/main/day002/main.py) | Beginner | The Pyramid Escape Room | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day002/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day002.txt) |
| [003](https://github.com/victorhugo81/100daysofpython/blob/main/day003/main.py) | Beginner | The Rock, Paper, Scissors Game | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day003/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day003.txt) |
| [004](https://github.com/victorhugo81/100daysofpython/blob/main/day004/main.py) | Beginner | Password Generator | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day004/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day004.txt) |
| [005](https://github.com/victorhugo81/100daysofpython/blob/main/day005/main.py) | Beginner | Number Guessing Game | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day005/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day005.txt) |
| [006](https://github.com/victorhugo81/100daysofpython/blob/main/day006/main.py) | Beginner | Age Calculator | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day006/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day006.txt) |
| [007](https://github.com/victorhugo81/100daysofpython/blob/main/day007/main.py) | Beginner | Dragon Ball Hangman Game | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day007/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day007.txt) |
| [008](https://github.com/victorhugo81/100daysofpython/blob/main/day008/main.py) | Beginner | Caesar Cipher Encoder & Decoder | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day008/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day008.txt) |
| [009](https://github.com/victorhugo81/100daysofpython/blob/main/day009/main.py) | Beginner | The Secret Auction | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day009/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day009.txt) |
| [010](https://github.com/victorhugo81/100daysofpython/blob/main/day010/main.py) | Beginner | The Calculator | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day010/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day010.txt) |
| [011](https://github.com/victorhugo81/100daysofpython/blob/main/day011/main.py) | Beginner | Blackjack Game | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day011/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day011.txt) |
| [012](https://github.com/victorhugo81/100daysofpython/blob/main/day012/main.py) | Beginner | Code Breaker | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day012/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day012.txt) |
| [013](https://github.com/victorhugo81/100daysofpython/blob/main/day013/main.py) | Beginner | Skyline Showdown | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day013/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day013.txt) |

### Bonus Project

| Day | Project Level | Project Description | Instructions |
|-----|---------------|---------------------|--------------|
| [101](https://github.com/victorhugo81/100daysofpython/blob/main/day101/main.py) | Advanced | Enrollment Forecast (pandas, NumPy, Matplotlib, linear regression) | [Handout](https://github.com/victorhugo81/100daysofpython/blob/main/day101/README.md) · [Text](https://github.com/victorhugo81/100daysofpython/blob/main/instructions/day101.txt) |


## License

This project is open source and available under the MIT License.

## Author

Created as part of the 100 Days of Python coding challenge.

---
