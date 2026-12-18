# 🍽️ World Zomato Network Analysis

An interactive dashboard built with **Plotly Dash** that explores Zomato's restaurant network across the world: where it operates, how restaurants are rated, which offer online delivery, and how price relates to quality.

## Features

- **KPI cards:** restaurants worldwide, in the selected country, and in the selected city
- **Global presence:** pie chart of restaurants by country
- **Top 10 cities** for any selected country
- **Online delivery breakdown** across top cities
- **Cost for two vs. rating** scatter plot per city, with restaurant names on hover
- **Rating distribution** donut chart, filterable by rating tier
- **World choropleth map** showing restaurant counts by rating tier

## Tech Stack

Python · Dash · Plotly Express · Pandas

## Getting Started

```bash
git clone https://github.com/<your-username>/zomato-dashboard.git
cd zomato-dashboard
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:8050 in your browser.

## Dataset

Zomato restaurant data loaded from a hosted CSV (country, city, cost for two, rating, delivery options, and more).

## Author

Created by (https://github.com/Gift-the-glitch)
