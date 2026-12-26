def predict_next_word(sentence):
    predictions = {
        "Python is a":"programming language",
        "server is":"running",
        "I am a":"software engineer"
    }

    return predictions.get(sentence,"No prediction available")

text = input("Enter a sentence: ").strip()

result = predict_next_word(text)
print("Preciction continuation", result)