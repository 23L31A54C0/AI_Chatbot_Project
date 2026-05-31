import nltk

from nltk.stem import WordNetLemmatizer


# Create lemmatizer object
lemmatizer = WordNetLemmatizer()


def preprocess(text):

    # Convert text to lowercase
    text = text.lower()

    # Convert sentence into words
    tokens = nltk.word_tokenize(text)

    # Store processed words
    processed_words = []

    for word in tokens:

        # Convert word to root form
        root_word = lemmatizer.lemmatize(word)

        processed_words.append(root_word)

    # Convert list back into sentence
    return " ".join(processed_words)
