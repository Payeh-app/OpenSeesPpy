# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/constraints.py.md
from __future__ import annotations

from typing import Literal

from ..OpenSeesXpy import OpenSeesXpy
from .base import CnstrntUsage, FemObject
from .geo import GeoObject
from .modelDmnsn import rigidDiaphragmDir
from .nodes import Node


class Constraint(FemObject[CnstrntUsage]):
  def __init__(self, usage: CnstrntUsage, geoSource: GeoObject) -> None:
    super().__init__(usage, geoSource)

  def removeOpenSees(self) -> None:
    return None


class MpConstraint(Constraint):
  """Multi-point constraint removable via ``remove mp $constrainedNodeTag``."""

  def constrainedNodeTags(self) -> list[int]:
    raise NotImplementedError

  def removeOpenSees(self) -> None:
    for nodeTag in self.constrainedNodeTags():
      OpenSeesXpy.remove("mp", nodeTag)


class EqualDof(MpConstraint):
  def __init__(
    self,
    usage: CnstrntUsage,
    geoSource: GeoObject,
    masterNode: Node,
    slaveNode: Node,
    dofs: list[int],
  ) -> None:
    super().__init__(usage, geoSource)
    self.masterNode = masterNode
    self.slaveNode = slaveNode
    self.dofs = dofs

  @classmethod
  def className(cls) -> str:
    return "EqualDof"

  def constrainedNodeTags(self) -> list[int]:
    return [self.slaveNode.tag]

  def create(self) -> int:
    OpenSeesXpy.equalDOF(self.masterNode.tag, self.slaveNode.tag, *self.dofs)
    return self.tag


class RigidDiaphragm(MpConstraint):
  def __init__(
    self,
    usage: CnstrntUsage,
    geoSource: GeoObject,
    rNode: Node,
    cNodes: list[Node],
  ) -> None:
    super().__init__(usage, geoSource)
    self.rNode = rNode
    self.cNodes = cNodes

  @classmethod
  def className(cls) -> str:
    return "RigidDiaphragm"

  def constrainedNodeTags(self) -> list[int]:
    return [n.tag for n in self.cNodes]

  def create(self) -> int:
    model = FemObject.activeModel
    if model is None:
      raise RuntimeError("RigidDiaphragm.create() requires an active FeModel")
    direction = rigidDiaphragmDir(model.numDmnsn, model.upDir)
    OpenSeesXpy.rigidDiaphragm(
      direction,
      self.rNode.tag,
      *[n.tag for n in self.cNodes],
    )
    return self.tag


class RigidLink(MpConstraint):
  def __init__(
    self,
    usage: CnstrntUsage,
    geoSource: GeoObject,
    linkType: Literal["bar", "beam"],
    rNode: Node,
    cNode: Node,
  ) -> None:
    super().__init__(usage, geoSource)
    self.linkType = linkType
    self.rNode = rNode
    self.cNode = cNode

  @classmethod
  def className(cls) -> str:
    return "RigidLink"

  def constrainedNodeTags(self) -> list[int]:
    return [self.cNode.tag]

  def create(self) -> int:
    OpenSeesXpy.rigidLink(self.linkType, self.rNode.tag, self.cNode.tag)
    return self.tag

class SpConstraint(Constraint):
  """
  Multi-dof single-point constraint. Each ``(dof, restrained)`` pair with
  ``restrained=True`` issues ``sp $nodeTag $dof 0.0`` (removable via
  ``remove sp $nodeTag $dof``). ``restrained=False`` skips that dof.
  """

  def __init__(
    self,
    usage: CnstrntUsage,
    geoSource: GeoObject,
    node: Node,
    dofFixes: dict[int, bool],
  ) -> None:
    super().__init__(usage, geoSource)
    self.node = node
    self.dofFixes = dofFixes

  @classmethod
  def className(cls) -> str:
    return "SpConstraint"

  def create(self) -> int:
    fixes = [0] * len(self.dofFixes)
    for dof, restrained in self.dofFixes.items():
      fixes[dof-1] = 1 if restrained else 0
    OpenSeesXpy.fix(self.node.tag, *fixes)
    return self.tag

  def removeOpenSees(self, dof: int|None = None) -> None:
    if dof is None:
      for dof in self.dofFixes:
        self.dofFixes[dof] = False
    else:
      self.dofFixes[dof] = False
    fixes = [0] * len(self.dofFixes)
    for dof, restrained in self.dofFixes.items():
      fixes[dof-1] = 1 if restrained else 0
    OpenSeesXpy.fix(self.node.tag, *fixes)
