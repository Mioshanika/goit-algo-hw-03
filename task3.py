import re

# Function receives a random phone number string and normalizes it.
# Normalized phone format is "+38xxxxxxxxxx"
# If argument is not a string or phone < 10 symbols - returns an empty string.
def normalize_phone(phone_number: str) -> str:
    if not isinstance(phone_number, str):
        return ''
    normalized_phone = phone_number.strip()
    normalized_phone = re.sub(r'[^0-9]', '', normalized_phone)
    if len(normalized_phone) < 10:
        return ''
    return '+38' + normalized_phone[-10:]
