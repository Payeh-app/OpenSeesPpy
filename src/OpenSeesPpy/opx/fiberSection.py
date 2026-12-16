# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/fiberSection.py.md
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Sequence

from dataclasses import dataclass

from ..OpenSeesXpy import OpenSeesXpy
from .base import SecUsage
from .geo import GeoObject
from .geoModel import ORPHAN_GEO_MODEL
from .materials import Material
from .sections import Section


@dataclass(frozen=True, slots=True)
class FiberCellUsage:
  label: str

  def toStr(self) -> str:
    return self.label


class FiberCell(GeoObject, ABC):
  """Geo-owned fiber sub-component inside a ``SectionFiber`` block."""

  @abstractmethod
  def emit(self) -> None:
    ...


class Patch(FiberCell):
  """A ``patch`` of fibers (``quad`` / ``rect`` / ``circ``)."""

  def __init__(self, patchType: str, mat: Material, args: Sequence[Any], label: str = "Patch") -> None:
    GeoObject.__init__(self, ORPHAN_GEO_MODEL)
    self.patchType = patchType
    self.mat = mat
    self.args = list(args)
    self._label = label

  @property
  def usage(self) -> FiberCellUsage:
    return FiberCellUsage(self._label)

  def emit(self) -> None:
    OpenSeesXpy.patch(self.patchType, self.mat.tag, *self.args)


class Layer(FiberCell):
  """A ``layer`` of reinforcing fibers (``straight`` / ``circ``)."""

  def __init__(self, layerType: str, mat: Material, args: Sequence[Any], label: str = "Layer") -> None:
    GeoObject.__init__(self, ORPHAN_GEO_MODEL)
    self.layerType = layerType
    self.mat = mat
    self.args = list(args)
    self._label = label

  @property
  def usage(self) -> FiberCellUsage:
    return FiberCellUsage(self._label)

  def emit(self) -> None:
    OpenSeesXpy.layer(self.layerType, self.mat.tag, *self.args)


class Fiber(FiberCell):
  """A single ``fiber`` at ``(yLoc, zLoc)`` with ``area`` and a material."""

  def __init__(self, yLoc: float, zLoc: float, area: float, mat: Material) -> None:
    GeoObject.__init__(self, ORPHAN_GEO_MODEL)
    self.yLoc = yLoc
    self.zLoc = zLoc
    self.area = area
    self.mat = mat

  @property
  def usage(self) -> FiberCellUsage:
    return FiberCellUsage("Fiber")

  def emit(self) -> None:
    OpenSeesXpy.fiber(self.yLoc, self.zLoc, self.area, self.mat.tag)


class SectionFiber(Section):
  """Fiber section that owns its ``Patch`` / ``Layer`` / ``Fiber`` cells.

  ``create()`` opens the ``section Fiber`` block (with optional torsional
  stiffness ``gj``) and then emits each owned cell, so the whole fiber
  representation is self-contained on the object (no external ``patch`` /
  ``layer`` / ``fiber`` orchestration).
  """

  def __init__(
    self,
    usage: SecUsage,
    geoSource: GeoObject,
    gj: float | None = None,
    patches: list[Patch] | None = None,
    layers: list[Layer] | None = None,
    fibers: list[Fiber] | None = None,
  ) -> None:
    super().__init__(usage, geoSource)
    self.gj = gj
    self.patches: list[Patch] = patches if patches is not None else []
    self.layers: list[Layer] = layers if layers is not None else []
    self.fibers: list[Fiber] = fibers if fibers is not None else []

  @classmethod
  def className(cls) -> str:
    return "Fiber"

  def create(self) -> int:
    if self.gj is not None:
      OpenSeesXpy.section.Fiber(self.tag, self.gj)
    else:
      OpenSeesXpy._section_raw("Fiber", self.tag)
    for patch in self.patches:
      patch.emit()
    for layer in self.layers:
      layer.emit()
    for fiber in self.fibers:
      fiber.emit()
    return self.tag
