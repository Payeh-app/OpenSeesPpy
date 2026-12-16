# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/bim.py.md
"""OpenSeesPpy BimObject root base: identity via getUsage(); typed fem refs on Joint/Member/Section."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any, Iterator, Protocol

from .geoModel import GeoModel
from .types.vector import Vector

if TYPE_CHECKING:
  from .base import FemObject, ModelConfig
  from .feModel import FeModel
  from .response import Response
  from geoModel.entities.story import Story


class BimUsageRef(Protocol):
  def toStr(self) -> str: ...


class LocalAxes:
  """Local orthonormal coordinate frame supporting tuple indexing, dict access, and attribute lookup."""

  __slots__ = ("_axes",)

  def __init__(self, x_axis: Vector, y_axis: Vector, z_axis: Vector) -> None:
    self._axes: tuple[Vector, Vector, Vector] = (x_axis, y_axis, z_axis)

  def __getitem__(self, item: int | str) -> Vector:
    if isinstance(item, int):
      return self._axes[item]
    key = str(item).lower()
    if key in ("x", "0"):
      return self._axes[0]
    if key in ("y", "1"):
      return self._axes[1]
    if key in ("z", "2"):
      return self._axes[2]
    raise KeyError(f"Invalid axis identifier: {item!r}; expected 'x', 'y', 'z' or 0, 1, 2")

  @property
  def x(self) -> Vector:
    return self._axes[0]

  @property
  def y(self) -> Vector:
    return self._axes[1]

  @property
  def z(self) -> Vector:
    return self._axes[2]

  def __len__(self) -> int:
    return 3

  def __iter__(self):
    return iter(self._axes)

  def __eq__(self, other: object) -> bool:
    if isinstance(other, LocalAxes):
      return self._axes == other._axes
    if isinstance(other, (tuple, list)) and len(other) == 3:
      return self._axes == tuple(other)
    return False

  def __repr__(self) -> str:
    return f"LocalAxes(x={self._axes[0]}, y={self._axes[1]}, z={self._axes[2]})"


class BimObject(ABC):
  """Unified root base class for all physical, structural, and spatial entities in the building graph."""

  response: "Response | None"
  geoModel: GeoModel
  parent: "BimObject | None"
  id: str
  name: str
  unit: str
  damage_model: Any | None
  realizedResponses: list[Any]

  def __init__(
    self,
    geoModel: GeoModel | None = None,
    parent: BimObject | None = None,
    id: str = "",
    name: str = "",
    unit: str = "EA",
    damage_model: Any | None = None,
  ) -> None:
    self.response = None
    self.geoModel = geoModel
    self.parent = parent
    self.id = id
    self.name = name or id
    self.unit = unit
    self.damage_model = damage_model
    self.realizedResponses = []
    self._crds: Vector | None = None
    self._localAxes: LocalAxes | tuple[Vector, Vector, Vector] | None = None
    self._quantity: float | None = None
    self.stage_results: dict[str, dict[str, Any]] = {}
    self.combo_dcrs: dict[str, dict[str, float]] = {}
    self.design_controller: Any | None = None
    self.design_iterator: Any | None = None
    self.collectedLoad: dict[str, float] = {}
    self.collectedMass: float = 0.0

  @property
  def frag_code(self) -> str:
    """Fragility code SSOT delegated directly to damage_model."""
    dm = self.damage_model
    return dm.frag_code if dm is not None and hasattr(dm, "frag_code") else ""

  @property
  def crds(self) -> Vector:
    """Resolved 3D coordinates (centroid for multi-joint members, stored crds, or parent story)."""
    if self._crds is not None:
      return self._crds
    # Dynamic centroid for members with joints
    if hasattr(self, "joints"):
      joints = getattr(self, "joints", None)
      if isinstance(joints, list) and len(joints) > 0:
        pts = [j.crds for j in joints if hasattr(j, "crds")]
        if pts:
          avg_x = sum(p.x for p in pts) / len(pts)
          avg_y = sum(p.y for p in pts) / len(pts)
          avg_z = sum(p.z for p in pts) / len(pts)
          return Vector(avg_x, avg_y, avg_z)
    # Story center of mass & elevation
    if hasattr(self, "centerMassX"):
      cx = getattr(self, "centerMassX", 0.0)
      cy = getattr(self, "centerMassY", 0.0)
      cz = getattr(self, "elevation", 0.0)
      return Vector(cx, cy, cz)
    return Vector(0.0, 0.0, 0.0)

  @crds.setter
  def crds(self, value: Vector) -> None:
    self._crds = value

  @property
  def x(self) -> float:
    return self.crds.x

  @x.setter
  def x(self, val: float) -> None:
    c = self.crds
    self._crds = Vector(float(val), c.y, c.z)

  @property
  def y(self) -> float:
    return self.crds.y

  @y.setter
  def y(self, val: float) -> None:
    c = self.crds
    self._crds = Vector(c.x, float(val), c.z)

  @property
  def z(self) -> float:
    return self.crds.z

  @z.setter
  def z(self, val: float) -> None:
    c = self.crds
    self._crds = Vector(c.x, c.y, float(val))

  @property
  def localAxes(self) -> LocalAxes | None:
    """Local orthonormal coordinate frame (supports axes[0] and axes['x'])."""
    axes = self._localAxes
    if axes is None:
      return None
    if isinstance(axes, LocalAxes):
      return axes
    if isinstance(axes, tuple) and len(axes) == 3:
      return LocalAxes(axes[0], axes[1], axes[2])
    return None

  @localAxes.setter
  def localAxes(self, value: LocalAxes | tuple[Vector, Vector, Vector] | None) -> None:
    if value is None:
      self._localAxes = None
    elif isinstance(value, LocalAxes):
      self._localAxes = value
    elif isinstance(value, tuple) and len(value) == 3:
      self._localAxes = LocalAxes(value[0], value[1], value[2])
    else:
      self._localAxes = value

  @property
  def quantity(self) -> float:
    """Physical quantity getter (length for line members, area for walls, count for lumped/discrete)."""
    if self._quantity is not None:
      return float(self._quantity)
    # Check physicalLength / axialLength for framing members
    phys = getattr(self, "physicLength", None)
    if phys is not None and phys > 0.0:
      return float(phys)
    ax = getattr(self, "axialLength", None)
    if ax is not None and ax > 0.0:
      return float(ax)
    # Wall geometric area between 4 corner joints: 0.5 * |diag1 x diag2|
    joints = getattr(self, "joints", None)
    if isinstance(joints, list):
      if len(joints) == 4 and all(hasattr(j, "crds") for j in joints):
        diag1 = joints[2].crds - joints[0].crds
        diag2 = joints[3].crds - joints[1].crds
        cross = Vector.crossProduct(diag1, diag2)
        return float(0.5 * cross.norm())
      if len(joints) == 2 and all(hasattr(j, "crds") for j in joints):
        return float((joints[1].crds - joints[0].crds).norm())
    return 1.0

  @quantity.setter
  def quantity(self, val: float) -> None:
    self._quantity = float(val)

  def evaluate_local_edp(self, story: "Story") -> float:
    """Computes localized engineering demand parameter (EDP) from story diaphragm kinematics."""
    if self.damage_model is None:
      return 0.0
    axes = self.localAxes
    local_x = axes["x"] if axes is not None else Vector(1.0, 0.0, 0.0)
    return self.damage_model.compute_local_resp(self.x, self.y, local_x, story)

  def add_collected_load(self, lc_name: str, val: float) -> None:
    self.collectedLoad[lc_name] = self.collectedLoad.get(lc_name, 0.0) + float(val)

  def set_collected_load(self, lc_name: str, val: float) -> None:
    self.collectedLoad[lc_name] = float(val)

  def add_collected_mass(self, mass: float) -> None:
    self.collectedMass += float(mass)

  def set_collected_mass(self, mass: float) -> None:
    self.collectedMass = float(mass)

  def get_stage_result(self, stage_id: str, field: str | None = None, run_id: str = "_") -> Any:
    by_stage = self.stage_results.get(run_id, {})
    res = by_stage.get(stage_id)
    if field is not None and isinstance(res, dict):
      return res.get(field)
    return res

  def set_stage_result(self, stage_id: str, value: Any, field: str | None = None, run_id: str = "_") -> None:
    by_stage = self.stage_results.setdefault(run_id, {})
    if field is not None:
      sub = by_stage.setdefault(stage_id, {})
      if isinstance(sub, dict):
        sub[field] = value
      else:
        by_stage[stage_id] = {field: value}
    else:
      by_stage[stage_id] = value

  def get_combo_dcr(self, combo_name: str, limit_state: str = "max") -> float:
    by_state = self.combo_dcrs.get(combo_name, {})
    return by_state.get(limit_state, 0.0)

  def set_combo_dcr(self, combo_name: str, dcr: float, limit_state: str = "max") -> None:
    by_state = self.combo_dcrs.setdefault(combo_name, {})
    by_state[limit_state] = float(dcr)

  def max_dcr(self, combo_name: str | None = None) -> float:
    if combo_name is not None:
      by_state = self.combo_dcrs.get(combo_name, {})
      return max(by_state.values()) if by_state else 0.0
    all_vals: list[float] = []
    for by_state in self.combo_dcrs.values():
      all_vals.extend(by_state.values())
    return max(all_vals) if all_vals else 0.0

  @property
  def usage(self) -> BimUsageRef:
    return self._usage

  @usage.setter
  def usage(self, value: BimUsageRef) -> None:
    self._usage = value

  @property
  def isVisible(self) -> bool:
    return True

  def getUsage(self) -> BimUsageRef:
    return self.usage

  def linkFem(self, obj: FemObject) -> None:
    """Register an opx fem object on this entity (override in subclasses)."""

  def unlinkFem(self, obj: FemObject) -> None:
    """Remove an opx fem object from this entity (override in subclasses)."""

  def objects(self) -> Iterator[BimObject]:
    return
    yield  # unreachable; makes this a generator

  def unlinkFeMesh(self, fe: "FeModel | None" = None) -> None:
    """Clear FE refs this object creates in ``meshSelf``; override in subclasses."""
    if hasattr(self, "stage_results"):
      self.stage_results.clear()
    if hasattr(self, "combo_dcrs"):
      self.combo_dcrs.clear()
    for child in self.objects():
      child.unlinkFeMesh(fe)

  def meshSelf(self, fe: FeModel, config: ModelConfig | None, stage: Any) -> None:
    for child in self.objects():
      child.geoModel = self.geoModel
      child.meshSelf(fe, config, stage)
    if self.response is not None:
      self.response.meshSelf(fe, config, stage)

  def readResponse(self, row: int = 1) -> None:
    if self.response is not None:
      self.response.read(row)
    for child in self.objects():
      child.readResponse(row)
