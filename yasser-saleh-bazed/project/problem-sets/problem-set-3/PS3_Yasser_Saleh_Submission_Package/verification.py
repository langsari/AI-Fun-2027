import numpy as np
import pandas as pd
import sklearn
import matplotlib

print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("Scikit-learn:", sklearn.__version__)
print("Matplotlib:", matplotlib.__version__)
print("All libraries imported successfully!")

df = pd.DataFrame({"Number A": [10, 15, 30, 50, 70], "Number B": [20, 25, 40, 60, 80]})
df["Total"] = df["Number A"] + df["Number B"]
print(df)
