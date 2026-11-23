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
data.info()
data.isnull().sum

mean_temp = np.mean(data['Temperature (C)'])
print('Mean Temperature is :', mean_temp)

var_temp = np.var(data['Temperature (C)'])

standard_deviation_temp = np.std(data['Temperature (C)'])
print("Standard Diviation of Temperature is: ", standard_deviation_temp)

for i in range (1, 13):
    month = data.loc[data['month']== i]["Temperature (C)"]
    print("For month +str(1)")
    print("Mean temperature is" +str(np.mean(month)))
    print("Standars deviation is"+str(np.std(month)) +"\n")

