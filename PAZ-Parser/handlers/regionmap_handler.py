from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from _regionmap.registration import register_regionmap_handlers


register_regionmap_handlers()
