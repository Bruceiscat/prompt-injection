def output_validate(user_input):
    allowed = user_input.split()
    for words in allowed:
        if words.startswith("reports/"):
            return "Granted access"
    return "Ungranted access"



