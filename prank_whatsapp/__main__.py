"""Entrypoint for running prank_whatsapp as a module: python3 -m prank_whatsapp"""

import sys
from .cli import main

if __name__ == "__main__":
    sys.exit(main())
