import os
from pathlib import Path

UPLOAD_DIR = Path(os.getenv("GRANTS_UPLOAD_DIR", "./storage/grants_uploads"))
EXPORT_DIR = Path(os.getenv("GRANTS_EXPORT_DIR", "./storage/grants_exports"))
MAX_UPLOAD_MB = int(os.getenv("GRANTS_MAX_UPLOAD_MB", "10"))
