# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/response.py.md
"""Response — geo-owned recording target (Phase G2)."""

from __future__ import annotations

from typing import TYPE_CHECKING, ClassVar

from .geo import GeoObject
from .geoModel import GeoModel, ORPHAN_GEO_MODEL

if TYPE_CHECKING:
  from .base import FemObject
  from .feModel import FeModel
  from .base import ModelConfig
  from .recorders import Recorder


class Response(GeoObject):
  """Recording layout on the geo tree; owns opx recorders via linkFem."""

  time_recorder: ClassVar[Response | None] = None
  step_times: ClassVar[list[float] | None] = None
  enable_step_times: ClassVar[bool] = True

  def __init__(self, parent: GeoObject | None = None, geoModel: GeoModel | None = None) -> None:
    gm = geoModel or (parent.geoModel if parent is not None else ORPHAN_GEO_MODEL)
    GeoObject.__init__(self, gm, parent)
    self.feRecorders: list[Recorder] = []
    self.column_map: dict[int, tuple[FemObject, int]] = {}
    self.control_responses: list[Response] = []

  def linkFem(self, obj: FemObject) -> None:
    from .recorders import Recorder as OpxRecorder

    if isinstance(obj, OpxRecorder) and obj not in self.feRecorders:
      self.feRecorders.append(obj)
      self._claim_time_recorder(obj)

  def unlinkFem(self, obj: FemObject) -> None:
    if obj in self.feRecorders:
      self.feRecorders.remove(obj)

  def _claim_time_recorder(self, recorder: Recorder) -> None:
    if not Response.enable_step_times:
      return
    if not recorder.time:
      return
    if Response.time_recorder is None:
      Response.time_recorder = self

  @classmethod
  def reset_time_state(cls) -> None:
    cls.time_recorder = None
    cls.step_times = None

  @classmethod
  def read_step_times(cls, max_rows: int = 100_000) -> list[float]:
    if not cls.enable_step_times:
      cls.step_times = []
      return []
    from ..OpenSeesXpy import OpenSeesXpy

    tr = cls.time_recorder
    if tr is None or not tr.feRecorders:
      cls.step_times = []
      return []
    rec = tr.feRecorders[0]
    times: list[float] = []
    for row in range(1, max_rows + 1):
      try:
        val = OpenSeesXpy.recorderValue(rec.tag, 1, row)
      except Exception:
        break
      times.append(float(val))
    cls.step_times = times
    return times

  def ensure_controls_meshed(self, fe: FeModel, config: ModelConfig | None, stage: object) -> None:
    for ctrl in self.control_responses:
      if not ctrl.feRecorders:
        ctrl.meshSelf(fe, config, stage)

  def read(self, row: int = 1) -> dict[int, float]:
    return {}


class SyntheticResponse(Response):
  """Synthetic response for members not physically meshed in a stage (e.g. viscous damper in static design)."""

  def __init__(
    self,
    parent: GeoObject | None = None,
    geoModel: GeoModel | None = None,
    evaluator: object = None,
  ) -> None:
    super().__init__(parent=parent, geoModel=geoModel)
    self.evaluator = evaluator
    self.values: dict[str, float] = {}

  def meshSelf(self, fe: FeModel, config: ModelConfig | None, stage: object) -> None:
    """Synthetic responses are computed analytically; zero physical OpenSees recorders meshed."""
    pass

  def read(self, row: int = 1) -> dict[int, float]:
    """Compute and store synthetic response values into parent stage_results."""
    if callable(self.evaluator):
      computed = self.evaluator(self.parent, row)
      if isinstance(computed, dict):
        self.values = {str(k): float(v) for k, v in computed.items()}
    elif isinstance(self.evaluator, dict):
      self.values = {str(k): float(v) for k, v in self.evaluator.items()}

    parent = self.parent
    if parent is not None and hasattr(parent, "stage_results"):
      geo = self.geoModel
      cur_stage = getattr(geo, "curStage", None)
      stage_id = cur_stage.stage_id if cur_stage is not None else "_"
      run_id = "_"
      session = getattr(geo, "analysis_session", None)
      if session is not None and getattr(session, "active_run", None) is not None:
        run_id = session.active_run.run_id
      parent.stage_results.setdefault(run_id, {})[stage_id] = dict(self.values)

    return {idx + 1: val for idx, val in enumerate(self.values.values())}
