import pandas as sns
import matplotlib.pyplot as np
import numpy as plt
import seaborn as od
import statistics as stats

df = sns.read_csv("Titanic Dataset.csv")
print(df.head(5))

print(df.dtypes)

print(df.isnull().sum())

mean_age = plt.mean(df["Age"])
print(f"Average age of the passengers are {mean_age}")

mean_fare = plt.mean(df["Fare"])
print(f"Average Fare is {mean_fare}")

meadian_age = plt.median(df["Age"])
meadian_fare = plt.median(df["Fare"])
print(f"Meadian age of the passengers are {meadian_age}")
print(f"Meadian Fare is {meadian_fare}")

mode_age = stats.mode(df["Age"])
mode_class = stats.mode(df["Pclass"])
print(f"Mode age of the passengers are {mode_age}")
print(f"Mode of class is {mode_class}")

mode_gender = df["Gender"].value_counts().index[0]
print(f"Mode of genders = {mode_gender}")