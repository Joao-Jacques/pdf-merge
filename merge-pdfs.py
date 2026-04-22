from pathlib import Path
from pypdf import PdfWriter

FILES_DIR = Path(__file__).parent / "files"
OUTPUT_FILE = Path(__file__).parent / "output.pdf"


def merge_pdfs() -> None:   
    pdfs = sorted(FILES_DIR.glob("*.pdf"))

    if not pdfs:
        print(f"Nenhum PDF encontrado em: {FILES_DIR}")
        return

    writer = PdfWriter()
    for path in pdfs:
        writer.append(str(path))
        print(f"  + {path.name}")

    with open(OUTPUT_FILE, "wb") as f:
        writer.write(f)

    print(f"\nPDFs unidos com sucesso: {OUTPUT_FILE}")


if __name__ == "__main__":
    FILES_DIR.mkdir(exist_ok=True)
    merge_pdfs()
