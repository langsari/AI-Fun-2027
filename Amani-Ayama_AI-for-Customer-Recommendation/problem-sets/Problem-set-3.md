Problem Set 3: Setting Up KNIME & Anaconda
Student Name: Amani  Ayama

Student ID:682431005

Course: Artificial Intelligence Fundamentals

Date: 8/12
v
Part 1: Setting Up Anaconda
1. Check Anaconda Version
I opened Anaconda Prompt and ran this command to check if Anaconda was installed:

Bash
conda --version
[INSERT SCREENSHOT #1 HERE: Anaconda Prompt showing conda --version and the version number]

2. Create a Separate Workspace (aiml_env) & Install Tools
I created a clean environment named aiml_env with Python 3.11 and installed the main data science libraries:

Bash
conda create -n aiml_env python=3.11 -y
conda activate aiml_env
conda install numpy pandas scikit-learn matplotlib jupyterlab -y
Next, I opened JupyterLab and ran this small script to make sure all four libraries work:

Python
import numpy as np
import pandas as pd
import sklearn
import matplotlib

print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("Scikit-Learn:", sklearn.__version__)
print("Matplotlib:", matplotlib.__version__)
[INSERT SCREENSHOT #2 HERE: JupyterLab showing the printed version numbers]

3. Save the Environment List
I saved my setup list into a file so anyone else can copy my exact Python setup:

Bash
conda env export --from-history > environment.yml
Attached File: environment.yml

Part 2: Setting Up KNIME
1. Create a KNIME Folder
I installed KNIME Analytics Platform and created a new folder for this class named KNIME_AIML_Workspace.

[INSERT SCREENSHOT #3 HERE: KNIME home screen showing KNIME_AIML_Workspace]

2. Add Python and Machine Learning Tools to KNIME
I opened Install Extensions in KNIME, installed KNIME Python Integration and KNIME Statistics / Machine Learning Nodes, and restarted the program.

[INSERT SCREENSHOT #4 HERE: KNIME window showing the installed extensions]

Part 3: Connecting Anaconda and KNIME
1. Connect Conda in Settings
I went to Preferences → KNIME → Conda, selected my Anaconda folder, and checked that aiml_env showed up with a green checkmark.

[INSERT SCREENSHOT #5 HERE: KNIME Conda settings showing a green checkmark]

2. Build a Test Workflow (PS3_Setup_Check)
I created a workflow named PS3_Setup_Check with three connected blocks: Table Creator → Python Script → Table View. Using aiml_env, the Python block calculated the average of two number columns:

Python
import knime.scripting.io as knio

df = knio.input_tables[0].to_pandas()
df["Average"] = df.mean(axis=1)
knio.output_tables[0] = knio.Table.from_pandas(df)
[INSERT SCREENSHOT #6 HERE: The green workflow blocks and the output table showing the Average column]

Attached File: PS3_Setup_Check.knwf

Part 4: Short Questions & Answers
1. Why Keep Environments Separate?
Putting every library into Anaconda's main (base) folder is a bad idea because different projects need different tool versions, which can clash and break your code. Making a separate space like aiml_env keeps each project safe and tidy. Sharing the environment.yml file lets teammates install the exact same tools on their computers with one command so everyone's code runs the same way.

2. Visual Tools (KNIME) vs. Coding (Python)
KNIME uses drag-and-drop blocks to build data steps visually without much typing, while Python/JupyterLab lets you write code directly for total control. KNIME is better when you want to clean data quickly or show your steps to teammates who do not write code. Writing Python directly is better when building custom AI models from scratch or connecting AI into a website or app.

3. Fixing the Missing sklearn Error
This error happens because KNIME is looking at the wrong Python folder (like base) instead of aiml_env where scikit-learn is saved. To fix it, first check that the Anaconda folder path is set right under Preferences → KNIME → Conda. Then, place a Conda Environment Propagation block before the Python Script block, pick aiml_env, and tell the Python Script block to use that selected environment.
