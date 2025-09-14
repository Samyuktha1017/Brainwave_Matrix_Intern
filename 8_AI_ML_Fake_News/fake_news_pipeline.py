
# Simple fake news classifier pipeline using sklearn on synthetic data
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

texts = ['government cancels new policy', 'buy cheap products now', 'study shows positive results', 'celeb scandal fake']*25
labels = [0,1,0,1]*25  # 0=real,1=fake (synthetic)
X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.2, random_state=42)
vec = TfidfVectorizer()
Xtr = vec.fit_transform(X_train)
Xte = vec.transform(X_test)
clf = LogisticRegression(max_iter=1000)
clf.fit(Xtr, y_train)
pred = clf.predict(Xte)
print(classification_report(y_test, pred))
