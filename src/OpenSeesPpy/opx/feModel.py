# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/feModel.py.md
from __future__ import annotations

import math
from typing import Any, Callable, Sequence, TypeVar

from ..common import DirType, LogType
from ..OpenSeesXpy import OpenSeesXpy
from .modelDmnsn import ModelDmnsn, resolveUpDir
from .analysis import (
  Algorithm,
  Analysis,
  Constraints,
  Integrator,
  Numberer,
  System,
  Test,
)
from .base import (
  BlockUsage,
  CnstrntUsage,
  EleUsage,
  FemObject,
  FemUsage,
  FrctnModlUsage,
  NodeUsage,
  IntegUsage,
  MassUsage,
  MatUsage,
  OpsObject,
  PatternUsage,
  RecorderUsage,
  RegionUsage,
  SecUsage,
  TimeseriesUsage,
  TransfUsage,
)
from .beamIntegration import BeamIntegration
from .block import Block2D, Block3D
from .geomTransf import GeomTransf
from .constraints import Constraint
from .frictionModels import FrictionModel
from .mass import Mass
from .rayleigh import Rayleigh
from .region import Region
from .elements import Element
from .materials import Material
from .nodes import Node
from .patterns import Pattern
from .recorders import Recorder
from .sections import Section
from .timeSeries import TimeSeries

T = TypeVar("T", bound=FemObject)
U = TypeVar("U", bound=FemUsage)


class FeModel(OpsObject):
  def __init__(
    self,
    numDmnsn: ModelDmnsn = ModelDmnsn.twoD,
    upDir: DirType | None = None,
  ) -> None:
    self.numDmnsn = numDmnsn
    self.upDir = resolveUpDir(numDmnsn, upDir)

    self.matObjs: dict[MatUsage, Material] = {}
    self.secObjs: dict[SecUsage, Section] = {}
    self.integObjs: dict[IntegUsage, BeamIntegration] = {}
    self.transfObjs: dict[TransfUsage, GeomTransf] = {}
    self.nodeObjs: dict[NodeUsage, Node] = {}
    self.eleObjs: dict[EleUsage, Element] = {}
    self.timesrsObjs: dict[TimeseriesUsage, TimeSeries] = {}
    self.patrnObjs: dict[PatternUsage, Pattern] = {}
    self.cnstrntObjs: dict[CnstrntUsage, Constraint] = {}
    self.rcrdrObjs: dict[RecorderUsage, Recorder] = {}
    self.massObjs: dict[MassUsage, Mass] = {}
    self.regionObjs: dict[RegionUsage, Region] = {}
    self.frctnmdlObjs: dict[FrctnModlUsage, FrictionModel] = {}
    self.blckObjs: dict[BlockUsage, Block2D | Block3D] = {}

    self.matTagByUsage: dict[MatUsage, int] = {}
    self.matUsageByTag: dict[int, MatUsage] = {}
    self.secTagByUsage: dict[SecUsage, int] = {}
    self.secUsageByTag: dict[int, SecUsage] = {}
    self.integTagByUsage: dict[IntegUsage, int] = {}
    self.integUsageByTag: dict[int, IntegUsage] = {}
    self.transfTagByUsage: dict[TransfUsage, int] = {}
    self.transfUsageByTag: dict[int, TransfUsage] = {}
    self.nodeTagByUsage: dict[NodeUsage, int] = {}
    self.nodeUsageByTag: dict[int, NodeUsage] = {}
    self.eleTagByUsage: dict[EleUsage, int] = {}
    self.eleUsageByTag: dict[int, EleUsage] = {}
    self.tmsrsTagByUsage: dict[TimeseriesUsage, int] = {}
    self.tmsrsUsageByTag: dict[int, TimeseriesUsage] = {}
    self.ptrnTagByUsage: dict[PatternUsage, int] = {}
    self.ptrnUsageByTag: dict[int, PatternUsage] = {}
    self.cstrTagByUsage: dict[CnstrntUsage, int] = {}
    self.cstrUsageByTag: dict[int, CnstrntUsage] = {}
    self.rcrdrTagByUsage: dict[RecorderUsage, int] = {}
    self.rcrdrUsageByTag: dict[int, RecorderUsage] = {}
    self.regTagByUsage: dict[RegionUsage, int] = {}
    self.regUsageByTag: dict[int, RegionUsage] = {}
    self.frnTagByUsage: dict[FrctnModlUsage, int] = {}
    self.frnUsageByTag: dict[int, FrctnModlUsage] = {}

    self.rayleigh: Rayleigh | None = None
    self.rayleighRegions: list[dict[str, Any]] = []
    self.edp_drift_rec_tags: list[int] = []
    self.time_drift_rec_tags: list[int] = []
    self.drift_rec_cols: dict[int, int] = {}
    self.edp_mode: str = ""
    self.constraints: Constraints | None = None
    self.numberer: Numberer | None = None
    self.system: System | None = None
    self.test: Test | None = None
    self.algorithm: Algorithm | None = None
    self.integrator: Integrator | None = None
    self.analysis: Analysis | None = None

    self._meshCreated = False
    # Command log: set before create(); create() calls logCommands automatically when set.
    self.logPath: str | None = None
    # Header written when create() opens the log (not the append-only logComment method).
    self.logOpenComment: str = ""
    self.logEcho: bool = False
    self.logFormat: LogType = LogType.python

  def wipe(self) -> None:
    """Clear FE object registries for a remesh; does not call OpenSees domain wipe."""
    self.matObjs.clear()
    self.secObjs.clear()
    self.integObjs.clear()
    self.transfObjs.clear()
    self.nodeObjs.clear()
    self.eleObjs.clear()
    self.timesrsObjs.clear()
    self.patrnObjs.clear()
    self.cnstrntObjs.clear()
    self.rcrdrObjs.clear()
    self.massObjs.clear()
    self.regionObjs.clear()
    self.frctnmdlObjs.clear()
    self.blckObjs.clear()
    self.matTagByUsage.clear()
    self.matUsageByTag.clear()
    self.secTagByUsage.clear()
    self.secUsageByTag.clear()
    self.integTagByUsage.clear()
    self.integUsageByTag.clear()
    self.transfTagByUsage.clear()
    self.transfUsageByTag.clear()
    self.nodeTagByUsage.clear()
    self.nodeUsageByTag.clear()
    self.eleTagByUsage.clear()
    self.eleUsageByTag.clear()
    self.tmsrsTagByUsage.clear()
    self.tmsrsUsageByTag.clear()
    self.ptrnTagByUsage.clear()
    self.ptrnUsageByTag.clear()
    self.cstrTagByUsage.clear()
    self.cstrUsageByTag.clear()
    self.rcrdrTagByUsage.clear()
    self.rcrdrUsageByTag.clear()
    self.regTagByUsage.clear()
    self.regUsageByTag.clear()
    self.frnTagByUsage.clear()
    self.frnUsageByTag.clear()
    self.rayleigh = None
    self.rayleighRegions.clear()
    self.edp_drift_rec_tags.clear()
    self.time_drift_rec_tags.clear()
    self.drift_rec_cols.clear()
    self.edp_mode = ""
    self.constraints = None
    self.numberer = None
    self.system = None
    self.test = None
    self.algorithm = None
    self.integrator = None
    self.analysis = None
    self._meshCreated = False

  def wipeDomain(self) -> None:
    """Wipe the OpenSees domain and response time-state (process-level)."""
    from .response import Response

    if getattr(OpenSeesXpy, "cmndsLog", None) is not None:
      OpenSeesXpy.cmndsLog.close()
      OpenSeesXpy.cmndsLog = None
    OpenSeesXpy.wipe()
    Response.reset_time_state()

  def wipeAnalysis(self) -> None:
    OpenSeesXpy.wipeAnalysis()

  def analyze(self, num_steps: int, dt: float | None = None) -> int:
    if dt is None:
      return int(OpenSeesXpy.analyze(num_steps))
    return int(OpenSeesXpy.analyze(num_steps, dt))

  def eigen(self, num_modes: int) -> list[float]:
    try:
      try:
        OpenSeesXpy.numberer("RCM")
      except Exception:
        pass
      return list(OpenSeesXpy.eigen(num_modes))
    except Exception:
      return list(OpenSeesXpy.eigen("-fullGenLapack", num_modes))

  def nodeEigenvector(self, tag: int, mode: int) -> list[float]:
    return OpenSeesXpy.nodeEigenvector(tag, mode)

  def modalProperties(self, *args: str) -> dict[str, Any]:
    return OpenSeesXpy.modalProperties(*args)

  def loadConst(self, *args: object) -> None:
    OpenSeesXpy.loadConst(*args)

  def eleLoad(self, *args: object) -> None:
    OpenSeesXpy.eleLoad(*args)

  def timeSeriesLinear(self, tag: int, factor: float = 1.0) -> None:
    OpenSeesXpy.timeSeries.Linear(tag, factor)

  def timeSeriesConstant(self, tag: int, factor: float = 1.0) -> None:
    OpenSeesXpy.timeSeries.Constant(tag, factor)

  def patternPlain(
    self,
    pattern_tag: int,
    series_tag: int,
    factor: float | None = None,
  ) -> None:
    if factor is None:
      OpenSeesXpy.pattern.Plain(pattern_tag, series_tag)
    else:
      OpenSeesXpy.pattern.Plain(pattern_tag, series_tag, factor)

  def nodalLoad(self, node_tag: int, *forces: float) -> None:
    OpenSeesXpy._load_raw(node_tag, *forces)

  def sp(self, node_tag: int, dof: int, value: float) -> None:
    OpenSeesXpy.sp(node_tag, dof, value)

  def getTime(self) -> float:
    return float(OpenSeesXpy.getTime())

  def nodeDisp(self, node_tag: int, dof: int) -> float:
    return float(OpenSeesXpy.nodeDisp(node_tag, dof))

  def remove(self, *args: object) -> None:
    OpenSeesXpy.remove(*args)

  def reset(self) -> None:
    """Reset committed OpenSees domain state to time 0 without removing entities."""
    if self._meshCreated:
      OpenSeesXpy.reset()

  def sync_pending(self) -> int:
    """Assign tags and create any incrementally added FE objects whose tag is 0."""
    if not self._meshCreated:
      return 0
    stores = (
      (self.matObjs, self.matTagByUsage, self.matUsageByTag),
      (self.secObjs, self.secTagByUsage, self.secUsageByTag),
      (self.integObjs, self.integTagByUsage, self.integUsageByTag),
      (self.transfObjs, self.transfTagByUsage, self.transfUsageByTag),
      (self.nodeObjs, self.nodeTagByUsage, self.nodeUsageByTag),
      (self.eleObjs, self.eleTagByUsage, self.eleUsageByTag),
      (self.cnstrntObjs, self.cstrTagByUsage, self.cstrUsageByTag),
    )
    prev_model = FemObject.activeModel
    FemObject.activeModel = self
    created = 0
    try:
      for obj_dict, tag_by_usage, usage_by_tag in stores:
        next_tag = max(usage_by_tag.keys(), default=0) + 1
        for usage, obj in obj_dict.items():
          if obj.tag > 0:
            continue
          obj.tag = next_tag
          tag_by_usage[usage] = next_tag
          usage_by_tag[next_tag] = usage
          OpenSeesXpy.tagNextCommand(usage.id)
          obj.create()
          next_tag += 1
          created += 1
    finally:
      FemObject.activeModel = prev_model
    return created

  def setConstraints(self, *args: object) -> None:
    OpenSeesXpy.constraints(*args)

  def setNumberer(self, *args: object) -> None:
    OpenSeesXpy.numberer(*args)

  def setSystem(self, *args: object) -> None:
    OpenSeesXpy.system(*args)

  def setTest(self, *args: object) -> None:
    OpenSeesXpy.test(*args)

  def setAlgorithm(self, *args: object) -> None:
    OpenSeesXpy.algorithm(*args)

  def setIntegrator(self, *args: object) -> None:
    OpenSeesXpy.integrator(*args)

  def setAnalysis(self, *args: object) -> None:
    OpenSeesXpy.analysis(*args)

  def setRayleigh(self, *args: float) -> None:
    OpenSeesXpy.rayleigh(*args)

  def setRegion(self, tag: int, *args: object) -> None:
    OpenSeesXpy.region(tag, *args)

  def apply_rayleigh_regions(
    self,
    alpha_m: float,
    beta_k: float,
  ) -> list[dict[str, Any]]:
    """Create OpenSees Rayleigh damping regions from element doRayleigh and geoSource policy."""
    global_params = (alpha_m, 0.0, 0.0, beta_k)
    grouped: dict[tuple[float, float, float, float], list[int]] = {}
    for ele in self.eleObjs.values():
      tag = int(ele.tag)
      if tag <= 0:
        continue
      if not ele.doRayleigh:
        params = (0.0, 0.0, 0.0, 0.0)
      else:
        params = ele.geoSource.rayleigh_damping_params(alpha_m, beta_k)
      if params != global_params:
        grouped.setdefault(params, []).append(tag)
    reg_base = max((int(k) for k in self.regUsageByTag.keys()), default=0) + 90001
    regions: list[dict[str, Any]] = []
    for params, tags in grouped.items():
      if not tags:
        continue
      am, bk, bki, bkc = params
      regions.append({
        "tag": reg_base + len(regions),
        "eleTags": sorted(set(tags)),
        "alphaM": am,
        "betaK": bk,
        "betaKinit": bki,
        "betaKcomm": bkc,
      })
    self.rayleighRegions = regions
    for reg in regions:
      self.setRegion(
        reg["tag"],
        "-eleOnly",
        *reg["eleTags"],
        "-rayleigh",
        reg["alphaM"],
        reg["betaK"],
        reg["betaKinit"],
        reg["betaKcomm"],
      )
    return regions

  def timeSeriesRaw(self, *args: object) -> None:
    OpenSeesXpy._timeSeries_raw(*args)

  def patternRaw(self, *args: object) -> None:
    OpenSeesXpy._pattern_raw(*args)

  def recorderValue(self, *args: object) -> float:
    return float(OpenSeesXpy.recorderValue(*args))

  def eleResponse(self, ele_tag: int, *args: object) -> list[float]:
    return [float(v) for v in (OpenSeesXpy.eleResponse(ele_tag, *args) or ())]

  def uniaxialMaterialRaw(self, mat_type: str, tag: int, *args: object) -> None:
    OpenSeesXpy._uniaxial_material_raw(mat_type, tag, *args)

  def vup(self, *args: object) -> None:
    OpenSeesXpy.vup(*args)

  def prp(self, *args: object) -> None:
    OpenSeesXpy.prp(*args)

  def display(self, *args: object) -> None:
    OpenSeesXpy.display(*args)

  @property
  def recorder(self) -> object:
    """Recorder factory namespace (EnvelopeNode, Element, …) via OpenSeesXpy."""
    return OpenSeesXpy.recorder

  def create(
    self,
    *,
    include_recorders: bool = False,
  ) -> int:
    if self._meshCreated:
      if include_recorders:
        return self.createRecorders()
      return 0
    if self.logPath:
      self.logCommands(
        filename=self.logPath,
        comment=self.logOpenComment,
        echo=self.logEcho,
        format=self.logFormat,
      )
    FemObject.activeModel = self
    self._createModel()
    self._assignAllTags()
    total = 0
    for obj in self._createOrder(include_recorders=include_recorders):
      OpenSeesXpy.tagNextCommand(obj.usage.id)
      if isinstance(obj, Recorder):
        tag = obj.create()
        self._registerRecorderTag(obj.usage, obj, tag)
      else:
        obj.create()
      total += 1
    self._meshCreated = True
    return total

  def createRecorders(self) -> int:
    FemObject.activeModel = self
    count = 0
    for usage, obj in self.rcrdrObjs.items():
      if usage in self.rcrdrTagByUsage:
        continue
      OpenSeesXpy.tagNextCommand(obj.usage.id)
      tag = obj.create()
      self._registerRecorderTag(usage, obj, tag)
      count += 1
    return count

  def _createModel(self) -> None:
    OpenSeesXpy.model(self.numDmnsn.ndm(), self.numDmnsn.ndf())
    if self.numDmnsn.ndm() == 3 and self.upDir is not None:
      OpenSeesXpy.upDir(self.upDir)

  def _createOrder(self, *, include_recorders: bool = True) -> list[FemObject]:
    order: list[FemObject] = []
    order.extend(self.matObjs.values())
    order.extend(self.secObjs.values())
    order.extend(self.integObjs.values())
    order.extend(self.transfObjs.values())
    order.extend(self.frctnmdlObjs.values())
    order.extend(self.blckObjs.values())
    order.extend(self.nodeObjs.values())
    order.extend(self.massObjs.values())
    order.extend(self.eleObjs.values())
    order.extend(self.regionObjs.values())
    order.extend(self.timesrsObjs.values())
    order.extend(self.patrnObjs.values())
    order.extend(self.cnstrntObjs.values())
    if include_recorders:
      order.extend(self.rcrdrObjs.values())
    return order

  def _assertUnique(self, store: dict[U, T], usage: U, label: str) -> None:
    if usage in store:
      raise ValueError(f"{label} usage already registered: {usage!r}")

  def _assignAllTags(self) -> None:
    self._assignTags(self.matObjs, self.matTagByUsage, self.matUsageByTag)
    self._assignTags(self.secObjs, self.secTagByUsage, self.secUsageByTag)
    self._assignTags(self.integObjs, self.integTagByUsage, self.integUsageByTag)
    self._assignTags(self.transfObjs, self.transfTagByUsage, self.transfUsageByTag)
    self._assignTags(self.nodeObjs, self.nodeTagByUsage, self.nodeUsageByTag)
    self._assignTags(self.eleObjs, self.eleTagByUsage, self.eleUsageByTag)
    self._assignTags(self.timesrsObjs, self.tmsrsTagByUsage, self.tmsrsUsageByTag)
    self._assignTags(self.patrnObjs, self.ptrnTagByUsage, self.ptrnUsageByTag)
    self._assignTags(self.cnstrntObjs, self.cstrTagByUsage, self.cstrUsageByTag)
    self._assignTags(self.regionObjs, self.regTagByUsage, self.regUsageByTag)
    self._assignTags(self.frctnmdlObjs, self.frnTagByUsage, self.frnUsageByTag)

  def _assignTags(
    self,
    objs: dict[U, T],
    tagByUsage: dict[U, int],
    usageByTag: dict[int, U],
  ) -> None:
    tagByUsage.clear()
    usageByTag.clear()
    for i, (usage, obj) in enumerate(objs.items()):
      tag = 1 + i
      obj.tag = tag
      tagByUsage[usage] = tag
      usageByTag[tag] = usage

  def _registerRecorderTag(self, usage: RecorderUsage, obj: Recorder, tag: int) -> None:
    obj.tag = tag
    self.rcrdrTagByUsage[usage] = tag
    self.rcrdrUsageByTag[tag] = usage

  def addMaterial(self, obj: Material) -> None:
    self._assertUnique(self.matObjs, obj.usage, "Material")
    self.matObjs[obj.usage] = obj

  def removeMaterial(self, usage: MatUsage) -> None:
    self._removeFemOnly(self.matObjs, usage, self.matTagByUsage, self.matUsageByTag)

  def addSection(self, obj: Section) -> None:
    self._assertUnique(self.secObjs, obj.usage, "Section")
    self.secObjs[obj.usage] = obj

  def removeSection(self, usage: SecUsage) -> None:
    self._removeFemOnly(self.secObjs, usage, self.secTagByUsage, self.secUsageByTag)

  def addBeamIntegration(self, obj: BeamIntegration) -> None:
    self._assertUnique(self.integObjs, obj.usage, "BeamIntegration")
    self.integObjs[obj.usage] = obj

  def removeBeamIntegration(self, usage: IntegUsage) -> None:
    self._removeFemOnly(self.integObjs, usage, self.integTagByUsage, self.integUsageByTag)

  def addGeomTransf(self, obj: GeomTransf) -> None:
    self._assertUnique(self.transfObjs, obj.usage, "GeomTransf")
    self.transfObjs[obj.usage] = obj

  def removeGeomTransf(self, usage: TransfUsage) -> None:
    self._removeFemOnly(self.transfObjs, usage, self.transfTagByUsage, self.transfUsageByTag)

  def addNode(self, obj: Node) -> None:
    self._assertUnique(self.nodeObjs, obj.usage, "Node")
    self.nodeObjs[obj.usage] = obj

  def removeNode(self, usage: NodeUsage) -> None:
    self._removeWithOpenSees(
      self.nodeObjs, usage, self.nodeTagByUsage, self.nodeUsageByTag,
      lambda _obj, tag: OpenSeesXpy.remove("node", tag),
    )

  def addElement(self, obj: Element) -> None:
    self._assertUnique(self.eleObjs, obj.usage, "Element")
    self.eleObjs[obj.usage] = obj

  def removeElement(self, usage: EleUsage) -> None:
    self._removeWithOpenSees(
      self.eleObjs, usage, self.eleTagByUsage, self.eleUsageByTag,
      lambda _obj, tag: OpenSeesXpy.remove("element", tag),
    )

  def addTimeSeries(self, obj: TimeSeries) -> None:
    self._assertUnique(self.timesrsObjs, obj.usage, "TimeSeries")
    self.timesrsObjs[obj.usage] = obj

  def removeTimeSeries(self, usage: TimeseriesUsage) -> None:
    self._removeFemOnly(self.timesrsObjs, usage, self.tmsrsTagByUsage, self.tmsrsUsageByTag)

  def addPattern(self, obj: Pattern) -> None:
    self._assertUnique(self.patrnObjs, obj.usage, "Pattern")
    self.patrnObjs[obj.usage] = obj

  def removePattern(self, usage: PatternUsage) -> None:
    self._removeWithOpenSees(
      self.patrnObjs, usage, self.ptrnTagByUsage, self.ptrnUsageByTag,
      lambda _obj, tag: OpenSeesXpy.remove("loadPattern", tag),
    )

  def addMass(self, obj: Mass) -> None:
    self._assertUnique(self.massObjs, obj.usage, "Mass")
    self.massObjs[obj.usage] = obj

  def removeMass(self, usage: MassUsage) -> None:
    self._removeFemOnly(self.massObjs, usage, {}, {})

  def addRegion(self, obj: Region) -> None:
    self._assertUnique(self.regionObjs, obj.usage, "Region")
    self.regionObjs[obj.usage] = obj

  def removeRegion(self, usage: RegionUsage) -> None:
    self._removeFemOnly(self.regionObjs, usage, self.regTagByUsage, self.regUsageByTag)

  def addFrictionModel(self, obj: FrictionModel) -> None:
    self._assertUnique(self.frctnmdlObjs, obj.usage, "FrictionModel")
    self.frctnmdlObjs[obj.usage] = obj

  def removeFrictionModel(self, usage: FrctnModlUsage) -> None:
    self._removeFemOnly(self.frctnmdlObjs, usage, self.frnTagByUsage, self.frnUsageByTag)

  def addBlock(self, obj: Block2D | Block3D) -> None:
    self._assertUnique(self.blckObjs, obj.usage, "Block")
    self.blckObjs[obj.usage] = obj

  def removeBlock(self, usage: BlockUsage) -> None:
    self._removeFemOnly(self.blckObjs, usage, {}, {})

  def addConstraint(self, obj: Constraint) -> None:
    from OpenSeesPpy.opx.constraints import EqualDof, RigidLink

    if isinstance(obj, (EqualDof, RigidLink)) and not str(obj.usage.id).startswith("selfcheck,"):
      raise RuntimeError(
        f"{obj.__class__.__name__} is forbidden on product mesh (usage={obj.usage.id!r}); "
        "replace beam-type rigidLink with rigid elasticBeamColumn, rod-type with rigid truss, or merge coincident nodes"
      )
    self._assertUnique(self.cnstrntObjs, obj.usage, "Constraint")
    self.cnstrntObjs[obj.usage] = obj

  def removeConstraint(self, usage: CnstrntUsage) -> None:
    obj = self.cnstrntObjs.get(usage)
    if obj is not None:
      obj.removeOpenSees()
    self._removeFemOnly(self.cnstrntObjs, usage, self.cstrTagByUsage, self.cstrUsageByTag)

  def addRecorder(self, obj: Recorder) -> None:
    self._assertUnique(self.rcrdrObjs, obj.usage, "Recorder")
    self.rcrdrObjs[obj.usage] = obj

  def removeRecorder(self, usage: RecorderUsage) -> None:
    self._removeWithOpenSees(
      self.rcrdrObjs, usage, self.rcrdrTagByUsage, self.rcrdrUsageByTag,
      lambda _obj, tag: OpenSeesXpy.remove("recorder", tag),
    )

  def removeAllRecorders(self) -> None:
    OpenSeesXpy.remove("recorders")
    for usage in list(self.rcrdrObjs.keys()):
      self._removeFemOnly(self.rcrdrObjs, usage, self.rcrdrTagByUsage, self.rcrdrUsageByTag)

  def _removeWithOpenSees(
    self,
    objDict: dict[U, T],
    usage: U,
    tagByUsage: dict[U, int],
    usageByTag: dict[int, U],
    removeFn: Callable[[T, int], None],
  ) -> None:
    obj = objDict.get(usage)
    tag = tagByUsage.get(usage)
    if obj is not None and tag is not None and tag != 0:
      removeFn(obj, tag)
    self._removeFemOnly(objDict, usage, tagByUsage, usageByTag)

  def _removeFemOnly(
    self,
    objDict: dict[U, T],
    usage: U,
    tagByUsage: dict[U, int],
    usageByTag: dict[int, U],
  ) -> None:
    obj = objDict.pop(usage, None)
    if obj is None:
      return
    tag = tagByUsage.pop(usage, None)
    if tag is not None:
      usageByTag.pop(tag, None)
    obj.geoSource.unlinkFem(obj)
    obj.tag = 0

  def matByUsage(self, usage: MatUsage) -> Material:
    return self.matObjs[usage]

  def matByTag(self, tag: int) -> Material:
    return self.matObjs[self.matUsageByTag[tag]]

  def eleByUsage(self, usage: EleUsage) -> Element:
    return self.eleObjs[usage]

  def eleByTag(self, tag: int) -> Element:
    return self.eleObjs[self.eleUsageByTag[tag]]

  def nodeByUsage(self, usage: NodeUsage) -> Node:
    return self.nodeObjs[usage]

  def nodeByTag(self, tag: int) -> Node:
    return self.nodeObjs[self.nodeUsageByTag[tag]]

  def secByUsage(self, usage: SecUsage) -> Section:
    return self.secObjs[usage]

  def secByTag(self, tag: int) -> Section:
    return self.secObjs[self.secUsageByTag[tag]]

  def integByUsage(self, usage: IntegUsage) -> BeamIntegration:
    return self.integObjs[usage]

  def integByTag(self, tag: int) -> BeamIntegration:
    return self.integObjs[self.integUsageByTag[tag]]

  def transfByUsage(self, usage: TransfUsage) -> GeomTransf:
    return self.transfObjs[usage]

  def transfByTag(self, tag: int) -> GeomTransf:
    return self.transfObjs[self.transfUsageByTag[tag]]

  def tmsrsByUsage(self, usage: TimeseriesUsage) -> TimeSeries:
    return self.timesrsObjs[usage]

  def ptrnByUsage(self, usage: PatternUsage) -> Pattern:
    return self.patrnObjs[usage]

  def logCommands(
    self,
    filename: str = "",
    comment: str = "",
    echo: bool = False,
    format: LogType = LogType.python,
  ) -> None:
    """Start logging OpenSees commands.

    Prefer setting ``self.logPath`` (and optional ``logOpenComment``) so ``create()``
    invokes this automatically before emitting the L3 mesh.
    """
    OpenSeesXpy.logCommands(filename=filename, comment=comment, echo=echo, format=format)

  def logComment(self, text: str) -> None:
    """Append a ``#`` comment to the open L4 command log."""
    OpenSeesXpy.logComment(text)

  def verticalCoordIndex(self) -> int:
    """Index into ``Node.crds`` for the vertical (gravity) coordinate."""
    if self.numDmnsn == ModelDmnsn.twoD:
      return 1
    if self.upDir == DirType.Z:
      return 2
    return 1

  def defaultBaseSupportDofFixes(self) -> dict[int, bool]:
    """Translation-fixed, rotation-free base for non-joint ground nodes.

    Returns a dict[int, bool] that fixes translations and frees rotations
    (old style), but matches new expected output shape: [1,1,0] for ndf==3,
    [1,1,1,0,0,0] for ndf==6.
    """
    ndf = self.numDmnsn.ndf()
    # Build the expected list of fixed/free as 1/0:
    if ndf == 3:
      dof_flags = [1, 1, 0]
    elif ndf == 6:
      dof_flags = [1, 1, 1, 0, 0, 0]
    else:
      dof_flags = [1 if dof <= 3 else 0 for dof in range(1, ndf + 1)]
    fixes = {dof: bool(dof_flags[dof - 1]) for dof in range(1, ndf + 1)}
    return fixes

  def baseSupportDofFixes(self, fixity: Sequence[int]) -> dict[int, bool]:
    """Map story-0 ``Joint.fixityFlag`` DOF list to ``SpConstraint`` dof fixes."""
    from utils.fixity_flags import base_fixity_cell_to_dof_fixes

    return base_fixity_cell_to_dof_fixes(fixity, self)

  def _baseHorizontalRotationDofs(self) -> tuple[int, int]:
    if self.upDir == DirType.Z:
      return (4, 5)
    if self.upDir == DirType.Y:
      return (4, 6)
    raise ValueError(f"baseSupportDofFixes requires upDir Y or Z in thrD; got {self.upDir}")

  def _baseVerticalRotationDof(self) -> int:
    if self.upDir == DirType.Z:
      return 6
    if self.upDir == DirType.Y:
      return 5
    raise ValueError(f"baseSupportDofFixes requires upDir Y or Z in thrD; got {self.upDir}")

  def max_drift_from_recorders(
    self,
    tags: Sequence[int] | None = None,
    *,
    time_tags: set[int] | None = None,
  ) -> float:
    """Return peak absolute drift across all columns of the selected drift recorder tags."""
    active_tags = list(tags) if tags is not None else list(self.edp_drift_rec_tags)
    t_set = time_tags if time_tags is not None else {int(x) for x in self.time_drift_rec_tags}
    peak = 0.0
    for tag in active_tags:
      t = int(tag)
      start_col = 2 if t in t_set else 1
      n_cols = max(1, int(self.drift_rec_cols.get(t, 1)))
      for col in range(start_col, start_col + n_cols):
        try:
          val = float(self.recorderValue(t, col, 0))
        except Exception:
          try:
            val = float(self.recorderValue(t, col))
          except Exception:
            continue
        if math.isnan(val) or math.isinf(val):
          return abs(val)
        abs_v = abs(val)
        if abs_v > peak:
          peak = abs_v
    return peak
