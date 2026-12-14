# Problem Set 3: Environment Setup with KNIME and Anaconda

**Course:** Artificial Intelligence Fundamentals
**Author:** Sidiki Camara
**Date:** 14 December 2026

## Contents

- [Part 1: Anaconda environment](#part-1-anaconda-environment)
- [Part 2: KNIME Analytics Platform](#part-2-knime-analytics-platform)
- [Part 3: Connecting Anaconda and KNIME](#part-3-connecting-anaconda-and-knime)
- [Part 4: Conceptual understanding and troubleshooting](#part-4-conceptual-understanding-and-troubleshooting)

---

## Part 1: Anaconda environment

### 1.1 Installation

```bash
conda --version
```

![conda version](screenshots/01-conda-version.png)

### 1.2 Environment `aiml_env` (Python 3.11)

```bash
conda create -n aiml_env python=3.11
conda activate aiml_env
```

### 1.3 Core ML packages

Notebook cell run in JupyterLab:

```python
import numpy, pandas, sklearn, matplotlib
for lib in (numpy, pandas, sklearn, matplotlib):
    print(lib.__name__, lib.__version__)
```

![library versions](screenshots/02-library-versions.png)

### 1.4 Reproducibility

The file `environment.yml` was created with:

```bash
conda env export --from-history > environment.yml
```

---

## Part 2: KNIME Analytics Platform

Workspace folder: `KNIME_AIML_Workspace`

![KNIME home screen](screenshots/03-knime-home.png)

Extensions: KNIME Python Integration and KNIME Statistics Nodes.

![installed extensions](screenshots/04-extensions.png)

---

## Part 3: Connecting Anaconda and KNIME

### 3.1 Conda configuration

Path set in Preferences → KNIME → Conda. Environment `aiml_env` selected in Preferences → KNIME → Python.

![Conda preferences](screenshots/05-conda-preferences.png)

### 3.2 Verification workflow `PS3_Setup_Check`

Nodes: Table Creator → Python Script → Table View.

| student | math_score | science_score |
| --- | --- | --- |
| S1 | 78 | 85 |
| S2 | 92 | 88 |
| S3 | 65 | 71 |
| S4 | 81 | 79 |
| S5 | 55 | 63 |

Python Script node:

```python
import sys
import knime.scripting.io as knio

df = knio.input_tables[0].to_pandas()
df["average_score"] = df[["math_score", "science_score"]].mean(axis=1)
print(sys.executable)  # should point to aiml_env
knio.output_tables[0] = knio.Table.from_pandas(df)
```

![executed workflow](screenshots/06-workflow.png)

The exported workflow is in `PS3_Setup_Check.knwf`.

---

## Part 4: Conceptual understanding and troubleshooting

### Environment isolation

Installing everything into `base` mixes the packages of all projects, so upgrading one library can break another project. It can also damage the conda installation itself, which lives in `base`. A separate environment can be deleted and rebuilt safely. `environment.yml` records the Python version and requested packages, so teammates can recreate a matching setup with `conda env create -f environment.yml`.

### Low-code versus code

KNIME builds a pipeline from visual nodes, while Python in JupyterLab builds it from code. KNIME is the better choice when a team with non-programmers must clean and merge spreadsheets and show each step clearly. Python is preferable when a project needs a custom algorithm, automated tests or detailed control of a model. The two can be combined through the Python Script node.

### ModuleNotFoundError: No module named 'sklearn'

The most likely cause is that the Python Script node uses a different Python environment from the terminal, where scikit-learn is installed. To fix it:

1. Run `conda activate aiml_env`, then `conda list scikit-learn` to confirm the package.
2. In KNIME, open Preferences → KNIME → Conda and check the installation path.
3. Under KNIME → Python, choose Conda and select `aiml_env`.
4. Make sure `aiml_env` contains `knime-python-scripting`, then run the node again.

If a Conda Environment Propagation node is connected, check that it also points to `aiml_env`.
