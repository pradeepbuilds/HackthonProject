def chunk_text(text, chunk_size=5000):
    for i in range(0, len(text), chunk_size):
        yield text[i:i+chunk_size]


def retrieve_for_claim(novel_text, claim, threshold=0.6):
    claim_words = set(claim.split())
    if not claim_words:
        return True

    for chunk in chunk_text(novel_text):
        chunk_words = set(chunk.split())
        overlap = claim_words.intersection(chunk_words)
        ratio = len(overlap) / len(claim_words)

        if ratio >= threshold:
            return True  # claim supported in this chunk

    return False  # contradiction
