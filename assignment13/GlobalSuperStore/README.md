# Global Superstore (Assignment 13)

## Setup

1. **Install dependencies** (from this folder):
   ```bash
   pip install -r requirements.txt
   ```

2. **Kaggle API credentials** (one-time). Use either method:
   - **Option A – environment variable** (recommended):
     - **PowerShell** (current session):  
       `$env:KAGGLE_API_TOKEN = "your_token_here"`
     - **PowerShell** (persistent for your user):  
       `[System.Environment]::SetEnvironmentVariable("KAGGLE_API_TOKEN", "your_token_here", "User")`
     - **Cmd**: `set KAGGLE_API_TOKEN=your_token_here`
     - **Bash/Linux/macOS**: `export KAGGLE_API_TOKEN=your_token_here`
   - **Option B – config file**: Place `kaggle.json` (from Kaggle → Create New API Token) at `C:\Users\<you>\.kaggle\kaggle.json`

   Verify: `kaggle competitions list` (if you have the `kaggle` CLI) or run the download script.

## Download dataset

```bash
python download_global_superstore.py
```

This downloads the latest **anandaramg/global-superstore** dataset and prints the path to the files.

## Analysis notebook

Open **`global_superstore_analysis.ipynb`** for the full assignment:

- **Data conversion and cleaning:** load data, check quality (duplicates, nulls, formats), convert dates, strip whitespace, unify state/region, convert numbers; cleaning documented in Markdown.
- **Feature engineering:** Year, Month, Gross Margin (Profit/Sales), Discount buckets (none / low / medium / high).
- **Aggregation:** top/bottom 10 states by profit, category gross margin, Customer Lifetime Value (CLV).
- **Visualization:** at least three plots with Markdown explanations (top states by profit, category margin, profit by discount bucket; optional profit-by-year trend).
