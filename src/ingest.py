from pypdf import PdfReader
from src.config import PDF_PATH


def load_pdf():

    reader = PdfReader(PDF_PATH)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


if __name__ == "__main__":

    document = load_pdf()

    print("\nDocument Loaded Successfully\n")

    print("=" * 60)

    print(document[:1500])

    print("=" * 60)

    print("\nTotal Characters :", len(document))