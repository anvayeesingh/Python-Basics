import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
import warnings
from tkinter import Tk, filedialog

warnings.filterwarnings('ignore')

root = Tk()

root.withdraw()

filename = filedialog.askopenfilename(

 title="Select Heart Dataset",

 filetypes=[("CSV Files", "*.csv")]

)

# Check if file is selected

if not filename:

  print("No file selected!")

  exit()


df = pd.read_csv(filename)

df.head()
df.shape
df.columns
df.describe()
df.isnull().sum()
print(df.info())
df.hist(figsize=(12,12), layout=(5,3))
df.plot(kind='box' , subplots=True, layout=(5,3), figsize=(12,12))
plt.show()
sns.barplot(data=df, x='sex', y='chol', hue='target', palette='spring')
df['sex'].value_counts()
df['target'].value_counts()
df['thal'].value_counts()

plt.figure(figsize=(20,10))
sns.heatmap(df.corr(), annot=True, cmap='terrain')
sns.countplot(x="target" , palette="BuGn", data=df)
sns.countplot(x="ca", hue = "target", data=df)