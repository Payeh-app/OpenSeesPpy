# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/geoModel.py.md
"""Aggregate root marker for geo entity graphs."""

from __future__ import annotations

from abc import ABC


class GeoModel(ABC):
  """Aggregate root marker; aes ``geoModel.entities.GeoModel`` is the concrete implementation."""


class OrphanGeoModel(GeoModel):
  """Placeholder aggregate for geo entities created outside a model graph (e.g. tests)."""

  def memberValue(self, sg: str, key: str, default: object = None) -> object:
    _ = sg, key
    return default


ORPHAN_GEO_MODEL = OrphanGeoModel()
