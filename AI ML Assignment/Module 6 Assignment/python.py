# Module 06 Assignment - EDA on Titanic Dataset

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Task 1: Data Loading and Initial Inspection

df = pd.read_csv("titanic.csv")

print(df.head())

df.info()

print(df.describe())

print(df.isnull().sum())


# Task 2: Handling Missing Values

# Cabin
cabin_missing = df["Cabin"].isnull().sum() / len(df) * 100
print("Cabin missing percentage:", round(cabin_missing, 2), "%")

# About 77% values of Cabin are missing, so this column is not useful.
# Filling it would be just guessing, so I am dropping the Cabin column.
df = df.drop("Cabin", axis=1)

# Embarked
embarked_mode = df["Embarked"].mode()[0]
print("Most frequent port:", embarked_mode)
df["Embarked"] = df["Embarked"].fillna(embarked_mode)

# Age
age_median = df["Age"].median()
print("Median age:", age_median)
df["Age"] = df["Age"].fillna(age_median)

print(df.isnull().sum())


# Task 3: Univariate Analysis

# Survival Rate
survival_rate = df["Survived"].mean() * 100
print("Overall survival rate:", round(survival_rate, 2), "%")

sns.countplot(x="Survived", data=df)
plt.title("Survived Count (0 = No, 1 = Yes)")
plt.show()

# Passenger Class
print(df["Pclass"].value_counts())

sns.countplot(x="Pclass", data=df)
plt.title("Passenger Class Count")
plt.show()

# 3rd class had the most passengers
print("Class with most passengers:", df["Pclass"].value_counts().idxmax())

# Age Distribution
plt.hist(df["Age"], bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()


# Task 4: Bivariate and Multivariate Analysis

# Survival by Sex
sex_table = pd.crosstab(df["Sex"], df["Survived"])
print(sex_table)

sex_table.plot(kind="bar", stacked=True)
plt.title("Survival by Sex")
plt.ylabel("Count")
plt.show()

print(df.groupby("Sex")["Survived"].mean() * 100)
# Answer: Female passengers had much higher survival rate (about 74%)
# than male passengers (about 19%).

# Survival by Pclass
pclass_rate = df.groupby("Pclass")["Survived"].mean() * 100
print(pclass_rate)

pclass_rate.plot(kind="bar")
plt.title("Survival Rate by Pclass")
plt.ylabel("Survival Rate (%)")
plt.show()

# Answer: Yes, there is a clear relation. 1st class had the highest survival
# rate, then 2nd class, and 3rd class had the lowest.

# Survival by Age
sns.histplot(data=df, x="Age", hue="Survived", bins=20)
plt.title("Age Distribution: Survived vs Not Survived")
plt.show()

# Observation: Small children had better chance of survival.
# Elderly people (60+) had lower chance of survival.

# Survival by Embarked
embarked_rate = df.groupby("Embarked")["Survived"].mean() * 100
print(embarked_rate)

embarked_rate.plot(kind="bar")
plt.title("Survival Rate by Embarked Port")
plt.ylabel("Survival Rate (%)")
plt.show()


# Task 5: Conclusion

# Only about 38% of passengers survived the Titanic.
# Sex was the most important factor, women survived much more than men.
# Passenger class was also important, 1st class passengers had better
# chance to survive than 3rd class passengers.
# Age also mattered a little, children survived more than elderly people.
# Top 3 features for survival: Sex, Pclass and Age.
