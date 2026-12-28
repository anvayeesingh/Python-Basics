import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from tkinter import Tk, filedialog

root = Tk()

root.withdraw()

filename = filedialog.askopenfilename(

  title="Select Titanic Dataset",

  filetypes=[("CSV Files", "*.csv")]

)

data = pd.read_csv(filename)

data.head(5)
sns.countplot(data=data, x='Gender', hue='Survived')
plt.title("Survival by gender")
plt.show()

sns.countplot(data=data, x='Pclass', hue='Survived')
plt.title("Survival by Passenger Class")
plt.show()

sns.histplot(data['Age'], bins=40, kde=False)

plt.title("Distrubution of passengers Age")
plt.xlabel("Age")
plt.ylabel("Number of passengers")
plt.show()

sns.countplot(data=data, x='Gender')

plt.title("Passengers by gender")
plt.show()

sns.countplot(
    data=data,
    x='Survived',
    hue='SibSp',
    palette='mako'
)
plt.tittle("Survival by NUmbeer of siblings/spouses")
plt.show()

sns.countplot(
    data=data,
    x='Survived',
    hue='Parch',
    palette='mako',
)

plt.title("Survival by Number of Parents/Children")
plt.show()

sns.histplot(data['Fare'], kde=True)

plt.title("Distrubution of Fare")
plt.xlabel('Fare')
plt.ylabel("Frequency")
plt.show()

sns.boxplot(
    data=data,
    x='Pclass',
    y='Age',
    hue='Pclass',
    palette='winter',
    legend=False
)

plt.title("Age distrubution by Passenger Class")
plt.show()

numeric_data = data.select_dtypes(include=['number'])
plt.figure(figsize=(10, 17))

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")
plt.show()