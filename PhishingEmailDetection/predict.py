import joblib

# Load trained model and vectorizer
model = joblib.load("saved_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# User input
email = input("Enter Email Text: ")

# Convert text into numerical features
email_vector = vectorizer.transform([email])

# Predict
prediction = model.predict(email_vector)

print("\nPrediction:", prediction[0])