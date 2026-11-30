
# ==========================================
# JOBSHIELD AI - IMAGE ANALYZER
# File: modules/image_analyzer.py
# Purpose: Screenshot OCR and Text Extraction
# Languages: English + Telugu
# ==========================================

import io
from PIL import Image, ImageOps, ImageEnhance
import pytesseract


# ==========================================
# CONFIGURATION
# ==========================================

SUPPORTED_FORMATS = ["PNG", "JPEG", "JPG"]
MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10 MB


# ==========================================
# IMAGE VALIDATION
# ==========================================

def validate_image(image_file):

    try:
        image_file.seek(0)

        image_data = image_file.read()

        if not image_data:
            return False, "Image file is empty."

        if len(image_data) > MAX_IMAGE_SIZE:
            return False, "Image size exceeds 10 MB limit."

        image = Image.open(io.BytesIO(image_data))

        if image.format not in SUPPORTED_FORMATS:
            return False, "Unsupported image format. Upload PNG or JPG."

        image.verify()

        image_file.seek(0)

        return True, "Image validation successful."

    except Exception as error:
        return False, f"Invalid image: {error}"

    finally:
        try:
            image_file.seek(0)
        except Exception:
            pass


# ==========================================
# IMAGE PREPROCESSING
# ==========================================

def preprocess_image(image_file):

    image_file.seek(0)

    image = Image.open(image_file)

    # Correct image orientation
    image = ImageOps.exif_transpose(image)

    # Convert image to grayscale
    image = image.convert("L")

    # Improve contrast
    image = ImageEnhance.Contrast(image).enhance(1.5)

    # Improve image readability
    image = image.resize(
        (image.width * 2, image.height * 2),
        Image.Resampling.LANCZOS
    )

    return image


# ==========================================
# OCR TEXT EXTRACTION
# ==========================================

def extract_text_from_image(image_file, language="eng+tel"):

    try:

        valid, message = validate_image(image_file)

        if not valid:
            return {
                "success": False,
                "extracted_text": "",
                "message": message
            }

        # Check Tesseract availability
        pytesseract.get_tesseract_version()

        # Check requested OCR languages
        available_languages = pytesseract.get_languages(config="")

        requested_languages = language.split("+")

        missing_languages = [
            lang for lang in requested_languages
            if lang not in available_languages
        ]

        if missing_languages:
            return {
                "success": False,
                "extracted_text": "",
                "message": (
                    "Missing OCR language data: "
                    + ", ".join(missing_languages)
                    + ". Please install the required Tesseract language files."
                )
            }

        image = preprocess_image(image_file)

        extracted_text = pytesseract.image_to_string(
            image,
            lang=language,
            config="--oem 3 --psm 6"
        )

        extracted_text = extracted_text.strip()

        if not extracted_text:

            return {
                "success": False,
                "extracted_text": "",
                "message": "No readable text found in the image. Please upload a clearer screenshot."
            }

        return {
            "success": True,
            "extracted_text": extracted_text,
            "message": "Text extracted successfully."
        }

    except pytesseract.TesseractNotFoundError:

        return {
            "success": False,
            "extracted_text": "",
            "message": (
                "Tesseract OCR is not installed or not added to PATH. "
                "Please install Tesseract OCR first."
            )
        }

    except pytesseract.TesseractError as error:

        return {
            "success": False,
            "extracted_text": "",
            "message": f"Tesseract OCR error: {error}"
        }

    except Exception as error:

        return {
            "success": False,
            "extracted_text": "",
            "message": f"OCR processing failed: {error}"
        }


# ==========================================
# CONNECT WITH SCAM DETECTOR
# ==========================================

def scan_job_screenshot(image_file, language="eng+tel"):

    ocr_result = extract_text_from_image(
        image_file,
        language
    )

    if not ocr_result["success"]:

        return {
            "success": False,
            "extracted_text": "",
            "scam_result": None,
            "message": ocr_result["message"]
        }

    try:

        from modules.scam_detector import detect_scam

        scam_result = detect_scam(
            ocr_result["extracted_text"]
        )

        return {
            "success": True,
            "extracted_text": ocr_result["extracted_text"],
            "scam_result": scam_result,
            "message": "Screenshot analysis completed."
        }

    except Exception as error:

        return {
            "success": False,
            "extracted_text": ocr_result["extracted_text"],
            "scam_result": None,
            "message": f"Scam detection failed: {error}"
        }


# ==========================================
# TESTING SECTION
# ==========================================

if __name__ == "__main__":

    print("\n================================")
    print("       JOBSHIELD AI")
    print("       IMAGE ANALYZER TEST")
    print("================================")

    print("\nSupported formats:", SUPPORTED_FORMATS)

    print("Maximum image size: 10 MB")

    print("OCR Languages: English + Telugu")

    print("\nTesting OCR availability...")

    try:

        version = pytesseract.get_tesseract_version()

        print("Tesseract Version:", version)

        languages = pytesseract.get_languages(config="")

        print("Available Languages:", languages)

        if "eng" in languages and "tel" in languages:

            print("\nOCR ENGINE STATUS: AVAILABLE")
            print("English + Telugu OCR: READY")

        else:

            print("\nOCR ENGINE STATUS: PARTIALLY AVAILABLE")
            print("Please install missing language data.")

    except pytesseract.TesseractNotFoundError:

        print("\nOCR ENGINE STATUS: NOT AVAILABLE")
        print("Install Tesseract OCR and add it to PATH.")

    except Exception as error:

        print("\nOCR ENGINE STATUS: ERROR")
        print("Error:", error)

    print("\n================================")

