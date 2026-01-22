import pytesseract
import numpy as np
import cv2

# Explicit path (extra safe on Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def run_ocr(image):
    # Convert PIL image to numpy array
    if not isinstance(image, np.ndarray):
        image = np.array(image)

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

    # Run OCR
    text = pytesseract.image_to_string(gray)

    ocr_data = []

    for line in text.split("\n"):
        line = line.strip()
        if line:
            ocr_data.append({
                "text": line,
                "bbox": None,
                "conf": 0.8
            })

    return ocr_data
