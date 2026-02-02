def clean_text(text):
    if not isinstance(text, str):
        return ""
    return " ".join(text.split())

def generate_topic_name(keywords):
    if not keywords:
        return "General"
    return " / ".join(keywords[:3]).title()

def generate_topic_description(keywords):
    if not keywords:
        return "Miscellaneous news articles"
    return "This topic covers: " + ", ".join(keywords) + "."


    