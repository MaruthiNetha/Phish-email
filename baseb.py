from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
import pandas as pd
import joblib # This is for saving the "Brain" so you can use it later

# 1. Load the big file you just made
df = pd.read_csv(r"C:\MyWorks\Ai email project\master_dataset.csv")

# 2. Split into Training (80%) and Testing (20%)
X_train, X_test, y_train, y_test = train_test_split(df['text'], df['label'], test_size=0.2)

# 3. Build the Pipeline (The Translator + The Teacher)
brain = Pipeline([
    ('vectorizer', TfidfVectorizer(stop_words='english', max_features=10000)),
    ('classifier', MultinomialNB())
])

# 4. Start the Learning!
print("Teaching the AI... please wait...")
brain.fit(X_train, y_train)
print("Learning complete!")

# 5. SAVE the Brain to a file (like a save-game in a video game)
joblib.dump(brain, 'email_trust_model.pkl')
print("Brain saved as 'email_trust_model.pkl'")