# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/nodes.py.md
from __future__ import annotations

from ..OpenSeesXpy import OpenSeesXpy
from .base import FemObject, NodeUsage
from .geo import GeoObject
from .types.vector import Vector


class Node(FemObject[NodeUsage]):
  def __init__(
    self,
    usage: NodeUsage,
    geoSource: GeoObject,
    crds: Vector | list[float],
    mass: list[float] | None = None,
  ) -> None:
    self.crds = Vector.fromAny(crds)
    self.mass = mass
    super().__init__(usage, geoSource)

  @classmethod
  def className(cls) -> str:
    return "Node"

  def create(self) -> int:
    from .base import FemObject

    crds = self.crds.toList()
    model = FemObject.activeModel
    if model is not None and model.numDmnsn.ndm() == 2 and len(crds) > 2:
      crds = [crds[0], crds[1]]
    if self.mass is not None:
      OpenSeesXpy.node(self.tag, *crds, "-mass", *self.mass)
    else:
      OpenSeesXpy.node(self.tag, *crds)
    return self.tag
