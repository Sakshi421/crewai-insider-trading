import os
import pandas as pd
import matplotlib.pyplot as plt

class DataVisualizer:
    def __init__(self):
        self.reports_dir = "reports"
        os.makedirs(self.reports_dir, exist_ok=True)

    def plot_top_companies(self, top_transactions):
        # Convert the list of transactions into a DataFrame
        if not top_transactions:
            print("[VISUALIZER] No data to plot!")
            return None

        df = pd.DataFrame(top_transactions)

        # If company names are missing, use transaction IDs instead
        if "company" in df.columns:
            x_labels = df["company"]
        elif "issuerName" in df.columns:
            x_labels = df["issuerName"]
        else:
            x_labels = [f"Trade {i+1}" for i in range(len(df))]

        # Ensure transaction values exist
        if "transaction_value" in df.columns:
            y_values = df["transaction_value"]
        else:
            # Fallback: calculate from shares × price if not provided
            df["transaction_value"] = df["shares"].astype(float) * df["price"].astype(float)
            y_values = df["transaction_value"]

        # Plot the bar chart
        plt.figure(figsize=(10, 6))
        bars = plt.bar(x_labels, y_values, color="skyblue", edgecolor="black")

        plt.xlabel("Company / Issuer", fontsize=12)
        plt.ylabel("Transaction Value (USD)", fontsize=12)
        plt.title("Top 10 Insider Trades by Transaction Value", fontsize=14)
        plt.xticks(rotation=45, ha="right")

        # Annotate bars with values
        for bar in bars:
            yval = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2, yval, f"${yval:,.0f}",
                     ha="center", va="bottom", fontsize=9)

        # Save the chart
        chart_path = os.path.join(self.reports_dir, "top_companies_chart.png")
        plt.tight_layout()
        plt.savefig(chart_path)
        plt.close()

        print(f"[VISUALIZER] Chart saved at: {chart_path}")
        return chart_path



