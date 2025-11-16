# reusable_analysis_client_friendly.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from rich.console import Console
from rich.table import Table
from rich import box

console = Console()

# ---------------------------------------
# Load Excel file
# ---------------------------------------
def load_data(file_path):
    try:
        df = pd.read_excel(file_path, engine='openpyxl')
        if 'frame#' in df.columns:
            df.set_index('frame#', inplace=True)
        console.print(f"\n✅ Data loaded from [bold blue]{file_path}[/bold blue] successfully.\n")
        return df
    except Exception as e:
        console.print(f"❌ Failed to load file: {e}")
        return None

# ---------------------------------------
# Basic statistics summary
# ---------------------------------------
def basic_statistics(df):
    stats = pd.DataFrame({
        "Mean": df.mean(),
        "Median": df.median(),
        "Min": df.min(),
        "Max": df.max(),
        "Range": df.max() - df.min()
    })
    table = Table(title="📊 Data Summary", box=box.ROUNDED)
    table.add_column("Column", style="cyan")
    for col in stats.columns:
        table.add_column(col, justify="right")
    for idx, row in stats.iterrows():
        table.add_row(idx, *(f"{val:.3f}" for val in row))
    console.print(table)
    console.print("➡ Interpretation: Shows average, typical, min/max, and range of each column.\n")
    return stats

# ---------------------------------------
# Detect top outliers
# ---------------------------------------
def detect_outliers(df):
    outliers = {}
    for col in df.select_dtypes(include=np.number).columns:
        Q1, Q3 = df[col].quantile([0.25,0.75])
        IQR = Q3 - Q1
        mask = (df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)
        filtered = df[mask]
        filtered = filtered[(filtered != 0).any(axis=1)]
        if not filtered.empty:
            outliers[col] = filtered.head(5)  # top 5 for clarity

    if outliers:
        console.print("⚠ Top Outliers Detected (per column):\n")
        for col, rows in outliers.items():
            table = Table(title=f"Outliers in [red]{col}[/red]", box=box.SQUARE)
            table.add_column("Frame#", style="cyan")
            for c in rows.columns:
                table.add_column(c, justify="right")
            for idx, row in rows.iterrows():
                table.add_row(str(idx), *(f"{val:.3f}" for val in row))
            console.print(table)
            console.print(f"➡ Interpretation: Values far from typical range for {col}.\n")
    else:
        console.print("✅ No significant outliers detected.\n")
    return outliers

# ---------------------------------------
# Correlation analysis
# ---------------------------------------
def correlations(df):
    corr_matrix = df.corr()
    strong_corr = corr_matrix.unstack().sort_values(ascending=False)
    strong_corr = strong_corr[(strong_corr < 1.0) & (abs(strong_corr) > 0.5)].drop_duplicates()

    if not strong_corr.empty:
        table = Table(title="🔗 Strong Correlations (>0.5)", box=box.ROUNDED)
        table.add_column("Column Pair", style="magenta")
        table.add_column("Correlation", justify="right")
        for idx, val in strong_corr.items():
            table.add_row(f"{idx[0]} ↔ {idx[1]}", f"{val:.3f}")
        console.print(table)
        console.print("➡ Interpretation: These columns move together strongly.\n")
    else:
        console.print("🔗 No strong correlations detected.\n")
    return corr_matrix

# ---------------------------------------
# Graphs: trends, boxplots, correlation
# ---------------------------------------
def plot_graphs(df):
    numeric_cols = [col for col in df.columns if col != 'Time (ns)']

    # Individual line plots
    for col in numeric_cols:
        plt.figure(figsize=(8,4))
        plt.plot(df[col], color='blue', linewidth=2)
        plt.title(f'Trend of {col}')
        plt.xlabel('Frame#')
        plt.ylabel(col)
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.show()

    # Combined trend line plot
    plt.figure(figsize=(10,5))
    for col in numeric_cols:
        plt.plot(df[col], label=col, linewidth=2)
    plt.title('Combined Trend of All Columns')
    plt.xlabel('Frame#')
    plt.ylabel('Values')
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()

    # Boxplots
    for col in numeric_cols:
        plt.figure(figsize=(6,4))
        sns.boxplot(x=df[col], color='lightgreen')
        plt.title(f'Boxplot of {col}')
        plt.tight_layout()
        plt.show()

    # Correlation heatmap
    plt.figure(figsize=(8,6))
    sns.heatmap(df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.show()

# ---------------------------------------
# Main analysis function
# ---------------------------------------
def run_analysis(file_path):
    df = load_data(file_path)
    if df is None: return

    console.print("\n=== CLIENT DATA ANALYSIS REPORT ===\n", style="bold green")
    basic_statistics(df)
    correlations(df)
    detect_outliers(df)
    plot_graphs(df)
    console.print("\n🎉 Analysis complete! Clear trends, key correlations, and outliers visualized.\n", style="bold green")

# ---------------------------------------
# Example usage
# ---------------------------------------
if __name__ == "__main__":
    file_path = "C://Users//PMYLS//Desktop//Client Work//1_PL_RMsd_Data_processed.xlsx"
    run_analysis(file_path)
