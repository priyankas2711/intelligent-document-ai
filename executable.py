import time
import json
import os

from utils.pdf_to_image import pdf_to_images
from utils.ocr import run_ocr
from utils.fields import (
    extract_hp,
    extract_asset_cost,
    extract_dealer_name,
    extract_model_name,
    detect_signature,
    detect_stamp
)
from utils.confidence import compute_confidence


# -------------------------------------------------
# PROJECT ROOT (CRITICAL FIX)
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "input_docs")
OUTPUT_DIR = os.path.join(BASE_DIR, "sample_output")
OUTPUT_JSON = os.path.join(OUTPUT_DIR, "result.json")


# -------------------------------------------------
# MASTER DATA
# -------------------------------------------------
DEALER_MASTER = [
    "Tambi Tractors",
    "ABC Tractors Pvt Ltd",
    "XYZ Motors",
    "Mahindra Tractors",
    "Sonalika Tractors",
    "John Deere Tractors",
    "Kubota Tractors"
]

MODEL_MASTER = [
    "Mahindra 575 DI",
    "Sonalika DI 50 RX",
    "Sonalika Tractor Model DI 50 RX (52 HP CAT.)",
    "John Deere 5050D",
    "Kubota MU5501"
]


# -------------------------------------------------
# MAIN PROCESS FUNCTION
# -------------------------------------------------
def process_document(pdf_path):
    start = time.time()

    # 1️⃣ PDF → Image
    images = pdf_to_images(pdf_path)
    if not images:
        raise RuntimeError("PDF to image conversion failed")

    image = images[0]

    # 2️⃣ OCR
    ocr_data = run_ocr(image)

    # DEBUG: OCR TEXT
    print("\n--- OCR TEXT START ---")
    for item in ocr_data:
        print(item.get("text", ""))
    print("--- OCR TEXT END ---\n")

    # 3️⃣ Field Extraction
    fields = {
        "dealer_name": extract_dealer_name(ocr_data, DEALER_MASTER),
        "model_name": extract_model_name(ocr_data, MODEL_MASTER),
        "horse_power": extract_hp(ocr_data),
        "asset_cost": extract_asset_cost(ocr_data),
        "signature": detect_signature(ocr_data),
        "stamp": detect_stamp(ocr_data)
    }

    # 4️⃣ Confidence
    confidence = compute_confidence(fields)

    # 5️⃣ Final Result
    result = {
        "doc_id": "invoice_001",
        "fields": fields,
        "confidence": confidence,
        "processing_time_sec": round(time.time() - start, 2),
        "cost_estimate_usd": 0.002
    }

    print("FINAL RESULT OBJECT:")
    print(json.dumps(result, indent=2))

    return result


# -------------------------------------------------
# ENTRY POINT
# -------------------------------------------------
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    pdf_path = os.path.join(INPUT_DIR, "sample.pdf")
    result = process_document(pdf_path)

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(f"\nJSON written successfully at:\n{OUTPUT_JSON}")
