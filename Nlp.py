import pandas as pd
from sklearn.model_selection import train_test_split
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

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

#Tf-idf detecting phrases
vectorizer = TfidfVectorizer(
    max_features = 5000,
    stop_words = "english",
    ngram_range = (1, 2),
)
x_train = vectorizer.fit_transform(X_train)
x_test = vectorizer.transform(X_test)
#Model
model = LogisticRegression()
model.fit(x_train, y_train)

predictions = model.predict(x_test)

classification_report = classification_report(y_test, predictions)
print(classification_report)
#Check for over fitting
#predictions = model.predict(x_train)
#classification_reports = classification_report(y_train, predictions)
#print(classification_reports)
disp = ConfusionMatrixDisplay.from_predictions(y_test, predictions, display_labels=["Phishing Email", "Safe Email"], cmap=plt.cm.Blues)
plt.show()