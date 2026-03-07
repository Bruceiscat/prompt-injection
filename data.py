import pandas as pd
from sklearn.model_selection import train_test_split
import re


#Load checking our values and class imbalance
df = pd.read_csv('dataset/Phishing_Email.csv')
print(df.head())
print(df.value_counts())
print(df.isnull().sum())
print(df["Email Type"].value_counts())
df = df.dropna(subset=["Email Text"])
#Text cleaning
def clean_text(text):
    text = re.sub(r'<.*?>', ' ', text)
    text = re.sub(r'http\S+', ' ', text)
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    text = text.lower().strip()
    return text
df['cleaned'] = df['Email Text'].apply(clean_text)
X = df['cleaned']
y = df["Email Type"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42,stratify=y)

