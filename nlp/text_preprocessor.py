import re


# --------------------------------------------------
# Clean Text
# --------------------------------------------------

def clean_text(text):

    # Convert to lowercase
    text = text.lower()


    # Replace newline with space
    text = text.replace(
        "\n",
        " "
    )


    # Remove email addresses
    text = re.sub(
        r"\S+@\S+",
        " ",
        text
    )


    # Remove URLs
    text = re.sub(
        r"http\S+|www\S+",
        " ",
        text
    )


    # Keep letters, numbers, # and +
    # This helps preserve skills like:
    # C++, C#, .NET
    text = re.sub(
        r"[^a-zA-Z0-9+#.\s]",
        " ",
        text
    )


    # Remove extra spaces
    text = re.sub(
        r"\s+",
        " ",
        text
    )


    # Remove leading/trailing spaces
    text = text.strip()


    return text