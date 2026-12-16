"""DbFeModel: FeModel subclass backed directly by a restored OpenSees FileDatastore."""

from __future__ import annotations

import json
import os
from typing import Literal

from ..common import DirType
from ..OpenSeesXpy import OpenSeesXpy
from .feModel import FeModel
from .modelDmnsn import ModelDmnsn, resolveUpDir

DbState = Literal["meshed", "gravity_done", "nth_ready"]
DB_STATES: tuple[DbState, ...] = ("meshed", "gravity_done", "nth_ready")


class DbFeModel(FeModel):
  """FeModel initialized directly by restoring an OpenSees binary datastore.

  Versioned explicitly by ``state``:
  - ``"meshed"``: geometry/materials/elements/constraints only (before gravity).
  - ``"gravity_done"``: post-gravity state without NTH recorders.
  - ``"nth_ready"``: post-gravity + Rayleigh damping + native C++ recorders persisted in DB.
  """

  def __init__(
    self,
    db_path: str,
    *,
    state: DbState = "nth_ready",
    commit_tag: int = 1,
    g: float = 9.80665,
    up_dir: DirType | None = None,
  ) -> None:
    if state not in DB_STATES:
      raise ValueError(f"Unsupported DbState {state!r}; expected one of {DB_STATES}")
    self.db_path = os.path.abspath(db_path)
    self.db_prefix = os.path.join(self.db_path, "model")
    self.state: DbState = state
    self.commit_tag: int = int(commit_tag)
    self.g: float = float(g)
    self._explicit_up_dir: DirType | None = up_dir
    super().__init__(ModelDmnsn.twoD)
    self.ndm: int = 2
    self.ndf: int = 3
    self.node_tags: list[int] = []
    self.rec_tags: list[int] = []
    self.drift_rec_tags: list[int] = []
    self.global_drift_has_time: bool = False

  def wipe(self) -> None:
    self.node_tags.clear()
    self.rec_tags.clear()
    self.drift_rec_tags.clear()
    self.global_drift_has_time = False
    super().wipe()

  def create(
    self,
    *,
    include_recorders: bool = False,
  ) -> int:
    """Restore OpenSees domain and native C++ recorders directly from binary datastore."""
    if self._meshCreated:
      return len(self.node_tags)
    OpenSeesXpy.database("File", self.db_prefix)
    OpenSeesXpy.restore(self.commit_tag)

    node_tags = OpenSeesXpy.getNodeTags()
    ndm = OpenSeesXpy.getNDM()
    ndf = OpenSeesXpy.getNDF()
    if node_tags:
      first_node = node_tags[0]
      if ndm <= 0:
        ndm = len(OpenSeesXpy.nodeCoord(first_node))
      if ndf <= 0:
        disp = OpenSeesXpy.nodeDisp(first_node)
        ndf = len(disp) if isinstance(disp, (list, tuple)) else int(ndf or 3)
    self.ndm = ndm if ndm in (2, 3) else 2
    self.ndf = ndf if ndf > 0 else (3 if self.ndm == 2 else 6)
    self.numDmnsn = ModelDmnsn.twoD if self.ndm == 2 else ModelDmnsn.thrD
    if self.numDmnsn == ModelDmnsn.twoD:
      self.upDir = resolveUpDir(self.numDmnsn, None)
    else:
      inferred_up: DirType | None = self._explicit_up_dir
      if inferred_up is None:
        if node_tags:
          y_sum = sum(abs(float(OpenSeesXpy.nodeDisp(t)[1])) for t in node_tags)
          z_sum = sum(abs(float(OpenSeesXpy.nodeDisp(t)[2])) for t in node_tags)
          inferred_up = DirType.Y if (y_sum > z_sum * 2.0 and y_sum > 1e-9) else DirType.Z
        else:
          inferred_up = DirType.Z
      self.upDir = resolveUpDir(self.numDmnsn, inferred_up)

    self.node_tags = node_tags
    self.rec_tags = OpenSeesXpy.getRecorderTags(drift_only=False)
    self.drift_rec_tags = OpenSeesXpy.getRecorderTags(drift_only=True)
    self.edp_drift_rec_tags = []
    self.time_drift_rec_tags = []
    self.drift_rec_cols = {}
    self.edp_mode = ""
    self.global_drift_has_time = False
    meta_path = os.path.join(self.db_path, "nth_ready_meta.json")
    if os.path.isfile(meta_path):
      with open(meta_path, "r", encoding="utf-8") as mf:
        meta = json.load(mf)
      self.edp_drift_rec_tags = [int(t) for t in (meta.get("edp_drift_rec_tags") or [])]
      self.time_drift_rec_tags = [int(t) for t in (meta.get("time_drift_rec_tags") or [])]
      raw_cols = meta.get("drift_rec_cols") or {}
      self.drift_rec_cols = {int(k): int(v) for k, v in raw_cols.items()}
      self.edp_mode = str(meta.get("edp") or "")
      self.global_drift_has_time = bool(meta.get("global_drift_has_time", False))
      for reg in (meta.get("rayleigh_regions") or []):
        ele_tags = [int(t) for t in (reg.get("eleTags") or [])]
        if ele_tags:
          self.setRegion(
            int(reg["tag"]),
            "-eleOnly",
            *ele_tags,
            "-rayleigh",
            float(reg.get("alphaM", 0.0)),
            float(reg.get("betaK", 0.0)),
            float(reg.get("betaKinit", 0.0)),
            float(reg.get("betaKcomm", 0.0)),
          )
    self._meshCreated = True
    return len(self.node_tags)

  @property
  def horiz_dofs(self) -> tuple[int, ...]:
    if self.numDmnsn == ModelDmnsn.twoD:
      return (1,)
    if self.upDir == DirType.Z:
      return (1, 2)
    return (1, 3)

  @property
  def vert_dof(self) -> int:
    if self.numDmnsn == ModelDmnsn.twoD:
      return 2
    if self.upDir == DirType.Z:
      return 3
    return 2

  def apply_excitation(
    self,
    gm_paths: list[str],
    gm_dt: float,
    fac: float,
    *,
    vert_path: str | None = None,
    base_tag: int = 101,
  ) -> list[tuple[int, int]]:
    """Attach scaled Path timeSeries + UniformExcitation pattern(s) directly to the restored domain."""
    scale = float(fac) * self.g
    applied: list[tuple[int, int]] = []
    dofs = self.horiz_dofs
    for idx, gm_path in enumerate(gm_paths[: len(dofs)]):
      tag = base_tag + idx
      self.timeSeriesRaw("Path", tag, "-dt", float(gm_dt), "-filePath", gm_path, "-factor", scale)
      self.patternRaw("UniformExcitation", tag, dofs[idx], "-accel", tag)
      applied.append((tag, tag))
    if vert_path:
      tag = base_tag + len(gm_paths)
      self.timeSeriesRaw("Path", tag, "-dt", float(gm_dt), "-filePath", vert_path, "-factor", scale)
      self.patternRaw("UniformExcitation", tag, self.vert_dof, "-accel", tag)
      applied.append((tag, tag))
    return applied

  def flush_recorders(self) -> None:
    OpenSeesXpy.flushRecorders()

  def max_drift(self) -> float:
    """Compute peak absolute drift across active EDP C++ EnvelopeDrift recorder tags."""
    time_set = {int(t) for t in self.time_drift_rec_tags}
    active = [int(t) for t in self.edp_drift_rec_tags if int(t) not in time_set]
    if not active:
      active = [
        int(t)
        for t in (self.drift_rec_tags or OpenSeesXpy.getRecorderTags(drift_only=True))
        if int(t) not in time_set
      ]
    return self.max_drift_from_recorders(active)
