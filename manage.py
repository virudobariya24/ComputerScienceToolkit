#!/usr/bin/env python
"""Root manage.py wrapper that delegates to backend/manage.py."""
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = ROOT_DIR / 'backend'
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from manage import main  # noqa: E402

if __name__ == '__main__':
    main()
