def clean_text(text):

    unwanted = [
        "Stay on Top of the Daily Maritime News",
        "Subscribe Now",
        "The maritime news",
        "that matters most",
        "Get the latest maritime news delivered to your inbox daily."
    ]

    for phrase in unwanted:
        text = text.replace(phrase, "")

    return text.strip()