from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline


messages = [
    "Hey, how are you?",
    "Are you coming to class today?",
    "Let's meet tomorrow",
    "I will call you later",
    "Don't forget your assignment",
    "Can you send me the notes?",
    "Good morning, have a nice day",
    "The meeting starts at 10 am",
    "Thank you for your help",
    "I am on my way",

    "Congratulations! You won a free prize",
    "Claim your free cash now",
    "You have won a lottery",
    "Click here to claim your reward",
    "Win money instantly",
    "Limited offer buy now",
    "You are selected for a cash prize",
    "Send your bank details to receive money",
    "Get a free gift today",
    "Urgent! Claim your reward now"
]

labels = [
    "ham", "ham", "ham", "ham", "ham",
    "ham", "ham", "ham", "ham", "ham",

    "spam", "spam", "spam", "spam", "spam",
    "spam", "spam", "spam", "spam", "spam"
]



# Create the AI model
model = make_pipeline(
    CountVectorizer(),
    MultinomialNB()
)

# Train the model
model.fit(messages, labels)

def predict_message(message):

    prediction = model.predict([message])[0]

    probabilities = model.predict_proba([message])[0]

    classes = model.classes_

    spam_index = list(classes).index("spam")

    spam_probability = probabilities[spam_index]

    return prediction, spam_probability
# Test the model
message = "hey there, i am coming home are you thre i will give you candy and chocolate and prize"

result, probability = predict_message(message)

print("Message:", message)
print("Prediction:", result)
print("Spam Probability:", probability * 100, "%")