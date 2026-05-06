"""
Smart Document Fraud Detection - Flask API
Provides /analyze endpoint for text and file-based fraud detection.
"""

import os
import logging
import tempfile
from flask import Flask, request, jsonify
from flask_cors import CORS
from fraud_detector import analyze_text

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Maximum file size: 10MB
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024

ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg', 'tiff', 'bmp'}


def allowed_file(filename: str) -> bool:
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from a PDF file."""
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text.strip()
    except Exception as e:
        logger.error(f"PDF extraction failed: {e}")
        return ""


def extract_text_from_image(file_path: str) -> str:
    """Extract text from an image file using OCR."""
    try:
        import pytesseract
        from PIL import Image
        image = Image.open(file_path)
        text = pytesseract.image_to_string(image)
        return text.strip()
    except Exception as e:
        logger.error(f"OCR extraction failed: {e}")
        return ""


@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "fraud-detection-ml"})


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze text or file for fraud indicators.
    
    Accepts:
    - JSON body with 'text' field
    - Multipart form with 'file' field
    - Multipart form with 'text' field
    """
    try:
        text = None
        is_ocr = False

        # Check for file upload
        if 'file' in request.files:
            file = request.files['file']
            if file.filename == '':
                return jsonify({"error": "No file selected"}), 400

            if not allowed_file(file.filename):
                return jsonify({
                    "error": f"File type not allowed. Supported: {', '.join(ALLOWED_EXTENSIONS)}"
                }), 400

            # Save to temp file
            ext = file.filename.rsplit('.', 1)[1].lower()
            with tempfile.NamedTemporaryFile(delete=False, suffix=f'.{ext}') as tmp:
                file.save(tmp.name)
                tmp_path = tmp.name

            try:
                if ext == 'pdf':
                    text = extract_text_from_pdf(tmp_path)
                else:
                    text = extract_text_from_image(tmp_path)
                is_ocr = True

                if not text:
                    return jsonify({
                        "error": "Could not extract text from the uploaded file. "
                                 "Ensure the file contains readable text or install Tesseract OCR."
                    }), 422
            finally:
                os.unlink(tmp_path)

        # Check for text in JSON body
        elif request.is_json:
            data = request.get_json()
            text = data.get('text', '').strip()

        # Check for text in form data
        elif 'text' in request.form:
            text = request.form.get('text', '').strip()

        else:
            return jsonify({"error": "No text or file provided"}), 400

        if not text:
            return jsonify({"error": "Empty text provided"}), 400

        logger.info(f"Analyzing text ({len(text)} chars), is_ocr={is_ocr}")
        result = analyze_text(text, is_ocr=is_ocr)
        logger.info(f"Analysis complete: score={result['score']}, risk={result['risk']}")

        return jsonify(result)

    except Exception as e:
        logger.exception("Analysis failed")
        return jsonify({"error": f"Analysis failed: {str(e)}"}), 500


@app.errorhandler(413)
def too_large(e):
    return jsonify({"error": "File too large. Maximum size is 10MB."}), 413


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Endpoint not found"}), 404


if __name__ == '__main__':
    port = int(os.environ.get('FLASK_PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'false').lower() == 'true'
    logger.info(f"Starting Fraud Detection ML Service on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
