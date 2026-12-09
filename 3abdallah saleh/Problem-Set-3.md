# Problem Set 3 — Anaconda and KNIME

**Student:** Abdallah Saleh

## Anaconda setup

Check Conda with `conda --version`. Save this specification as `environment.yml`:

```yaml
name: aiml_env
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
```

Run `conda env create -f environment.yml`, `conda activate aiml_env`, and `jupyter lab`. Check library versions in a notebook:

```python
from importlib.metadata import version

for package in ("numpy", "pandas", "scikit-learn", "matplotlib", "jupyterlab"):
    print(f"{package}: {version(package)}")
```

## KNIME workflow

1. Create the `KNIME_AIML_Workspace` workspace and install KNIME Python Integration and the statistics or machine-learning nodes needed for class.
2. Configure your Anaconda path under KNIME's Conda preferences. Select `aiml_env` in the Python Script node, using Conda Environment Propagation if needed.
3. In `PS3_Setup_Check`, connect Table Creator → Python Script → Table View. Create numeric columns `Score1` and `Score2`, then paste this script into the Python Script node:

```python
import knime.scripting.io as knio

scores = knio.input_tables[0].to_pandas()
scores["Average"] = scores[["Score1", "Score2"]].mean(axis=1)
knio.output_tables[0] = knio.Table.from_pandas(scores)
```

| Score1 | Score2 | Expected average |
| ---: | ---: | ---: |
| 10 | 20 | 15 |
| 7 | 8 | 7.5 |
| 12 | 6 | 9 |

## Short answers

1. A dedicated Conda environment isolates project dependencies. Sharing the environment specification lets classmates recreate a compatible environment.
2. KNIME makes workflow steps and intermediate data visible. Python is useful for custom logic, automated tests, and application integration.
3. If `import sklearn` fails, activate `aiml_env` and check whether `scikit-learn` is installed there. If the import works in the terminal, check that KNIME uses the same environment.

The table gives expected results. The KNIME execution, workflow export, and screenshots are pending.
