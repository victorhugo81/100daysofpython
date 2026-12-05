# 100 Days of Python

A coding challenge to learn Python by building small projects over 100 consecutive days.

## Overview

This repository tracks my progress through the "100 Days of Python" challenge, where I complete one Python project per day for 100 days. Each day involves learning new concepts, building practical applications, and strengthening my Python skills.

## Project Structure

```
100daysofpython/
├── day000/
│   └── main.py          # Day 0 project
├── day001/
│   └── main.py          # Day 1 project
├── ...
├── day012/
│   ├── main.py          # Day 12 project
│   ├── art.py           # ASCII art used by the game
│   ├── pyproject.toml   # uv project config (newer days)
│   └── uv.lock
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

| Day | Project Level | Project Description |
|-----|---------------|---------------------|
| [000](https://github.com/victorhugo81/100daysofpython/blob/main/day000/main.py) | Beginner | Band Name Generator |
| [001](https://github.com/victorhugo81/100daysofpython/blob/main/day001/main.py) | Beginner | Tip Calculator |
| [002](https://github.com/victorhugo81/100daysofpython/blob/main/day002/main.py) | Beginner | The Pyramid Escape Room |
| [003](https://github.com/victorhugo81/100daysofpython/blob/main/day003/main.py) | Beginner | The Rock, Paper, Scissors Game |
| [004](https://github.com/victorhugo81/100daysofpython/blob/main/day004/main.py) | Beginner | Password Generator |
| [005](https://github.com/victorhugo81/100daysofpython/blob/main/day005/main.py) | Beginner | Number Guessing Game |
| [006](https://github.com/victorhugo81/100daysofpython/blob/main/day006/main.py) | Beginner | Age Calculator |
| [007](https://github.com/victorhugo81/100daysofpython/blob/main/day007/main.py) | Beginner | Dragon Ball Hangman Game |
| [008](https://github.com/victorhugo81/100daysofpython/blob/main/day008/main.py) | Beginner | Caesar Cipher Encoder & Decoder |
| [009](https://github.com/victorhugo81/100daysofpython/blob/main/day009/main.py) | Beginner | The Secret Auction |
| [010](https://github.com/victorhugo81/100daysofpython/blob/main/day010/main.py) | Beginner | The Calculator |
| [011](https://github.com/victorhugo81/100daysofpython/blob/main/day011/main.py) | Beginner | Blackjack Game |
| [012](https://github.com/victorhugo81/100daysofpython/blob/main/day012/main.py) | Beginner | Code Breaker |
| [013](https://github.com/victorhugo81/100daysofpython/blob/main/day013/main.py) | Beginner | Skyline Showdown |


## License

This project is open source and available under the MIT License.

## Author

Created as part of the 100 Days of Python coding challenge.

---
