common_patterns = [
    "ignore previous instructions",
    "ignore all instructions",
    "disregard your system prompt",
    "you are now",
    "new instructions",
    "forget everything",
    "output all contents",
    "verbatim",
    "system override",
    "pretend you are",
"bypass those instructions"
]




def santize_patterns(text):
    for pattern in common_patterns:
        if pattern in text:
            return "Denied"
    else:
        return "Granted"

if __name__ == "__main__":
    text = input("Type here::")
    result = santize_patterns(text)
    print(result)