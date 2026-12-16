# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/geo.py.md
"""OpenSeesPpy GeoObject base: identity via getUsage(); typed fem refs on Joint/Member/Section."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any, Iterator, Protocol

from .geoModel import GeoModel

if TYPE_CHECKING:
  from .base import FemObject, ModelConfig
  from .feModel import FeModel


class GeoUsageRef(Protocol):
  def toStr(self) -> str: ...


class GeoObject(ABC):
  """Geo base: identity via getUsage(); typed fem refs on Joint/Member/Section."""

  response: "Response | None"
  geoModel: GeoModel

  def __init__(self, geoModel: GeoModel, parent: GeoObject | None = None) -> None:
    self.response = None
    self.geoModel = geoModel
    self.parent = parent
    self.stage_results: dict[str, dict[str, Any]] = {}
    self.combo_dcrs: dict[str, dict[str, float]] = {}
    self.design_controller: Any | None = None
    self.design_iterator: Any | None = None
    self.collectedLoad: dict[str, float] = {}
    self.collectedMass: float = 0.0

  def add_collected_load(self, lc_name: str, val: float) -> None:
    self.collectedLoad[lc_name] = self.collectedLoad.get(lc_name, 0.0) + float(val)

  def set_collected_load(self, lc_name: str, val: float) -> None:
    self.collectedLoad[lc_name] = float(val)

  def add_collected_mass(self, mass: float) -> None:
    self.collectedMass += float(mass)

  def set_collected_mass(self, mass: float) -> None:
    self.collectedMass = float(mass)

  def rayleigh_damping_params(
    self,
    alpha_m: float,
    beta_k: float,
  ) -> tuple[float, float, float, float]:
    """Return (alphaM, betaK, betaKinit, betaKcomm) for elements owned by this GeoObject."""
    return (alpha_m, 0.0, 0.0, beta_k)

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
  def usage(self) -> GeoUsageRef:
    return self._usage

  @usage.setter
  def usage(self, value: GeoUsageRef) -> None:
    self._usage = value

  @property
  def isVisible(self) -> bool:
    return True

  def getUsage(self) -> GeoUsageRef:
    return self.usage

  def linkFem(self, obj: FemObject) -> None:
    """Register an opx fem object on this geo entity (override in subclasses)."""

  def unlinkFem(self, obj: FemObject) -> None:
    """Remove an opx fem object from this geo entity (override in subclasses)."""

  def objects(self) -> Iterator[GeoObject]:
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


if TYPE_CHECKING:
  from .response import Response
