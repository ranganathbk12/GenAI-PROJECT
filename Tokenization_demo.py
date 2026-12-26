def tokenize_text(text):
    tokens = text.lower().split()
    unique_token = set()
    for token in tokens:       
        if token not in unique_token:
            unique_token.add(token)
    print("Unique tokens",len(unique_token))
    return tokens

def count_token(tokens):
    return len(tokens)

def demonstrate_embedings():
    embedings = {
        "Python":[0.8,0.2,0.9,0.4],
        "Java":[0.7,0.3,0.5],
        "sql":[0.4,0.6,0.1]
    }

    for word,vector in embedings.items():
        print(f"{word}:{vector}")

def main():
    text = input("Enter a sentence: ")

    if not text:
        print("Please enter a text")
        return

    tokens = tokenize_text(text)

    print("tokens",tokens)
    print("\ntokens count:",count_token(tokens))
    print("\n demonstrating embedings")
    demonstrate_embedings()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("unknown error", e)