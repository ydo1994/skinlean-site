#!/bin/sh
# בונה את האתר לתוך site2/
set -e
cd "$(dirname "$0")"
python3 build4.py >/dev/null
python3 localize.py shopmedia
