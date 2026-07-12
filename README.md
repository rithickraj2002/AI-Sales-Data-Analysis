# Superstore Sales Data Analysis

A Python data analysis project that explores an e-commerce sales dataset to uncover trends in sales performance, regional patterns, customer segments, and shipping efficiency.

## Project Overview

This project analyzes the `train.CSV.csv` dataset using Python, pandas, matplotlib, and seaborn. The goal is to transform raw transactional data into clear business insights supported by summary tables and visualizations.

## Key Questions

This analysis focuses on questions such as:

- Which product categories generate the most sales?
- Which regions and states contribute the most revenue?
- Which customer segment is the strongest driver of sales?
- How do sales change over time?
- What does the shipping delay distribution look like?

## Dataset

The dataset includes order-level records with fields such as:

- Order and ship dates
- Customer and segment information
- Geography such as city, state, and region
- Product category and sub-category
- Sales values

## Tools Used

- Python
- pandas
- numpy
- matplotlib
- seaborn

## Analysis Workflow

The notebook and script in this project follow a simple workflow:

1. Load the dataset
2. Parse and clean date columns
3. Engineer useful features such as shipping delay and order month
4. Aggregate sales by category, region, segment, and state
5. Visualize the results with charts

## Main Insights

The analysis highlights several patterns:

- **Technology** is the top revenue-generating category.
- The **West** and **East** regions contribute the most sales.
- The **Consumer** segment is the largest customer group by sales.
- **California** and **New York** lead all states in sales volume.
- Monthly sales vary over time, suggesting seasonality.
- Shipping is generally fast, with most orders delivered within a few days.

## Visualizations

The project includes the following charts:

- Sales by category
- Sales by region
- Sales by segment
- Top 10 states by sales
- Monthly sales trend
- Shipping delay distribution

## Repository Structure

```text
.
├── train.CSV.csv
├── analysis.py
└── README.md
```

## How to Run

### 1. Install dependencies

```bash
pip install pandas numpy matplotlib seaborn
```

### 2. Run the analysis

If you are using a Python script:

```bash
python analysis.py
```

If you are using a notebook, open the notebook and run the cells in order.

## Expected Output

Running the analysis will print summary tables and display charts that help explain sales performance and operational patterns in the dataset.

## Future Improvements

Potential next steps for this project include:

- Adding profit analysis if profit data is available
- Expanding the time-series view to include month-over-month growth
- Building a dashboard for interactive exploration
- Analyzing product sub-categories in more detail
- Investigating relationships between shipping delay and sales performance

## License

This project is intended for educational and analytical use.
