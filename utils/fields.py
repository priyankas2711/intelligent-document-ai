import re
from rapidfuzz import fuzz, process


# -------------------------------------------------
# HELPER: CLEAN TEXT
# -------------------------------------------------
def normalize(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def ocr_lines(ocr_data):
    return [
        normalize(item["text"])
        for item in ocr_data
        if isinstance(item, dict) and "text" in item
    ]


# -------------------------------------------------
# DEALER NAME (ROBUST FUZZY)
# -------------------------------------------------
def extract_dealer_name(ocr_data, dealer_master):
    lines = ocr_lines(ocr_data)
    dealer_master_norm = [normalize(d) for d in dealer_master]

    best_score = 0
    best_match = None

    for line in lines:
        for i, dealer in enumerate(dealer_master_norm):
            score = fuzz.partial_ratio(line, dealer)
            if score > best_score and score >= 60:
                best_score = score
                best_match = dealer_master[i]

    return best_match


# -------------------------------------------------
# MODEL NAME (ROBUST)
# -------------------------------------------------
def extract_model_name(ocr_data, model_master):
    lines = ocr_lines(ocr_data)

    model_master_norm = [normalize(m) for m in model_master]

    best_score = 0
    best_match = None

    for line in lines:
        for i, model in enumerate(model_master_norm):
            score = fuzz.partial_ratio(line, model)
            if score > best_score and score >= 60:
                best_score = score
                best_match = model_master[i]

    # REGEX FALLBACK (VERY IMPORTANT)
    if not best_match:
        full_text = " ".join(lines)
        match = re.search(r'di\s*\d+', full_text)
        if match:
            return match.group(0).upper()

    return best_match


# -------------------------------------------------
# HORSE POWER
# -------------------------------------------------
def extract_hp(ocr_data):
    text = " ".join(ocr_lines(ocr_data))
    match = re.search(r'(\d{2,3})\s*hp', text)
    return int(match.group(1)) if match else None


# -------------------------------------------------
# ASSET COST (PAYABLE)
# -------------------------------------------------
def extract_asset_cost(ocr_data):
    text = " ".join(ocr_lines(ocr_data))

    # Prefer payable amount
    match = re.search(r'payable\s*(\d{1,3}(?:\s\d{3})+)', text)
    if match:
        return int(match.group(1).replace(" ", ""))

    numbers = re.findall(r'\d{1,3}(?:\s\d{3})+', text)
    nums = [int(n.replace(" ", "")) for n in numbers if 200000 <= int(n.replace(" ", "")) <= 2000000]

    return max(nums) if nums else None


# -------------------------------------------------
# SIGNATURE (HEURISTIC)
# -------------------------------------------------
def detect_signature(ocr_data):
    text = " ".join(ocr_lines(ocr_data))
    if "for tambi tractors" in text or "authorized dealer" in text:
        return {"present": True, "bbox": None}
    return {"present": False, "bbox": None}


# -------------------------------------------------
# STAMP (HEURISTIC)
# -------------------------------------------------
def detect_stamp(ocr_data):
    text = " ".join(ocr_lines(ocr_data))
    if "gst" in text and "for" in text:
        return {"present": True, "bbox": None}
    return {"present": False, "bbox": None}
