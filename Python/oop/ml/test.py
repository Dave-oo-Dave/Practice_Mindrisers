import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

columns = [
    "fLength", "fWidth", "fSize", "fConc", "fConc1",
    "fAsym", "fM3Long", "fM3Trans",
    "fAlpha", "fDist", "class"
]

df = pd.read_csv(
    "oop/ml/magic+gamma+telescope/magic04.data",
    header=None,
    names=columns
)


df["class"]=(df["class"] == "g" ).astype(int)
print(df.head())
print(df.shape)

# Histograms 

for label in columns[:-1]:
  plt.hist(df[df["class"]==1][label], color='blue', label='gamma', alpha=0.7, density=True)
  plt.hist(df[df["class"]==0][label], color='red', label='hadron', alpha=0.7, density=True)
  plt.title(label)
  plt.ylabel("Probability")
  plt.xlabel(label)
  plt.legend()
  plt.show()

