from sklearn.feature_extraction.text import CountVectorizer
from sklearn.cluster import KMeans

def detect_patterns(messages):
    vectorizer = CountVectorizer(stop_words='english')
    X = vectorizer.fit_transform(messages)

    model = KMeans(n_clusters=2, random_state=42)
    model.fit(X)

    return model.labels_