# Name : Abhishek Karmakar (ids2022007)
# Name : Sharik Gazi (ids2022009)

import pandas as pd
import numpy as np

df = pd.read_csv("D://Allahabad//2nd Semester//EDA//Tableau//Tableau Assignment 1//diabetes.csv")
print()
print(df.head(10))

print("-"*125)
print(df.isnull().sum())
print("-"*125)

df_copy = df.copy(deep=True)
df_copy[['Glucose','BloodPressure','SkinThickness','Insulin','BMI']] = df_copy[['Glucose','BloodPressure','SkinThickness','Insulin','BMI']].replace(0,np.NaN)
print(df_copy.isnull().sum())

print("-"*125)
#Collect all columns having Missing values and at what percentage
columns_with_na=[features for features in df_copy.columns if df_copy[features].isnull().sum()>0]

for feature in columns_with_na:
    print(feature, np.round(df_copy[feature].isnull().mean(), 4),  ' % missing values')

def impute_age(age_col):
	if(age_col <= 31):
		return('21 to 31 years')
	elif(age_col <= 41):
		return('32 to 41 years')
	elif(age_col <= 51):
		return('42 to 51 years')
	elif(age_col <= 61):
		return('52 to 61 years')
	elif(age_col <= 71):
		return('62 to 71 years')
	elif(age_col <= 81):
		return('72 to 81 years')

df['Age_label'] = df['Age'].apply(impute_age)

print("-"*125)
print(df.head(20))

# df.to_csv('updated_diabetes.csv', index = False, header=True)
