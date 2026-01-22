#  Intelligent Document AI – Invoice Field Extraction

##  Problem Statement
Financial institutions handle invoices and quotations that vary in layout, language, and quality. Manual extraction of key information is slow and error-prone. This project builds an Intelligent Document AI pipeline that automatically extracts structured fields from invoice PDFs.

---

##  Objective
Given an invoice PDF, extract the following fields:
- Dealer Name (fuzzy matched)
- Model Name
- Horse Power
- Asset Cost
- Dealer Signature Presence
- Dealer Stamp Presence

The system outputs structured JSON with confidence, processing time, and cost estimates.

---

##  Solution Overview
The pipeline consists of:
1. PDF to image conversion
2. OCR-based text extraction
3. Rule-based and fuzzy field extraction
4. Confidence scoring
5. Structured JSON output

---

##  Project Structure
document_ai_hackathon/
│
├── input_docs/
│ └── sample.pdf
│
├── sample_output/
│ └── result.json
│
├── utils/
│ ├── pdf_to_image.py
│ ├── ocr.py
│ ├── fields.py
│ └── confidence.py
│
├── executable.py
├── app.py
├── requirements.txt
└── README.md


---

## ▶️ How to Run

### Install dependencies
```bash
pip install -r requirements.txt
Run extraction
python executable.py
Run UI (optional)
streamlit run app.py
📄 Sample Output
{
  "doc_id": "invoice_001",
  "fields": {
    "dealer_name": "Tambi Tractors",
    "model_name": "Sonalika DI 50 RX",
    "horse_power": 52,
    "asset_cost": 860160,
    "signature": { "present": true, "bbox": null },
    "stamp": { "present": true, "bbox": null }
  },
  "confidence": 0.67,
  "processing_time_sec": 1.99,
  "cost_estimate_usd": 0.002
}
⚠️ Notes
Extraction accuracy depends on OCR quality and invoice layout.

When a field cannot be reliably extracted, the system returns null instead of guessing.

Signature and stamp detection use heuristic rules and can be extended using vision models.

🏁 Conclusion
This project demonstrates a practical and explainable Document AI solution that converts unstructured invoices into structured data suitable for financial workflows."# intelligent-document-ai" 
