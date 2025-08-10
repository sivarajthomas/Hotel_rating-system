import pandas as pd
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import joblib


model = joblib.load(r"C:\Users\sivaraj T\OneDrive\Attachments\Desktop\HR_SYSTEM\model\hotel_rating_model.pkl")

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name(r"C:\Users\sivaraj T\OneDrive\Attachments\Desktop\HR_SYSTEM\model\creds.json", scope)
client = gspread.authorize(creds)


sheet = client.open_by_key("1CxNjuBwVEIDYwquNYyIsAC_tR8Nl6imHN1hM2DKSOts").sheet1

data = sheet.get_all_records()
df = pd.DataFrame(data)


cols_needed =['FOOD TASTE (1-5)', 'HYGIENE (1-5)', 'AMBIANCE (1-5)', 'SERVICE (1-5)', 'PRICE (1-5)']
df = df[cols_needed]
df.columns = ['FOOD TASTE (1-5)', 'HYGIENE (1-5)', 'AMBIANCE (1-5)', 'SERVICE (1-5)', 'PRICE (1-5)']


df = df.apply(pd.to_numeric, errors='coerce')
df_cleaned = df.dropna()


average_row = df_cleaned.mean().to_frame().T
print("\nAveraged input to model:")
print(average_row)

predicted_rating = model.predict(average_row)
print(f"\nPredicted Hotel Rating: {predicted_rating[0]:.2f}")
