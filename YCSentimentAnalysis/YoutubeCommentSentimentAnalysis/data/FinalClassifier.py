import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import re
import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import seaborn as sns
import joblib

def createModel():
    dataset = pd.read_csv('../generic_sentiment_dataset_50k.csv')
    features = dataset.iloc[:, 1].values
    labels = dataset.iloc[:, 2].values
    processed_features = []
    for sentence in features:
        # Remove all the special characters
        processed_feature = re.sub(r'\W', ' ', str(sentence))

        # remove all single characters
        processed_feature = re.sub(r'\s+[a-zA-Z]\s+', ' ', processed_feature)

        # Remove single characters from the start
        processed_feature = re.sub(r'\^[a-zA-Z]\s+', ' ', processed_feature)

        # Substituting multiple spaces with single space
        processed_feature = re.sub(r'\s+', ' ', processed_feature, flags=re.I)

        # Removing prefixed 'b'
        processed_feature = re.sub(r'^b\s+', '', processed_feature)

        # Converting to Lowercase
        processed_feature = processed_feature.lower()
        processed_features.append(processed_feature)

    vectorizer = TfidfVectorizer(max_features=1500, stop_words=stopwords.words('english'))
    processed_features = vectorizer.fit_transform(processed_features).toarray()

    X_train, X_test, y_train, y_test = train_test_split(processed_features, labels, test_size=0.2, random_state=0)

    rf_classifier = RandomForestClassifier(n_estimators=80, random_state=0)
    rf_classifier.fit(X_train, y_train)

    rf_predictions = rf_classifier.predict(X_test)

    print(confusion_matrix(y_test, rf_predictions))
    print(classification_report(y_test, rf_predictions))
    print(accuracy_score(y_test, rf_predictions))

    cm = confusion_matrix(y_test, rf_predictions)
    class_names = [0, 1, 2]

    fig, ax = plt.subplots()
    tick_marks = np.arange(len(class_names))
    plt.xticks(tick_marks, class_names)
    plt.yticks(tick_marks, class_names)
    sns.heatmap(pd.DataFrame(cm), annot=True, cmap="YlGnBu", fmt='g')
    ax.xaxis.set_label_position("top")
    plt.tight_layout()
    plt.title('Confusion matrix - Random Forest', y=1.1)
    plt.ylabel('Actuals')
    plt.xlabel('Predicted')
    plt.savefig('../static/vis/rf_cnf.jpg')
    plt.clf()

    report = classification_report(y_test, rf_predictions)
    fig = plt.figure(figsize=(10, 5))
    plt.text(0.1, 0.5, report, fontsize=12, family="monospace")
    plt.axis('off')  # Remove axes
    plt.title("Random Forest Classification Report")
    # Save the figure
    plt.savefig('../static/vis/rf_clf.jpg', bbox_inches='tight')
    plt.close(fig)

    joblib.dump(rf_classifier, '../finalized_model.sav')

    joblib.dump(vectorizer, '../vectorizer.sav')

createModel()








