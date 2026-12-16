# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/meshLoc.py.md
"""Mesh location / role on opx ``FemUsage.mesh_type`` and geo entity getters."""

from __future__ import annotations

from enum import Enum


class MeshLoc(Enum):
  Jnt = 0
  Central = 1
  XP = 2
  XN = 3
  YP = 4
  YN = 5
  ZP = 6
  ZN = 7

  Ele_Mesh = 11
  Diaph_Center = 12
  Diaph_Corner = 14
  Connec = 13
  Isolator_Base = 15
  Moat_Wall = 16
  Leaning = 17
  Neoprene_Bottom = 18
  Neoprene_Top = 19

  Segment = 20
  HingeI = 21
  HingeJ = 22
  RigidLinkI = 23
  RigidLinkJ = 24
  GussetI = 25
  GussetJ = 26


_MEMBER_AXIS_LOCS = frozenset({
  MeshLoc.Segment,
  MeshLoc.HingeI,
  MeshLoc.HingeJ,
  MeshLoc.RigidLinkI,
  MeshLoc.RigidLinkJ,
  MeshLoc.GussetI,
  MeshLoc.GussetJ,
})


def member_axis_locs() -> frozenset[MeshLoc]:
  return _MEMBER_AXIS_LOCS


def to_meshloc(value: object) -> MeshLoc:
  if isinstance(value, MeshLoc):
    return value
  if isinstance(value, int):
    return MeshLoc(int(value))
  if isinstance(value, str):
    txt = value.strip()
    if txt.startswith("MeshLoc."):
      txt = txt.split(".", 1)[1]
    if txt.isdigit() or (txt.startswith("-") and txt[1:].isdigit()):
      return MeshLoc(int(txt))
    if txt in MeshLoc.__members__:
      return MeshLoc[txt]
  raise TypeError(f"Cannot convert to MeshLoc: {value} with type {type(value)}")
