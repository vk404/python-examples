import pytest
from emoji_cipher.main import EmojiCipher

emoji_cipher = {
        "a": "🍌", "b": "🍎", "c": "😮", "d": "🐕", "e": "👺", "f": "🐰",
        "g": "🍇", "h": "🏠", "i": "🍦", "j": "🛹", "k": "🔑", "l": "🍋",
        "m": "🍈", "n": "🍜", "o": "⚓", "p": "😹", "q": "🕗", "r": "☑", "s": "🤩",
        "t": "🌳", "u": "🚓", "v": "✅", "w": "🍉", "x": "❌", "y": "🛵",
        "z": "🦓", ",": "😁", ".": "🐒", "!": "🤔",
        "smile": "😊", "heart": "❤", "hello": "👋", "sun": "🌞"
}

def test_encode():
    cipher = EmojiCipher(cipher_key=emoji_cipher)
    target_a = "heart hart, haert, helllo, hello, sun shine."
    target_b = "The quick white fox jumps over the lazy dog."
    assert cipher.encode(target_a) == "❤ 🏠🍌☑🌳😁 🏠🍌👺☑🌳😁 🏠👺🍋🍋🍋⚓😁 👋😁 🌞 🤩🏠🍦🍜👺🐒"
    assert cipher.encode(target_b) == "🌳🏠👺 🕗🚓🍦😮🔑 🍉🏠🍦🌳👺 🐰⚓❌ 🛹🚓🍈😹🤩 ⚓✅👺☑ 🌳🏠👺 🍋🍌🦓🛵 🐕⚓🍇🐒"

def test_decode():
    cipher = EmojiCipher(cipher_key=emoji_cipher)
    target_a = "❤ 🏠🍌☑🌳😁 🏠🍌👺☑🌳😁 🏠👺🍋🍋🍋⚓😁 👋😁 🌞 🤩🏠🍦🍜👺🐒"
    target_b = "🌳🏠👺 🕗🚓🍦😮🔑 🍉🏠🍦🌳👺 🐰⚓❌ 🛹🚓🍈😹🤩 ⚓✅👺☑ 🌳🏠👺 🍋🍌🦓🛵 🐕⚓🍇🐒"
    assert cipher.decode(target_a) == "heart hart, haert, helllo, hello, sun shine."
    assert cipher.decode(target_b) == "the quick white fox jumps over the lazy dog."