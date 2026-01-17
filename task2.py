import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

data = {
    'message': [
        'Win money now',
        'Hello friend',
        'Free gift available',
        'Let us meet tomorrow',
        'Claim your prize now'
    ],
    'label': ['spam', 'safe', 'spam', 'safe', 'spam']
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['message'])
y = df['label']

model = MultinomialNB()
model.fit(X, y)

msg = input("Enter a message: ")
msg_vec = vectorizer.transform([msg])
prediction = model.predict(msg_vec)

print("Result:", prediction[0])
