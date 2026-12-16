# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/__init__.py.md
import sys

if sys.maxsize < 2**31:
  raise RuntimeError('64 bit system is required')

# platform dependent
_is_win = sys.platform.startswith('win')
_is_linux = sys.platform.startswith('linux')
if not (_is_win or _is_linux):
  raise RuntimeError(
    'OpenSeesPpy is currently provided for Windows x64 and Linux x86_64 only.'
  )
if sys.version_info[0] != 3 or sys.version_info[1] not in (12, 13, 14):
  raise RuntimeError(
    'Supported Python versions are 3.12, 3.13, 3.14 (Windows x64 or Linux x86_64).'
  )
from .common import DirType, ForceUnit, LengthUnit, LogType, Units, UnitsItem
from .OpenSeesPpy import Model, OpenSeesPpy, OpenSeesMessageTracker
from .OpenSeesXpy import OpenSeesXpy
from . import opx
from .opx import *  # noqa: F403

__all__ = [
  "DirType",
  "ForceUnit",
  "LengthUnit",
  "LogType",
  "Units",
  "UnitsItem",
  "Model",
  "OpenSeesPpy",
  "OpenSeesMessageTracker",
  "OpenSeesXpy",
  "opx",
  *opx.__all__,
]
