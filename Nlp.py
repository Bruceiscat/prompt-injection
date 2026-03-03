import pandas as pd
from sklearn.model_selection import train_test_split
import re
from sklearn.feature_extraction.text import TfidfVectorizer
#Load checking our values and class imbalance
df = pd.read_csv('dataset/Phishing_Email.csv')
print(df.head())
print(df.value_counts())
print(df.isnull().sum())
print(df["Email Type"].value_counts())
df = df.dropna(subset=["Email Text"])
#Split
X = df["Email Text"]
y = df["Email Type"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42,stratify=y)
#Text cleaning our html tags with the re library
def clean_text(text):
    text = re.sub(r'<.*?>', ' ', text)      # remove HTML tags
    text = re.sub(r'http\S+', ' ', text)    # remove URLs
    text = re.sub(r'[^a-zA-Z]', ' ', text)  # remove special chars
    text = text.lower().strip()              # lowercase
    return text
df['cleaned'] = df['Email Text'].apply(clean_text)
#Tf-idf detecting phrases
vectorizer = TfidfVectorizer(
    max_features = 5000,
    stop_words = "english",
    ngram_range = (1, 2),
)
x_train= vectorizer.fit_transform(df["Email Text"])
x_test = vectorizer.transform(df["Email Text"])

