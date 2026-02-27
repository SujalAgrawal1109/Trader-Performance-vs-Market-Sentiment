import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_analysis_pipeline():
    print("🚀 Starting Data Analysis Pipeline...")

    # 1. Load Datasets
    try:
        historical_df = pd.read_csv('historical_data.csv')
        sentiment_df = pd.read_csv('fear_greed_index.csv')
        print("✅ Data loaded successfully.")
    except FileNotFoundError as e:
        print(f"❌ Error: {e}. Please ensure CSV files are in the same directory.")
        return

    # 2. Preprocessing & Timestamp Alignment
    # Standardize historical timestamps to Date objects
    historical_df['Timestamp IST'] = pd.to_datetime(historical_df['Timestamp IST'], dayfirst=True)
    historical_df['Date'] = historical_df['Timestamp IST'].dt.date

    # Standardize sentiment dates
    sentiment_df['date'] = pd.to_datetime(sentiment_df['date']).dt.date

    # Merge datasets on the daily date
    merged_df = pd.merge(historical_df, sentiment_df, left_on='Date', right_on='date', how='inner')
    
    # Filter for realized trades (PnL != 0)
    trades_df = merged_df[merged_df['Closed PnL'] != 0].copy()

    # 3. Sentiment Performance Calculation
    summary = trades_df.groupby('classification').agg(
        Trade_Count=('Closed PnL', 'count'),
        Total_PnL=('Closed PnL', 'sum'),
        Avg_PnL=('Closed PnL', 'mean'),
        Total_Fees=('Fee', 'sum'),
        Wins=('Closed PnL', lambda x: (x > 0).sum())
    ).reset_index()

    # Calculate Derived Metrics
    summary['Win_Rate'] = (summary['Wins'] / summary['Trade_Count']) * 100
    summary['Net_PnL'] = summary['Total_PnL'] - summary['Total_Fees']
    summary = summary.sort_values(by='Win_Rate', ascending=False)

    # 4. Visualization Suite
    sns.set_theme(style="whitegrid")

    # Chart 1: Win Rate by Sentiment
    plt.figure(figsize=(10, 6))
    sns.barplot(x='classification', y='Win_Rate', data=summary, palette='viridis')
    plt.title('Win Rate (%) vs. Market Sentiment Classification')
    plt.ylabel('Win Rate (%)')
    plt.ylim(0, 100)
    plt.savefig('win_rate_sentiment.png')
    plt.close()

    # Chart 2: Net PnL by Sentiment
    plt.figure(figsize=(10, 6))
    sns.barplot(x='classification', y='Net_PnL', data=summary, palette='magma')
    plt.title('Net Profit (USD) vs. Market Sentiment Classification')
    plt.ylabel('Net PnL (USD)')
    plt.savefig('pnl_sentiment.png')
    plt.close()

    # Chart 3: Equity Curve (Cumulative PnL)
    merged_df['Cumulative_PnL'] = merged_df['Closed PnL'].cumsum()
    plt.figure(figsize=(12, 6))
    plt.plot(merged_df['Timestamp IST'], merged_df['Cumulative_PnL'], color='dodgerblue', linewidth=2)
    plt.title('Cumulative Trading Performance (Equity Curve)')
    plt.xlabel('Date')
    plt.ylabel('PnL (USD)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('cumulative_pnl.png')
    plt.close()

    # 5. Export Summary
    summary.to_csv('sentiment_performance_summary.csv', index=False)
    
    print("✅ Pipeline Complete. Generated files:")
    print("   - win_rate_sentiment.png")
    print("   - pnl_sentiment.png")
    print("   - cumulative_pnl.png")
    print("   - sentiment_performance_summary.csv")

if __name__ == "__main__":
    run_analysis_pipeline()