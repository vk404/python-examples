class EmojiCipher:
    def __init__(self, cipher_key:dict[str, str]):
        self.key = cipher_key
        self.reverse_key = {v: k for k, v in self.key.items() } # reverse list
        self.tokens = sorted(
            [k for k in self.key.keys() if len(k) > 1], # if not a single char
            key = len,
            reverse=True # reverse list based on len of tokens
        )
        print(self.reverse_key)

    def encode(self, text):
        encoded_text = []
        text = text.lower()
        i = 0
        while i < len(text):
            found = False
            for word in self.tokens:
                # for each iteraton, check for word 
                if text[i:i+len(word)] == word:
                    encoded_text.append(self.key[word])
                    i += len(word)
                    found = True
                    break
            
            # if word is not found, encode as char
            if not found:
                char = text[i]
                encoded_text.append(self.key.get(char, char))
                i += 1

        return ''.join(encoded_text)

    def decode(self, encoded_text):
        return ''.join([self.reverse_key.get(emoji, emoji) for emoji in encoded_text])

def main():
    emoji_cipher = {
            "a": "🍌", "b": "🍎", "c": "😮", "d": "🐕", "e": "👺", "f": "🐰",
            "g": "🍇", "h": "🏠", "i": "🍦", "j": "🛹", "k": "🔑", "l": "🍋",
            "m": "🍈", "n": "🍜", "o": "⚓", "p": "😹", "q": "🕗", "r": "☑", "s": "🤩",
            "t": "🌳", "u": "🚓", "v": "✅", "w": "🍉", "x": "❌", "y": "🛵",
            "z": "🦓", ",": "😁", ".": "🐒", "!": "🤔",
            "smile": "😊", "heart": "❤", "hello": "👋", "sun": "🌞"
    }

    cipher = EmojiCipher(cipher_key=emoji_cipher)

    target = "The quick white fox jumps over the lazy dog."
    encoded_text = cipher.encode(text=target)
    print(f"Encoded: {encoded_text}")

    decoded_text = cipher.decode(encoded_text)
    print(f"Direct decode: {decoded_text}")

if __name__ == "__main__":
    main()
