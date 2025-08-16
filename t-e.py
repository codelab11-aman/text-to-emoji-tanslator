emoji_dict = {
    "love": "❤️",
    "pizza": "🍕",
    "python": "🐍",
    "fire": "🔥",
    "dog": "🐶",
    "cat": "🐱",
    "happy": "😊",
    "sad": "😢",
    "music": "🎶",
    "game": "🎮",
    "coffee": "☕",
    "sun": "☀️",
    "moon": "🌙",
    "star": "⭐",
    "car": "🚗",
    "money": "💰"
}

def text_to_emoji(text):
    words = text.lower().split()
    result = []
    for word in words:
        if word in emoji_dict:
            result.append(emoji_dict[word])
        else:
            result.append(word)
    return " ".join(result)

# Example
input_text = input("Enter your text here: \n")
output = text_to_emoji(input_text)

print("Input:", input_text)
print("Output:", output)
