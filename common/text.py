def Sanitize(text):
    if not text:
        return

    return " ".join(text.split()).title()