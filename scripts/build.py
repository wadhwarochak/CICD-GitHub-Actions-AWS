
from pathlib import Path
import zipfile

# Identify project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DIST_DIR = PROJECT_ROOT / "dist"
ZIP_FILE = DIST_DIR / "application.zip"

# Files and folders to package
PACKAGE_ITEMS = [
    PROJECT_ROOT / "app",
    PROJECT_ROOT / "requirements.txt"
]

def build_package():
    DIST_DIR.mkdir(exist_ok=True)

    with zipfile.ZipFile(ZIP_FILE, "w", zipfile.ZIP_DEFLATED) as archive:
        for item in PACKAGE_ITEMS:
            if item.is_file():
                archive.write(item, item.relative_to(PROJECT_ROOT))

            elif item.is_dir():
                for file in item.rglob("*"):
                    if file.is_file() and "__pycache__" not in file.parts:
                        archive.write(file, file.relative_to(PROJECT_ROOT))

    print(f"Build successful: {ZIP_FILE}")

if __name__ == "__main__":
    build_package()
