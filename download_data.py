import hashlib
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import requests

URL = (
    "https://github.com/bltap-plmarket/dunnhumby-complete-journey/"
    "releases/download/v1.0-data/dunnhumby-complete-journey-data.zip"
)
SHA256 = "324288a8811c4ed86e85415fdee36f3692582e2cc9dd87866c0e333df237f782"
FILES = ("transaction_data.csv", "product.csv", "causal_data.csv")
DATA = Path(__file__).resolve().parent / "data"


def main():
    DATA.mkdir(exist_ok=True)
    missing = [name for name in FILES if not (DATA / name).is_file()]
    if not missing:
        print("Все файлы уже есть в data")
        return

    with TemporaryDirectory(dir=DATA) as tmp:
        archive = Path(tmp) / "source.zip"
        print("Скачиваем The Complete Journey (136 МБ)")
        with requests.get(URL, stream=True, timeout=120) as response:
            response.raise_for_status()
            with archive.open("wb") as dst:
                for chunk in response.iter_content(1024 * 1024):
                    dst.write(chunk)
        with archive.open("rb") as src:
            if hashlib.file_digest(src, "sha256").hexdigest() != SHA256:
                raise ValueError("Контрольная сумма архива не совпала")
        with ZipFile(archive) as z:
            for name in missing:
                target = Path(tmp) / name
                with z.open(name) as src, target.open("wb") as dst:
                    shutil.copyfileobj(src, dst)
                target.rename(DATA / name)
                print(name)


if __name__ == "__main__":
    main()
