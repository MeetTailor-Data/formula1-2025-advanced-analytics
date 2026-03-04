# Formula 1 2025 Season Advanced Analytics Using Pandas & NumPy (Python)

## Project Description

The Formula 1 2025 Season Advanced Analytics project is a Python-based data analysis application that processes race result data from a CSV file. Using Pandas and NumPy, the program performs deep performance analysis on drivers, constructors (teams), and tracks across the season.

The project includes data cleaning, time conversion, statistical calculations, correlation analysis, improvement tracking, and dashboard-ready JSON preparation.

This project demonstrates real-world sports analytics and is suitable for intermediate learners aiming to build advanced data analysis portfolios.

The application executes once and displays all computed insights in the terminal.

---

## Features

* Load race data from CSV file
* Clean invalid race positions (NC, DQ)
* Convert lap times into numeric seconds
* Calculate positions gained per race
* Identify most consistent driver
* Find fastest average lap driver
* Compute grid vs finishing position correlation
* Identify best constructor by total points
* Detect driver gaining most positions on average
* Analyze lap speed vs finishing correlation
* Identify most competitive track
* Calculate highest average points per race
* Determine most improved driver (first vs last race)
* Prepare structured data for dashboard visualization

---

## Concepts Used

### Python Fundamentals

* File handling
* Variables and arithmetic operations
* Conditional logic
* Output formatting

### Pandas Concepts

* Reading CSV files using read_csv()
* Data cleaning using filtering and isin()
* Type conversion using to_numeric()
* String splitting and column expansion
* Grouping using groupby()
* Aggregation using sum(), mean(), std()
* Sorting using sort_values()
* Correlation analysis using corr()
* Index-based selection using first() and last()
* Lambda functions inside apply()

### NumPy Concepts

* Numerical operations
* Statistical computation
* Efficient column-based transformations

### Data Analytics Concepts

* Driver consistency analysis (standard deviation)
* Average lap speed evaluation
* Performance correlation study
* Constructor championship evaluation
* Improvement tracking across season timeline
* Track competitiveness measurement
* Dashboard-ready structured data generation

---

## Project Structure

```
formula1-2025-advanced-analytics/
│
├── f1_analysis.py
├── Formula1_2025Season_RaceResults.csv
└── README.md
```

---

## How to Run the Program

### Requirements

* Python 3.x installed
* Pandas library installed
* NumPy library installed

### Steps

1. Place the CSV dataset inside the project folder
2. Open terminal or command prompt
3. Navigate to the project directory
4. Run the following command:

```
python f1_analysis.py
```

---

## Operations Performed

```
Data Cleaning Phase
1. Remove invalid race results (NC, DQ)
2. Convert position to numeric
3. Convert fastest lap time to seconds
4. Calculate positions gained

Driver Performance Analysis
5. Most consistent driver (lowest position standard deviation)
6. Fastest average lap driver
7. Most positions gained (average)
8. Most improved driver (first vs last race)
9. Highest average points per race

Constructor & Team Analysis
10. Best constructor by total points
11. Top team by total points

Correlation Analysis
12. Grid vs finishing position correlation
13. Fastest lap vs finishing position correlation

Track Analysis
14. Most competitive track (smallest lap time gap)

Dashboard Preparation
15. Prepare sorted driver list by points
16. Prepare scatter data (grid vs finish)
17. Prepare team and track ranking data
```

---

## Sample Insights Generated

```
Most Consistent Driver: (lowest std deviation)
Fastest Average Lap: (lowest mean lap time)
Grid vs Position Correlation: 0.78
Best Constructor: (highest total points)
Most Improved Driver: (largest position improvement)
Most Competitive Track: (lowest lap time spread)
```

---

## Edge Cases Handled

* Invalid finishing positions removed before analysis
* Safe numeric conversion of lap time components
* Accurate correlation calculations
* Proper race sorting before improvement analysis
* Prevention of string-based sorting errors
* Limited dataset extraction for dashboard performance optimization

---

## Author

Meet Tailor

Python Programming Learner

---

## License

This project is created for learning and educational purposes only.

---

## Project Status

Completed

Last Updated: 2026
