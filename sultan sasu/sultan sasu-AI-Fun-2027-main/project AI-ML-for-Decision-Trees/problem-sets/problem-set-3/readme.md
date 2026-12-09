Problem Set 3: Setting Up KNIME & Anaconda

Student Name: Sultan Sasu
Student ID: 681431004
Course: Artificial Intelligence Fundamentals
Date: 9/12/2026


PART 1: SETTING UP ANACONDA

1. Checking the Anaconda version
I opened Anaconda Prompt and ran this command to confirm that Conda is installed:

    conda --version

[INSERT SCREENSHOT #1: Anaconda Prompt showing the command and the version number]

2. Creating the aiml_env environment and installing packages
I made a separate environment called aiml_env with Python 3.11, so the course packages stay out of the base environment:

    conda create -n aiml_env python=3.11 -y
    conda activate aiml_env
    conda install numpy pandas scikit-learn matplotlib jupyterlab -y
    jupyter lab

In JupyterLab, I ran one cell to check that all four libraries import and to print their versions:

    import numpy as np
    import pandas as pd
    import sklearn
    import matplotlib

    print("NumPy:", np.__version__)
    print("Pandas:", pd.__version__)
    print("Scikit-learn:", sklearn.__version__)
    print("Matplotlib:", matplotlib.__version__)

[INSERT SCREENSHOT #2: JupyterLab cell with the printed versions]

3. Exporting the environment
I saved the environment setup to a file so others can rebuild it:

    conda env export --from-history > environment.yml

Attached file: environment.yml


PART 2: SETTING UP KNIME

1. Installing KNIME and creating a workspace
I installed KNIME Analytics Platform 5.x and chose a workspace folder named KNIME_AIML_Workspace for this course.

[INSERT SCREENSHOT #3: KNIME home screen showing the workspace]

2. Installing extensions
Using the KNIME extension installer, I installed KNIME Python Integration and KNIME Statistics Nodes, then restarted KNIME.

[INSERT SCREENSHOT #4: Installed Software dialog showing both extensions]


PART 3: CONNECTING ANACONDA AND KNIME

1. Configuring Conda in KNIME
In Preferences > KNIME > Conda, I set the path to my Anaconda installation folder. I also installed knime-python-base in aiml_env so KNIME can use it, and checked that the environment was recognized.

[INSERT SCREENSHOT #5: Conda preferences page showing a success status]

2. Verification workflow (PS3_Setup_Check)
I built a workflow with three connected nodes: Table Creator > Python Script > Table View.

- Table Creator: a sample table with 5 rows and two number columns, A and B.
- Python Script: uses aiml_env and adds two new columns:

    import knime.scripting.io as knio

    df = knio.input_tables[0].to_pandas()
    df["Sum"] = df["A"] + df["B"]
    df["Mean"] = df[["A", "B"]].mean(axis=1)

    knio.output_tables[0] = knio.Table.from_pandas(df)

- Table View: shows the final table.

[INSERT SCREENSHOT #6: All nodes green, with the output table]

Attached file: PS3_Setup_Check.knwf


PART 4: SHORT QUESTIONS & ANSWERS

1. Environment isolation
Installing every package into the base environment is poor practice. Different projects need different library versions, and these can conflict and break each other, or even break Conda itself. A separate environment like aiml_env keeps each project clean and easy to rebuild. The environment.yml file lists the packages a project needs, so a teammate can recreate the same setup with "conda env create -f environment.yml". That helps everyone's code run the same way.

2. Low-code vs. code-based tools
KNIME builds workflows from visual nodes, so it needs little typing and each step is easy to see and explain. Python and JupyterLab give full control through code. KNIME is the better choice when I need to clean and explore data quickly, or share a process with teammates who don't program. Python is better when I need custom models, fine-tuned algorithms, or when I want to connect the model to a website or app.

3. Troubleshooting ModuleNotFoundError: No module named 'sklearn'
The most likely cause is that the KNIME Python Script node is using a different Python environment (such as base) from the terminal, so scikit-learn isn't available there. To fix it, I would:
1. Check the Conda path in Preferences > KNIME > Conda.
2. Select aiml_env in the Python preferences, or add a Conda Environment Propagation node before the Python Script node.
3. Confirm scikit-learn is installed in that environment with "conda list scikit-learn".
4. Re-run the node  .
