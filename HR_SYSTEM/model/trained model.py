import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

df = pd.read_csv(r"model\realistic_survey_data.csv")



cols_needed = ['FOOD TASTE (1-5)', 'HYGIENE (1-5)', 'AMBIANCE (1-5)', 'SERVICE (1-5)', 'PRICE (1-5)', 'OVERALL RATING (1-5)']

df[cols_needed] = df[cols_needed].apply(pd.to_numeric, errors='coerce')
df.dropna(subset=cols_needed, inplace=True)


Q1 = df[cols_needed].quantile(0.25)
Q3 = df[cols_needed].quantile(0.75)
IQR = Q3 - Q1
df = df[~((df[cols_needed] < (Q1 - 1.5 * IQR)) | (df[cols_needed] > (Q3 + 1.5 * IQR))).any(axis=1)]


X = df[['FOOD TASTE (1-5)', 'HYGIENE (1-5)', 'AMBIANCE (1-5)', 'SERVICE (1-5)', 'PRICE (1-5)']]
y = df['OVERALL RATING (1-5)']

model = LinearRegression()
model.fit(X, y)


with open("model/hotel_rating_model.pkl", "wb") as f:
    pickle.dump(model, f)

df.to_csv("model/cleaned_data.csv", index=False)
print("Model trained and saved.")
