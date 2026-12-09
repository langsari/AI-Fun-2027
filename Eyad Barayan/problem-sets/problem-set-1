
Problem Set 1: Environment Setup — Installing & Configuring KNIME and the Anaconda Ecosystem
Objective: Set up a reproducible, industry-standard workspace for Machine Learning by installing both a code-based Python environment (Anaconda) and a low-code visual workflow platform (KNIME), and connecting them together.

Instructions: Complete all four parts below. Compile all required screenshots, command outputs, and written answers into a single PDF report, and attach the required configuration/workflow files.

Part 1: Installing & Configuring the Anaconda Ecosystem
Installation & Verification: Install Anaconda Distribution (or Miniconda). Open Anaconda Prompt (Windows) or Terminal (macOS/Linux) and run:

conda --version
Deliverable: Screenshot showing the command and version output.

Create a Dedicated Environment: Create a new isolated Conda environment named aiml_env using Python 3.11 (avoid installing course packages into the base environment):

conda create -n aiml_env python=3.11
conda activate aiml_env
Install Core ML Packages: Inside aiml_env, install numpy, pandas, scikit-learn, matplotlib, and jupyterlab. Launch JupyterLab and run a one-cell notebook that imports all four libraries and prints their versions. Deliverable: Screenshot of the executed JupyterLab cell showing the library versions.

Export for Reproducibility: Export your environment specification using:

conda env export --from-history > environment.yml
Deliverable: Submit the generated environment.yml file.

Part 2: Installing & Configuring KNIME Analytics Platform
Install KNIME: Download and install the latest version of KNIME Analytics Platform (5.x). Create a dedicated local workspace folder for this course (e.g., KNIME_AIML_Workspace). Deliverable: Screenshot of the KNIME Analytics Platform home screen showing your workspace.

Install Essential Extensions: Open Menu → Install extensions in KNIME and install the following extensions (restart KNIME afterward):

KNIME Python Integration

KNIME Statistics Nodes (or KNIME Machine Learning / Data Mining extensions if not pre-installed) Deliverable: Screenshot of the Installed Software dialog confirming the extensions are installed.

Part 3: Integrating Anaconda with KNIME
Configure Conda in KNIME: Navigate to Preferences → KNIME → Conda and set the path to your Anaconda/Miniconda installation directory so KNIME detects your Conda environments. Verify that aiml_env is recognized (or configure it via a Conda Environment Propagation node). Deliverable: Screenshot of the KNIME Conda preference page showing a valid green/success status.

Build a Verification Workflow: Create a new KNIME workflow named PS3_Setup_Check containing at least three connected nodes:

Table Creator: Enter a small sample dataset (at least 5 rows, 2 numeric columns).

Python Script: Select your aiml_env environment (or connect a Conda Environment Propagation node) and write a short script using pandas or numpy to compute a new column (e.g., the mean or sum of the two columns).

Table View: Display the resulting output table. Deliverable: Screenshot of the executed workflow (all nodes green) alongside the output table, plus the exported .knwf workflow file.

Part 4: Conceptual Understanding & Troubleshooting
Answer the following questions concisely (3–5 sentences each):

Environment Isolation: Why is it poor practice to install all your machine learning packages directly into Anaconda's base environment? What problem does environment.yml solve when collaborating on an ML project?

Low-Code vs. Code-Based Tools: Compare KNIME and Python/JupyterLab. Describe one scenario where KNIME is the better choice and one scenario where writing Python code directly is preferable.

Troubleshooting Scenario: Suppose you run a Python Script node in KNIME and receive a ModuleNotFoundError: No module named 'sklearn', even though scikit-learn works in your terminal. Explain the most likely cause and the exact steps to fix it.

Submission Checklist
Before submitting, verify that your upload includes:

 PDF Report (PS3_YourName.pdf) containing all required screenshots and written answers for Part 4.

 environment.yml exported from your aiml_env Conda environment.

 PS3_Setup_Check.knwf exported KNIME verification workflow.

.
.
weekly problems sets of Artificial Intelligence Fundamentals Class

A problem set (often shortened to pset) is a structured collection of practice exercises or challenging problems assigned to test and build understanding of taught concepts
