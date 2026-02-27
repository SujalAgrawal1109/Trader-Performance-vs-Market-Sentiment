Crypto Sentiment & Performance Analysis

This project analyzes the correlation between market psychology (via the Crypto Fear & Greed Index) and historical trading execution data. By aligning trade-level PnL (Profit and Loss) with daily sentiment scores, the project identifies which market conditions yield the highest win rates and profitability.

📊 Project Overview
The analysis processes over 211,000 trade records to answer a core question: Does market sentiment act as a reliable indicator for trading success?

Key Features:
Data Cleaning: Standardization of ISO/IST timestamps and handling of large-scale CSV datasets.

Sentiment Alignment: Merging granular trade data with daily Fear & Greed classifications.

Performance Metrics: Calculation of Win Rates, Total Net PnL (after fees), and Average PnL per Sentiment category.

Visualizations: Generation of Equity Curves and Sentiment-based performance bar charts.

📁 Repository Structure

├── historical_data.csv       # Granular trade execution data
├── fear_greed_index.csv      # Daily historical sentiment scores
├── Crypto_Analysis.ipynb     # Jupyter Notebook for interactive analysis
├── main.py                   # Python script version of the analysis
├── requirements.txt          # Python dependencies
└── outputs/                  # Generated charts and summary reports

Setup and Installation

1. Prerequisites
Ensure you have Python 3.8+ installed on your system.

2. Clone and Prepare Environment
# Navigate to your project folder
cd your-project-folder

# (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required libraries
pip install pandas matplotlib seaborn numpy

How to Run
Option 1: Interactive Notebook (Recommended)
1.Open your terminal and launch Jupyter:

jupyter notebook

2.Open Crypto_Analysis.ipynb.

3.Ensure the two .csv files are in the same directory.

4.Run all cells to generate the interactive plots and the sentiment_performance_summary.csv.

Option 2: Python Script
If you prefer running a single command:
           python main.py

This will automatically process the data and save three image files (win_rate_sentiment.png, pnl_sentiment.png, and cumulative_pnl.png) to your directory.

📈 Data Insights Summary
Based on the provided datasets, the project reveals:

Extreme Greed: Highest Win Rate (~89%).

Fear: Highest Total Net PnL (indicates successful "buy the dip" behavior).

Extreme Fear: Lowest performance, suggesting a need for tighter risk management during panic cycles.

🛠️ Built With
Pandas - Data manipulation and cleaning.

Matplotlib - Static plotting and charts.

Seaborn - Statistical data visualization.

Fear & Greed API - Source of market sentiment data.

📝 License
This project is for educational and analytical purposes. Trading involves risk; use these findings as a supplement to, not a replacement for, professional financial advice.