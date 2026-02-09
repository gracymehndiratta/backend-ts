import random

def analyze_media(file_type: str) -> tuple[float, bool]:
    """
    Returns (confidence, is_real)
    """
    confidence = round(random.uniform(96.5, 99.9), 1)

    # Small chance of fake (demo realism)
    is_real = random.random() > 0.1

    return confidence, is_real
