# AI Evolution & Global Growth Analytics

## Project Overview

This project explores the growth of Artificial Intelligence (AI) research publications across the world from **2016 to 2024**.

Using Python, SQL, and Power BI, the project analyzes global publication trends, compares research output across countries, and identifies the leading contributors to AI research.

The objective is to transform raw publication data into meaningful insights through data analysis and interactive visualization.

## Project Objectives

- Analyze the global growth of AI scholarly publications.
- Identify countries leading AI research output.
- Compare publication trends across China, India, and the United States.
- Calculate year-over-year growth and long-term growth.
- Understand the contribution of leading countries to global AI publications.
- Build an interactive Power BI dashboard to communicate findings.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data exploration and analysis using Pandas |
| SQL (MySQL) | Data querying, aggregation, ranking, and analysis |
| Power BI | Interactive dashboards and data visualization |
| Excel / CSV | Dataset storage and preparation |
| GitHub | Project documentation and version control |

## Dataset

**Source:** Our World in Data – Annual Scholarly Publications on Artificial Intelligence

[View the original dataset](https://ourworldindata.org/grapher/annual-scholarly-publications-on-artificial-intelligence)

- Period covered: 2016–2024
- Original dataset: 1,613 records
- Main fields: Entity, Code, Year, and AI scholarly publications

The repository includes the original dataset and a prepared CSV export used for analysis.

## Project Structure

```text
AI-Evolution-Global-Growth-Analytics/
│
├── Data/
│   ├── AI_Raw_Dataset.csv
│   └── AI_Cleaned_Full_Dataset.csv
│
├── Python/
│   └── AI_Analysis.py
│
├── SQL/
│   └── AI_Analytics_Queries.sql
│
├── Power BI/
│   └── AI_Evolution_Global_Growth_Analytics.pbix
│
├── Screenshots/
│   ├── Executive_Overview.png
│   └── Country_Trends.png
│
└── README.md
```

## Key Findings

### Global AI Research Growth

- Global AI scholarly publications increased from **138,511 in 2016** to **423,018 in 2024**.
- This represents approximately **205.4% growth** over the period.
- Year-over-year growth in 2024 was approximately **3.90%**.

### Leading Countries in 2024

| Rank | Country | Publications |
|---:|---|---:|
| 1 | China | 116,434 |
| 2 | India | 52,054 |
| 3 | United States | 50,810 |
| 4 | United Kingdom | 15,494 |
| 5 | Germany | 12,793 |
| 6 | Japan | 10,873 |
| 7 | South Korea | 10,265 |
| 8 | Italy | 9,123 |
| 9 | Canada | 8,444 |
| 10 | France | 7,681 |

### Country Comparison

- China maintained the leading position in AI research publications.
- India reached 52,054 publications in 2024, slightly ahead of the United States at 50,810.
- The top 10 countries accounted for approximately **69.49%** of global AI publications in 2024.

## Power BI Dashboard

### 1. Executive Overview

![Executive Overview](Screenshots/Executive_Overview.png)

Provides a high-level view of global AI publication growth, key performance indicators, leading countries, and geographical distribution.

### 2. Country Trends & Global Competition

![Country Trends](Screenshots/Country_Trends.png)

Compares publication trends across China, India, and the United States from 2016 to 2024, supported by a year-wise comparison and key insights.

## Skills Demonstrated

- Data loading and exploration
- Data cleaning and preparation
- Python Pandas operations
- SQL filtering, aggregation, joins/CTEs, and window functions
- Ranking and year-over-year growth analysis
- Data visualization and dashboard development
- Analytical interpretation and insight communication

## How to Explore the Project

1. Browse the Python analysis script in the `Python` folder.
2. Review the SQL queries in the `SQL` folder.
3. Explore the datasets in the `Data` folder.
4. Open the Power BI `.pbix` file using Power BI Desktop.
5. View the dashboard screenshots in the `Screenshots` folder.

## Disclaimer

This project analyzes scholarly publication counts as an indicator of AI research output. Publication volume does not directly measure research quality, impact, or innovation.

---

**Created as a hands-on data analytics portfolio project.**