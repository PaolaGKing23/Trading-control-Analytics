
import pandas as pd

df = pd.read_csv('../data/precious_metals_trades.csv')

# Committed Metal Position
position_summary = (
    df.groupby(['Metal'])['Quantity_Oz']
    .sum()
    .reset_index()
)

# P&L by Segment
pnl_summary = (
    df.groupby(['Segment'])['PnL_USD']
    .sum()
    .reset_index()
)

print("\n=== Committed Metal Position ===")
print(position_summary)

print("\n=== P&L by Segment ===")
print(pnl_summary)

# Export reports
position_summary.to_csv('../data/metal_position_report.csv', index=False)
pnl_summary.to_csv('../data/pnl_summary_report.csv', index=False)

print("\nReports generated successfully.")
