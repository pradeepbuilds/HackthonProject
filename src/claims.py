import re

def extract_claims(text):
    sentences = re.split(r'[.!?]', text.lower())
    return [s.strip() for s in sentences if len(s.strip()) > 3]
