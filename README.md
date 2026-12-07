# Summit & Stream Outfitters - Sales Dashboard

## Project Overview

This interactive sales dashboard was developed for the ITS 46600
Data Visualization final project using Streamlit, Python, Pandas
and Plotly.

The dashboard allows users to explore synthetic sales and customer
data from 2023 to 2025.

## Features

- Five interactive filters with a Reset button
- Five KPI cards: Revenue, Profit, Profit Margin, Orders and Return Rate
- Weekly revenue line chart with promotion and outage windows
- Quarterly stacked column chart by category
- Horizontal profit margin bar chart by subcategory
- Customer income versus lifetime spending scatterplot
- Choropleth map showing revenue per 1,000 residents
- Interactive data table with column selection and CSV export
- Warning message when no data matches the selected filters

## How to Run

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

The dashboard opens at http://localhost:8501.

Press Ctrl + C to stop the application.

## Project Files

- app.py - Dashboard source code
- requirements.txt - Required Python packages
- data/DataViz_Midterm_Synthetic_Dataset.xlsx - Original dataset
- README.md - Project documentation
- .gitignore - Files excluded from Git

## Limitations

- The dataset is synthetic and does not represent a real company.
- The dashboard covers data from 2023 to 2025.
- The customer scatterplot responds only to Region and Customer Segment.
- Sales KPIs, transaction charts and the data table do not respond
  to the Customer Segment filter.

## Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/overview.png)

### Profit Margin Analysis
![Profit Margin Analysis](screenshots/bar-chart.png)

### Geographic Revenue Analysis
![Geographic Revenue Analysis](screenshots/map.png)

### Customer Analysis
![Customer Analysis](screenshots/customers.png)

### Interactive Data Table
![Interactive Data Table](screenshots/datatable.png)

## Development Approach

Path A - LLM-assisted development.

ChatGPT was used to assist with implementation, troubleshooting
and testing. Dashboard results were independently validated
against the original Excel workbook.

## Author

Carlton Daka

Purdue University Northwest

ITS 46600 - Data Visualization