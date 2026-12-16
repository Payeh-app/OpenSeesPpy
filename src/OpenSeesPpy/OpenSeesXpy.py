# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/OpenSeesXpy.py.md
from __future__ import annotations

from typing import Any

from .common import DirType, LogType, OpenSeesCommon, UnitsItem
from .commands.beam_integration_commands import _BeamIntegrationCommands
from .commands.geom_transf_commands import _GeomTransfCommands
from .commands.element_commands import _ElementCommands
from .commands.block_commands import _BlockCommands
from .commands.friction_model_commands import _FrictionModelCommands
from .commands.load_commands import _LoadCommands
from .commands.pattern_commands import _PatternCommands
from .commands.recorder_commands import _RecorderCommands
from .commands.section_commands import _SectionCommands
from .commands.time_series_commands import _TimeSeriesCommands
from .commands.nd_material_commands import _NDMaterialCommands
from .commands.uniaxial_extension_commands import _UniaxialMaterialExtensionCommands
from .commands.uniaxial_material_commands import _UniaxialMaterialCommands


class _UniaxialMaterialCommandsFull(_UniaxialMaterialExtensionCommands, _UniaxialMaterialCommands):
  """Generated catalog commands plus OpenSeesPpy extensions (extension wins on name clash)."""


from ._binary import import_ops

ops = import_ops()
Model = ops.Model


class OpenSeesXpy(OpenSeesCommon):
  Model = ops.Model
  """
  Typed OpenSees wrapper.
  This class is the source of truth for command shapes/options and executes through `ops`.
  """

  log_import_line = "from OpenSeesPpy import DirType, OpenSeesPpy as opp"
  log_alias = "opp"

  uniaxialMaterial: _UniaxialMaterialCommandsFull
  nDMaterial: _NDMaterialCommands
  section: _SectionCommands
  beamIntegration: _BeamIntegrationCommands
  geomTransf: _GeomTransfCommands
  element: _ElementCommands
  timeSeries: _TimeSeriesCommands
  pattern: _PatternCommands
  load: _LoadCommands
  recorder: _RecorderCommands
  frictionModel: _FrictionModelCommands
  block: _BlockCommands

  @classmethod
  def units(cls, unit: UnitsItem) -> None:
    cls.logLine("units", unit)

  @classmethod
  def upDir(cls, dir: DirType) -> None:
    cls.logLine("upDir", dir)

  @classmethod
  def model(
    cls,
    numDim: int = 2,
    numDf: int = 3,
  ) -> Any:
    type: str = "Basic"
    ndmSwch: str = "-ndm"
    ndfSwch: str = "-ndf"
    cls.logLine("model", [type, ndmSwch, numDim, ndfSwch, numDf])
    return ops.model(type, ndmSwch, numDim, ndfSwch, numDf)

  @classmethod
  def node(cls, tag: int, *args: list[str]) -> Any:
    cls.logLine("node", [tag, *args])
    return ops.node(tag, *args)

  @classmethod
  def mass(cls, nodeTag: int, *mass: float) -> Any:
    args = [nodeTag, *mass]
    cls.logLine("mass", args)
    return ops.mass(*args)

  @classmethod
  def _uniaxial_material_raw(cls, type: str, tag: int, *params: list[str]) -> Any:
    cls.logLine("uniaxialMaterial", [type, tag, *params])
    return ops.uniaxialMaterial(type, tag, *params)

  @classmethod
  def _nd_material_raw(cls, type: str, tag: int, *params: list[str]) -> Any:
    cls.logLine("nDMaterial", [type, tag, *params])
    return ops.nDMaterial(type, tag, *params)

  @classmethod
  def _section_raw(cls, type: str, tag: int, *params: list[str]) -> Any:
    hasBlock = type in {"fiber", "Fiber", "FiberThermal"}
    cls.logLine("section", [type, tag, *params], hasBlock, False)
    return ops.section(type, tag, *params)

  @classmethod
  def patch(cls, type: str, *params: Any) -> Any:
    cls.logLine("patch", [type, *params], False, True)
    return ops.patch(type, *params)

  @classmethod
  def layer(cls, type: str, *params: Any) -> Any:
    cls.logLine("layer", [type, *params], False, True)
    return ops.layer(type, *params)

  @classmethod
  def fiber(cls, *args: Any) -> Any:
    cls.logLine("fiber", [*args], False, True)
    return ops.fiber(*args)

  @classmethod
  def _geom_transf_raw(cls, type: str, tag: int, *args: list[str]) -> Any:
    cls.logLine("geomTransf", [type, tag, *args])
    return ops.geomTransf(type, tag, *args)

  @classmethod
  def _element_raw(cls, type: str, tag: int, *args: list[str]) -> Any:
    cls.logLine("element", [type, tag, *args])
    return ops.element(type, tag, *args)

  @classmethod
  def _beam_integration_raw(cls, type: str, tag: int, *args: list[str]) -> Any:
    cls.logLine("beamIntegration", [type, tag, *args])
    return ops.beamIntegration(type, tag, *args)

  @classmethod
  def fix(cls, nodeTag: int, *args: list[int]) -> Any:
    cls.logLine("fix", [nodeTag, *args])
    return ops.fix(nodeTag, *args)

  @classmethod
  def fixX(cls, crd: float, *args: list[int]) -> Any:
    cls.logLine("fixX", [crd, *args])
    return ops.fixX(crd, *args)

  @classmethod
  def fixY(cls, crd: float, *args: list[int]) -> Any:
    cls.logLine("fixY", [crd, *args])
    return ops.fixY(crd, *args)

  @classmethod
  def fixZ(cls, crd: float, *args: list[int]) -> Any:
    cls.logLine("fixZ", [crd, *args])
    return ops.fixZ(crd, *args)

  @classmethod
  def _friction_model_raw(cls, type: str, tag: int, *args: list[str]) -> Any:
    cls.logLine("frictionModel", [type, tag, *args])
    return ops.frictionModel(type, tag, *args)

  @classmethod
  def equalDOF(cls, masterNode: int, slaveNode: int, *dofs: list[int]) -> Any:
    cls.logLine("equalDOF", [masterNode, slaveNode, *dofs])
    return ops.equalDOF(masterNode, slaveNode, *dofs)

  @classmethod
  def rigidDiaphragm(cls, direction: int, masterNodeTag: int, *slaveNodeTags: list[int]) -> Any:
    cls.logLine("rigidDiaphragm", [direction, masterNodeTag, *slaveNodeTags])
    return ops.rigidDiaphragm(direction, masterNodeTag, *slaveNodeTags)

  @classmethod
  def rigidLink(cls, type: str, masterNode: int, slaveNode: int) -> Any:
    cls.logLine("rigidLink", [type, masterNode, slaveNode])
    return ops.rigidLink(type, masterNode, slaveNode)

  @classmethod
  def _timeSeries_raw(cls, type: str, tag: int, *args: list[str]) -> Any:
    cls.logLine("timeSeries", [type, tag, *args])
    return ops.timeSeries(type, tag, *args)

  @classmethod
  def _pattern_raw(cls, type: str, tag: int, *args: list[str]) -> Any:
    hasBlock = type == "Plain"
    cls.logLine("pattern", [type, tag, *args], hasBlock, False)
    return ops.pattern(type, tag, *args)

  @classmethod
  def _load_raw(cls, nodeTag: int, *args: list[str]) -> Any:
    cls.logLine("load", [nodeTag, *args], False, True)
    return ops.load(nodeTag, *args)

  @classmethod
  def sp(cls, nodeTag: int, *args: list[str]) -> Any:
    cls.logLine("sp", [nodeTag, *args], False, True)
    return ops.sp(nodeTag, *args)

  @classmethod
  def eleLoad(cls, *args: list[str]) -> Any:
    cls.logLine("eleLoad", args, False, True)
    return ops.eleLoad(*args)

  @classmethod
  def block2D(cls, *args: list[str]) -> Any:
    cls.logLine("block2D", args)
    return ops.block2D(*args)

  @classmethod
  def block3D(cls, *args: list[str]) -> Any:
    cls.logLine("block3D", args)
    return ops.block3D(*args)

  @classmethod
  def groundMotion(cls, tag: int, *args: list[str]) -> Any:
    cls.logLine("groundMotion", [tag, *args])
    return ops.groundMotion(tag, *args)

  @classmethod
  def imposedMotion(cls, *args: list[str]) -> Any:
    cls.logLine("imposedMotion", args)
    return ops.imposedMotion(*args)

  @classmethod
  def region(cls, tag: int, *args: list[str]) -> Any:
    cls.logLine("region", [tag, *args])
    return ops.region(tag, *args)

  @classmethod
  def rayleigh(cls, *args: list[str]) -> Any:
    cls.logLine("rayleigh", args)
    return ops.rayleigh(*args)

  @classmethod
  def _recorder_raw(cls, type: str, *args: list[str]) -> Any:
    if type == "display":
      return None
    cls.logLine("recorder", [type, *args])
    return ops.recorder(type, *args)

  @classmethod
  def record(cls, tag: int = -1) -> Any:
    if tag != -1:
      cls.logLine("recordSingle", tag)
      return ops.recordSingle(tag)
    cls.logLine("record")
    return ops.record()

  @classmethod
  def flushRecorders(cls) -> Any:
    cls.logLine("flushRecorders")
    return ops.flushRecorders()

  @classmethod
  def numberer(cls, type: str) -> None:
    # cls.logLine("numberer", type)
    ops.numberer(type)

  @classmethod
  def wipeAnalysis(cls) -> None:
    # cls.logLine("wipeAnalysis")
    ops.wipeAnalysis()

  @classmethod
  def constraints(cls, type: str) -> None:
    # cls.logLine("constraints", type)
    ops.constraints(type)

  @classmethod
  def system(cls, *args: list[str]) -> None:
    # cls.logLine("system", args)
    ops.system(*args)

  @classmethod
  def test(cls, type: str, *args: list[str]) -> None:
    # cls.logLine("test", [type, *args])
    ops.test(type, *args)

  @classmethod
  def algorithm(cls, type: str, *args: list[str]) -> None:
    # cls.logLine("algorithm", [type, *args])
    ops.algorithm(type, *args)

  @classmethod
  def integrator(cls, type: str, *args: list[str]) -> None:
    # cls.logLine("integrator", [type, *args])
    ops.integrator(type, *args)

  @classmethod
  def analysis(cls, type: str) -> None:
    # cls.logLine("analysis", type)
    ops.analysis(type)

  @classmethod
  def loadConst(cls, *args: list[str]) -> None:
    cls.logLine("loadConst", args)
    ops.loadConst(*args)

  @classmethod
  def analyze(cls, numSteps: int, *args: list[str]) -> Any:
    # cls.logLine("analyze", [numSteps, *args])
    return ops.analyze(numSteps, *args)

  @classmethod
  def eigen(cls, numModes: int, *args: list[str]) -> list[float]:
    cls.logLine("eigen", [numModes, *args])
    return ops.eigen(numModes, *args)

  @classmethod
  def nodeEigenvector(cls, tag: int, mode: int) -> list[float]:
    return [float(v) for v in ops.nodeEigenvector(tag, mode)]

  @classmethod
  def modalProperties(cls, *args: str) -> dict[str, Any]:
    modal_args = args if args else ("-return",)
    return dict(ops.modalProperties(*modal_args))

  # Query category (kept flat as requested, e.g. opx.recorderValue()).
  @classmethod
  def recorderValue(cls, recorderTag: int, *args: list[str]) -> Any:
    return ops.recorderValue(recorderTag, *args)

  @classmethod
  def eleResponse(cls, eleTag: int, *args: Any) -> Any:
    return ops.eleResponse(eleTag, *args)

  @classmethod
  def nodeCoord(cls, tag: int, ind: int = -1) -> Any:
    if ind == -1:
      return ops.nodeCoord(tag)
    return ops.nodeCoord(tag, ind)

  @classmethod
  def nodeDisp(cls, tag: int, dof: int = -1) -> Any:
    if dof == -1:
      return ops.nodeDisp(tag)
    return ops.nodeDisp(tag, dof)

  @classmethod
  def getNodeTags(cls) -> list[int]:
    return [int(t) for t in ops.getNodeTags()]

  @classmethod
  def getRecorderTags(cls, drift_only: bool = False) -> list[int]:
    tags = ops.getRecorderTags("-drift") if drift_only else ops.getRecorderTags()
    return [int(t) for t in tags]

  @classmethod
  def getNDM(cls) -> int:
    val = ops.getNDM()
    return int(val[0]) if isinstance(val, (list, tuple)) and val else int(val or 0)

  @classmethod
  def getNDF(cls) -> int:
    val = ops.getNDF()
    return int(val[0]) if isinstance(val, (list, tuple)) and val else int(val or 0)

  @classmethod
  def getTime(cls) -> Any:
    return ops.getTime()

  @classmethod
  def remove(cls, objName: str, objTag: int = -1, objArg: int = -1) -> Any:
    args: list[Any] = [objName]
    if objTag != -1:
      args.append(objTag)
      if objArg != -1:
        args.append(objArg)
    cls.logLine("remove", args)
    return ops.remove(*args)

  @classmethod
  def wipe(cls) -> None:
    cls.logLine("wipe")
    ops.wipe()

  @classmethod
  def reset(cls) -> None:
    cls.logLine("reset")
    ops.reset()

  @classmethod
  def vup(cls, *params: list[str]) -> None:
    cls.logLine("vup", params)
    ops.vup(*params)

  @classmethod
  def prp(cls, *params: list[str]) -> None:
    cls.logLine("prp", params)
    ops.prp(*params)

  @classmethod
  def display(cls, *params: list[str]) -> None:
    cls.logLine("display", params)
    ops.display(*params)

  @classmethod
  def database(cls, *params: list[str]) -> None:
    cls.logLine("database", params)
    ops.database(*params)

  @classmethod
  def save(cls, *params: list[str]) -> None:
    cls.logLine("save", params)
    ops.save(*params)

  @classmethod
  def restore(cls, *params: list[str]) -> None:
    cls.logLine("restore", params)
    ops.restore(*params)


OpenSeesXpy.uniaxialMaterial = _UniaxialMaterialCommandsFull(OpenSeesXpy)
OpenSeesXpy.nDMaterial = _NDMaterialCommands(OpenSeesXpy)
OpenSeesXpy.section = _SectionCommands(OpenSeesXpy)
OpenSeesXpy.beamIntegration = _BeamIntegrationCommands(OpenSeesXpy)
OpenSeesXpy.geomTransf = _GeomTransfCommands(OpenSeesXpy)
OpenSeesXpy.element = _ElementCommands(OpenSeesXpy)
OpenSeesXpy.timeSeries = _TimeSeriesCommands(OpenSeesXpy)
OpenSeesXpy.pattern = _PatternCommands(OpenSeesXpy)
OpenSeesXpy.load = _LoadCommands(OpenSeesXpy)
OpenSeesXpy.recorder = _RecorderCommands(OpenSeesXpy)
OpenSeesXpy.frictionModel = _FrictionModelCommands(OpenSeesXpy)
OpenSeesXpy.block = _BlockCommands(OpenSeesXpy)
