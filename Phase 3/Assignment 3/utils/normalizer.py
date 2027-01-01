
def normalize_phone(phone):

    # Remove common formatting characters
    phone = phone.replace(" ", "")
    phone = phone.replace("-", "")
    phone = phone.replace("(", "")
    phone = phone.replace(")", "")

    # Convert local Pakistani number to international format
    if phone.startswith("0"):
        phone = "+92" + phone[1:]

    # Convert number starting with 92 to international format
    elif phone.startswith("92"):
        phone = "+" + phone

    return phone
