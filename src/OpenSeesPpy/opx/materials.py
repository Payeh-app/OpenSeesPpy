# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/materials.py.md
from __future__ import annotations

from .base import FemObject, MatUsage
from .geo import GeoObject


class Material(FemObject[MatUsage]):
  def __init__(self, usage: MatUsage, geoSource: GeoObject) -> None:
    super().__init__(usage, geoSource)
