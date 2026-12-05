# Day 101 Project: Enrollment Forecast

## Your Mission

A school wants to know how many students to expect over the next five years. Use its past enrollment numbers to **predict the future** with linear regression, then produce a results table, a CSV file and a chart.

This is an advanced project. It uses outside libraries for data analysis instead of only built-in Python.

## What You Will Practice

- Installing and using libraries: **pandas**, **NumPy** and **Matplotlib**
- Reading and writing **CSV files** with pandas
- **Linear regression:** fitting a straight line to data with `np.polyfit()`
- Building file paths with `pathlib`
- Making and saving a chart

## How the Program Works

1. Read `data/enrollment.csv`, which has a `Year` column (like `2019-20`) and a `Students` column.
2. If the file doesn't exist, print a helpful message and stop.
3. Fit a straight line through the past data: student count against starting year.
4. Use the line to predict enrollment for the **next 5 school years**. Round the predictions to whole students.
5. Print a table of the predictions and the trend (how many students are gained or lost per year).
6. Save the predictions to `output/enrollment_forecast.csv`.
7. Save a chart to `output/enrollment_forecast.png` showing:
   - The actual numbers as a solid line
   - The predictions as a dashed line
   - The number of students above each point
   - Every school year labeled on the x-axis

### Example Output

```
=======================================================
ENROLLMENT FORECAST RESULTS
=======================================================
   Year  Predicted Students
2026-27                7596
2027-28                7404
2028-29                7211
...

Trend: -192.6 students per year
=======================================================
```

## Project Files

```
day101/
├── data/
│   └── enrollment.csv     # Provided by your teacher (or make your own)
├── output/                # Created by your program
├── main.py
└── pyproject.toml
```

`enrollment.csv` should look like this:

```
Year,Students
2019-20,8972
2020-21,8721
2021-22,8572
```

## Setup

This project needs three libraries. From inside the `day101` folder, run:

```bash
uv sync
```

Then run the program with:

```bash
uv run main.py
```

## Step-by-Step Guide

### Step 1: Find your files
Use `pathlib` to build paths relative to `main.py`, so the program works no matter which folder you run it from:

```python
base_dir = Path(__file__).resolve().parent
data_file = base_dir / "data" / "enrollment.csv"
```

Create the `output` folder if it doesn't exist (`mkdir(exist_ok=True)`). If the data file is missing, print a message and stop.

### Step 2: Load the data
Read the CSV with `pd.read_csv()` and sort it by `Year`.

### Step 3: Turn years into numbers
A regression needs numbers, but `"2019-20"` is text. Take the part before the dash and convert it: `"2019-20"` → `2019`.

### Step 4: Fit the line
`np.polyfit(x, y, 1)` finds the straight line that best fits your data. It returns the **slope** (`m`: students gained or lost per year) and the **intercept** (`b`).

### Step 5: Predict
Make the next 5 years after the last year in the data. For each one, predicted students = `m × year + b`, rounded to a whole number. Turn the years back into labels like `2026-27`.

### Step 6: Show and save the results
Put the years and predictions in a pandas `DataFrame`. Print it, then save it with `.to_csv(path, index=False)`.

### Step 7: Make the chart
Use Matplotlib to plot the actual and predicted lines, add value labels, axis labels, a title, a legend and a light grid. Save it with `plt.savefig()`, then call `plt.close()`.

## Before You Submit: Checklist

- [ ] `uv run main.py` runs without errors
- [ ] A missing data file shows a helpful message instead of crashing
- [ ] Exactly 5 future years are predicted, labeled like `2026-27`
- [ ] Predictions are whole numbers
- [ ] The trend shows how many students per year are gained or lost
- [ ] `output/enrollment_forecast.csv` is created with the predictions
- [ ] The chart shows actual and predicted data in different line styles, with labels and a legend
- [ ] The program works when run from a different folder

## Bonus Challenges

1. **How good is the fit?** Calculate and print the R² value, which shows how well the line matches the past data.
2. **Choose the range.** Let the user choose how many years to predict.
3. **Compare schools.** Add a second school's data and draw both forecasts on one chart.
