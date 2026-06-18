from pypdf import PdfReader
from docx import Document
from paddleocr import PaddleOCR
import fitz
import docx
ocr = PaddleOCR(
    use_angle_cls=True,
    lang='en'
)


def read_image(file_path):

    result = ocr.ocr(
        file_path,
        cls=True
    )

    text = ""

    for page in result:

        for line in page:

            text += line[1][0] + " "

    return text


def read_pdf(file_path):

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:

            text += extracted

    return text


def read_docx(file_path):

    doc = Document(file_path)

    text = ""

    for para in doc.paragraphs:

        text += para.text + "\n"

    return text



def read_resume(file_path):

    if file_path.endswith(".pdf"):

        return read_pdf(file_path)

    elif file_path.endswith(".docx"):

        return read_docx(file_path)

    elif (
        file_path.endswith(".jpg")
        or file_path.endswith(".jpeg")
        or file_path.endswith(".png")
    ):

        return read_image(file_path)

    else:

        return ""