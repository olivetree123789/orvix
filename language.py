# =====================================
# 🌍 ORVIX Language Detection
# =====================================

def detect_language(text):

    text = text.lower()

    polish_words = [
        "cześć", "czesc",
        "hej",
        "witaj",
        "dzień", "dzien",
        "dobry",
        "dobranoc",
        "jak",
        "co",
        "gdzie",
        "kiedy",
        "dlaczego",
        "czy",
        "jest",
        "polska",
        "warszawa",
        "dziękuję", "dziekuje",
        "proszę", "prosze"
    ]

    for word in polish_words:
        if word in text:
            return "pl"

    return "en"