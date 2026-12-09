PS3 Starter Package — Yasser Saleh

Files:
- environment.yml: starter Conda environment definition. After your local environment works, run: conda env export --from-history > environment.yml
- verification.py: Python package/version verification and small calculation.
- knime_python_script.py: code for the KNIME Python Script node.
- sample_data.csv: data to enter/import in the KNIME Table Creator node.
- PS3_Yasser_Saleh_Report.pdf: report with genuine screenshots available from the setup session.

Important remaining work:
1) Verify conda --version and capture its output.
2) Run the JupyterLab cell and capture the output.
3) Fix KNIME Preferences > KNIME > Conda so it recognizes aiml_env.
4) Build and execute Table Creator > Python Script > Table View until all nodes are green and Total is visible.
5) Export the real KNIME workflow as PS3_Setup_Check.knwf.
6) Add the missing screenshots to the report before final submission.
