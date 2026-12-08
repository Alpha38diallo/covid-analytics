# 🦠 COVID Analytics

## 📌 Project Overview

COVID Analytics is a data analysis project exploring global COVID-19 mortality trends using daily deaths per million data.

The project focuses on cleaning, transforming, analyzing, and visualizing more than 600,000 observations from countries worldwide to uncover patterns, compare pandemic impacts, and identify mortality trends across regions.

This project demonstrates practical skills in:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Time Series Analysis
- Statistical Visualization
- Python Data Processing
- Data Storytelling

---

## 📊 Dataset

**Source:** Our World in Data (OWID)

### Initial Dataset

- Rows: **617,845**
- Columns: **4**

### Processed Dataset

- Rows: **607,861**
- Columns: **4**

### Cleaning Steps

- Removed aggregate entities (World, continents, regions)
- Standardized column names
- Converted dates to datetime format
- Removed invalid records
- Prepared data for analysis and visualization

---

## 🛠 Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- NumPy
- Git
- GitHub

---

## 📁 Project Structure

```text
covid-analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── dashboard/
│   └── assets/
│
├── notebooks/
│
├── src/
│   ├── transform.py
│   ├── analysis.py
│   └── visualization.py
│
├── database/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📈 Key Analysis Results

### Top Countries by Average Daily Deaths per Million

Countries with the highest average daily mortality rates during the pandemic:

- Peru
- Bulgaria
- North Macedonia
- France
- Bosnia and Herzegovina

### Top Countries by Peak Daily Deaths per Million

Countries experiencing the highest single-day mortality peaks:

- Gibraltar
- Montserrat
- Chile
- Wallis and Futuna
- Grenada

### Global Mortality Trends

Analysis of daily and monthly mortality trends reveals:

- Multiple global waves between 2020 and 2022
- Highest mortality levels during late 2020 through early 2022
- Significant decline after 2022
- Relatively low mortality levels from 2023 onward

### Country Comparisons

Comparative analysis highlights significant differences in mortality patterns between:

- France
- Germany
- United Kingdom
- United States

The project also examines the five most impacted countries based on average deaths per million.

### Correlation Analysis

The correlation heatmap reveals varying levels of similarity in mortality trends across countries.

Key observations:

- Strong correlation between the United Kingdom and United States
- Strong correlation between France and Germany
- Distinct mortality pattern observed for Peru

---

## 📊 Visualizations

The project generates eight visualizations:

1. Top 10 Countries by Average Daily Deaths per Million
2. Top 10 Countries by Peak Daily Deaths per Million
3. Global Daily COVID Death Trend
4. Distribution of Daily Deaths per Million
5. Monthly Global COVID Death Trend
6. Major Countries Comparison (7-Day Average)
7. Top 5 Most Impacted Countries (7-Day Average)
8. Country Correlation Heatmap

---

## 🖼️ Sample Visualizations

### Global Daily COVID Death Trend

![Global Trend](dashboard/assets/03_global_daily_trend.png)

### Major Countries Comparison

![Major Countries](dashboard/assets/06_major_countries_comparison.png)

### Top 5 Most Impacted Countries

![Top 5 Countries](dashboard/assets/07_top5_countries_comparison.png)

### Correlation Heatmap

![Heatmap](dashboard/assets/08_correlation_heatmap.png)

---

## 🚀 How to Run

### Clone the Repository

```bash
git clone https://github.com/Alpha38diallo/covid-analytics.git
cd covid-analytics
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Data Transformation

```bash
python3 src/transform.py
```

### Run Analysis

```bash
python3 src/analysis.py
```

### Generate Visualizations

```bash
python3 src/visualization.py
```

---

## 🎯 Skills Demonstrated

- Data Cleaning
- Data Transformation
- Exploratory Data Analysis (EDA)
- Data Visualization
- Time Series Analysis
- Statistical Analysis
- Python Programming
- Git & GitHub Workflow

---

## ⭐ Project Goals

This project was created to:

- Practice real-world data analysis workflows
- Strengthen Python and Pandas skills
- Improve data visualization techniques
- Build a professional data analytics portfolio
- Explore global COVID-19 mortality patterns

---

## 👨‍💻 Author

**Alpha Diallo**

Aspiring Data Engineer & Data Analyst passionate about building data-driven solutions, analytics projects, and scalable data pipelines.