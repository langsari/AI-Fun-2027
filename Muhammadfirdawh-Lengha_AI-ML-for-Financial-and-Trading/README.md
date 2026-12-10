# Problem Set 3 — Anaconda and KNIME for Financial Data

**Student:** Muhammadfirdawh Lengha
**Project:** AI/ML for Financial and Trading

## 1. Anaconda setup

Check that Conda is installed:

```bash
conda --version
```

Save this specification as `environment.yml`. Besides the core AI/ML libraries, it includes `yfinance` for downloading stock and crypto prices:

```yaml
name: aiml_fin_env
channels:
  - conda-forge
dependencies:
  - python=3.11
  - numpy
  - pandas
  - scikit-learn
  - matplotlib
  - jupyterlab
  - pyarrow
  - yfinance
```

Create and start the environment:

```bash
conda env create -f environment.yml
conda activate aiml_fin_env
jupyter lab
```

Check library versions in a notebook:

```python
from importlib.metadata import version

for package in ("numpy", "pandas", "scikit-learn", "matplotlib", "jupyterlab", "yfinance"):
    print(f"{package}: {version(package)}")
```

Test that market data can be downloaded (Bitcoin, last 1 month):

```python
import yfinance as yf

btc = yf.download("BTC-USD", period="1mo", interval="1d")
print(btc[["Close"]].tail())
```

## 2. KNIME workflow

1. Create the `KNIME_AIML_Workspace` workspace and install **KNIME Python Integration** and the statistics / machine-learning nodes needed for class.
2. Set the Anaconda path under **Preferences → KNIME → Conda**. In the Python Script node, select `aiml_fin_env` (use **Conda Environment Propagation** if needed).
3. Create the workflow `PS3_Trading_Setup_Check` and connect:

   **Table Creator → Python Script → Table View**

4. In Table Creator, create two columns: `Day` (integer) and `Close` (double), using the sample prices below.
5. Paste this script into the Python Script node. It calculates the daily return, a 3-day simple moving average (SMA), and a simple Buy/Sell signal:

```python
import knime.scripting.io as knio

prices = knio.input_tables[0].to_pandas()

# Daily return in percent
prices["Return_%"] = (prices["Close"].pct_change() * 100).round(2)

# 3-day simple moving average
prices["SMA_3"] = prices["Close"].rolling(window=3).mean().round(2)

# Signal: Buy when price is above its SMA, otherwise Sell
prices["Signal"] = "-"
has_sma = prices["SMA_3"].notna()
prices.loc[has_sma & (prices["Close"] > prices["SMA_3"]), "Signal"] = "Buy"
prices.loc[has_sma & (prices["Close"] <= prices["SMA_3"]), "Signal"] = "Sell"

knio.output_tables[0] = knio.Table.from_pandas(prices)
```

Expected result:

| Day | Close | Return_% | SMA_3 | Signal |
| ---: | ---: | ---: | ---: | :---: |
| 1 | 100 | – | – | – |
| 2 | 102 | 2.00 | – | – |
| 3 | 99 | -2.94 | 100.33 | Sell |
| 4 | 105 | 6.06 | 102.00 | Buy |
| 5 | 108 | 2.86 | 104.00 | Buy |

## 3. Short answers

1. **Why use a dedicated Conda environment?**
   It keeps the libraries for this project (for example `yfinance` and `scikit-learn`) separate from other projects, so version conflicts do not break the work. Sharing `environment.yml` lets classmates and the instructor recreate the same environment.

2. **When to use KNIME and when to use Python?**
   KNIME shows every step of the workflow and the data between nodes, which makes it easy to check calculations such as returns and moving averages. Python is better for custom logic, downloading live market data, backtesting strategies, and connecting to other applications.

3. **What to do if `import yfinance` or `import sklearn` fails?**
   Activate `aiml_fin_env` and check that the package is installed there (`conda list yfinance`). If the import works in the terminal but not in KNIME, check that the Python Script node uses the same Conda environment.

## 4. Status

The table above shows the expected results. The KNIME execution, workflow export, and screenshots are pending.
