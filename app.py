from intents import intents
from preprocess import preprocess

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import random

# Store all patterns
patterns = []

# Store matching intent tags
tags = []

# Extract patterns from intents
for tag, data in intents.items():

    for pattern in data["patterns"]:

        processed_pattern = preprocess(pattern)

        patterns.append(processed_pattern)

        tags.append(tag)

# Convert text into numerical vectors
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(patterns)


# Function to generate chatbot response
def get_response(user_input):

    # Preprocess user input
    processed_input = preprocess(user_input)

    # Convert input into vector
    user_vector = vectorizer.transform([processed_input])

    # Calculate similarity
    similarity = cosine_similarity(user_vector, X)

    # Highest similarity score
    max_score = similarity.max()

    # If similarity is too low
    if max_score < 0.4:
        return "Sorry, I don't understand that question."

    # Get highest matching pattern index
    index = similarity.argmax()

    # Get corresponding tag
    matched_tag = tags[index]

    # Select random response
    response = random.choice(
        intents[matched_tag]["responses"]
    )

    return response, max_score


if __name__ == "__main__":

    print("AI Chatbot Started!")
    print("Type 'quit' to exit.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "quit":

            print("Bot: Goodbye!")

            break

        response = get_response(user_input)

        print("Bot:", response)