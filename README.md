# Summit & Stream Outfitters — Sales Performance Dashboard

## Project Overview

This interactive sales dashboard was developed for the ITS 46600 Data Visualization final project at Purdue University Northwest.

The dashboard is designed for regional sales managers to explore sales performance, profitability, customer behavior, and geographic revenue distribution through interactive visualizations and filters.

## Dashboard Features

- Five interactive filters: Year, Region, Category, Channel, and Customer Segment.
- Reset filters button to restore all filter selections.
- Five KPI cards: Revenue, Profit, Profit Margin, Orders, and Return Rate.
- Regional performance summary table.
- Weekly revenue trend with promotional and outage indicators.
- Quarterly sales composition chart.
- Horizontal bar chart showing profit margin by subcategory.
- Overall profit margin reference line.
- Geographic map showing revenue per 1,000 residents.
- Customer income versus lifetime spending scatterplot.
- Interactive transaction table with column selection and CSV export.
- Warning messages for empty selections.
- Four organized dashboard tabs for easier navigation.

## Dashboard Screenshots

### Overview

Displays the key performance indicators and regional performance summary table.

![Overview](screenshots/overview.png)

### Revenue Trend and Geographic Map

Displays weekly revenue trends and population-normalized revenue across states.

![Map](screenshots/map.png)

### Product Analysis

Displays quarterly sales composition and profit margin by subcategory.

![Product Analysis](screenshots/barchart.png)

### Customer Analysis

Displays the relationship between annual customer income and lifetime spending by customer segment.

![Customers](screenshots/customers.png)

### Data Table

Displays filtered transaction records with customizable columns and CSV download functionality.

![Data Table](screenshots/datatable.png)

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- OpenPyXL

## Installation and Setup

### 1. Clone the repository

```powershell
git clone https://github.com/ceelo1106/ITS466-Sales-Dashboard.git
cd ITS466-Sales-Dashboard
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell prevents the activation script from running, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 4. Install the required packages

```powershell
pip install -r requirements.txt
```

### 5. Run the dashboard

```powershell
streamlit run app.py
```

The dashboard should open automatically in your web browser at:

http://localhost:8501

## Project Structure

```text
ITS466-Sales-Dashboard/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── DataViz_Midterm_Synthetic_Dataset.xlsx
└── screenshots/
    ├── overview.png
    ├── barchart.png
    ├── customers.png
    ├── datatable.png
    └── map.png
```

## Filter Scope

| Dashboard Component | Applicable Filters |
|---|---|
| KPI Cards | Year, Region, Category, Channel |
| Regional Summary | Year, Region, Category, Channel |
| Weekly Revenue Trend | Year, Region, Category, Channel |
| Quarterly Sales Composition | Year, Region, Category, Channel |
| Profit Margin by Subcategory | Year, Region, Category, Channel |
| Geographic Map | Year, Region, Category, Channel |
| Customer Scatterplot | Region, Customer Segment |
| Transaction Data Table | Year, Region, Category, Channel |

The Customer Segment filter applies only to the customer scatterplot because customer information is stored in a separate worksheet from the transaction data.

## Testing and Validation

The dashboard was tested using individual filters, combinations of multiple filters, empty selections, and the reset filters button.

The transaction table was also tested for column selection and CSV export functionality.

Three key performance indicators were independently verified using Microsoft Excel:

| Metric | Excel Result | Dashboard Result |
|---|---:|---:|
| Total Revenue | $14,014,268.21 | $14.01M |
| Total Profit | $5,259,597.76 | $5.26M |
| Profit Margin | 37.5% | 37.5% |

The results were consistent, accounting for the rounded values displayed on the dashboard.

## Known Limitations

- The dataset is synthetic and does not represent actual company sales.
- Customer lifetime spending is not restricted by transaction year, category, or channel.
- Population-normalized revenue uses fixed 2023 population estimates.
- Empty transaction filter selections temporarily prevent access to the dashboard tabs.
- The reset filters button restores the sidebar filters but does not reset the transaction table's column selection.
- The dashboard is designed for local use and has not been publicly deployed.

## Future Improvements

- Support for regularly updated sales data.
- Additional customer-level analysis.
- Improved responsiveness for smaller screens.
- Independent handling of empty selections across dashboard tabs.
- Online deployment for remote access.

## Development Approach

Path A — LLM-Assisted Development.

ChatGPT was used to support implementation, troubleshooting, visualization design, layout improvements, and documentation.

The dashboard was manually tested, and selected numerical results were independently verified using Microsoft Excel.

Additional improvements were implemented following feedback from the course instructor to improve usability, navigation, and the presentation of sales information.

## Author

**Carlton Daka**

Purdue University Northwest

ITS 46600 — Data Visualization

Fall 2026