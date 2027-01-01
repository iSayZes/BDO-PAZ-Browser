from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from _xml.registration import register_xml_handlers


register_xml_handlers()
