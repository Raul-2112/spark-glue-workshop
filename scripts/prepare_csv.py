from pathlib import Path
from zipfile import ZipFile

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
ZIP_PATH = DATA_DIR / "online_retail_II.zip"
EXCEL_PATH = DATA_DIR / "online_retail_II.xlsx"
OUTPUT_FILES = {
    "Year 2009-2010": DATA_DIR / "online_retail_ii_2009_2010.csv",
    "Year 2010-2011": DATA_DIR / "online_retail_ii_2010_2011.csv",
}


def ensure_excel_file() -> None:
    if EXCEL_PATH.exists():
        return

    if not ZIP_PATH.exists():
        raise FileNotFoundError(
            f"No se encontro {EXCEL_PATH.name} ni {ZIP_PATH.name} en {DATA_DIR}."
        )

    with ZipFile(ZIP_PATH) as archive:
        matches = [name for name in archive.namelist() if name.endswith(".xlsx")]
        if not matches:
            raise FileNotFoundError(f"{ZIP_PATH.name} no contiene un archivo .xlsx.")
        archive.extract(matches[0], DATA_DIR)
        extracted = DATA_DIR / matches[0]
        extracted.rename(EXCEL_PATH)


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    ensure_excel_file()

    for sheet_name, output_path in OUTPUT_FILES.items():
        frame = pd.read_excel(EXCEL_PATH, sheet_name=sheet_name)
        frame.to_csv(output_path, index=False, encoding="utf-8")
        print(f"Archivo generado: {output_path}")


if __name__ == "__main__":
    main()
