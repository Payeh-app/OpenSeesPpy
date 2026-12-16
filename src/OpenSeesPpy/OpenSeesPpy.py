# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/OpenSeesPpy.py.md
from __future__ import annotations
import json
from contextlib import contextmanager
from typing import Any, Callable, Generator
from ._binary import import_ops

oph = import_ops()
Model = oph.Model

from .common import DirType, OpenSeesCommon, UnitsItem


class OpenSeesMessageTracker:
  """Container tracking captured OpenSees JSON diagnostic messages."""

  def __init__(self) -> None:
    self.messages: list[dict[str, Any]] = []

  @property
  def errors(self) -> list[dict[str, Any]]:
    return [m for m in self.messages if m.get("level") == "error"]

  @property
  def warnings(self) -> list[dict[str, Any]]:
    return [m for m in self.messages if m.get("level") == "warning"]

  @property
  def infos(self) -> list[dict[str, Any]]:
    return [m for m in self.messages if m.get("level") == "info"]

  @property
  def has_errors(self) -> bool:
    return any(m.get("level") == "error" for m in self.messages)

  @property
  def has_warnings(self) -> bool:
    return any(m.get("level") == "warning" for m in self.messages)

  @property
  def last_error(self) -> dict[str, Any] | None:
    errs = self.errors
    return errs[-1] if errs else None

  @property
  def last_message(self) -> dict[str, Any] | None:
    return self.messages[-1] if self.messages else None


class OpenSeesPpy(OpenSeesCommon):
  Model = oph.Model
  log_import_line = "from OpenSeesPpy import DirType, OpenSeesPpy as oph"
  log_alias = "oph"

  @staticmethod
  def units(unit: UnitsItem) -> None:
    """
    Set the units for the model.
    currently only used in drawing model's geometry in the app (https://app.OpenSeesHouse.com)
    """
    OpenSeesPpy.logLine("units", unit)
    return

  @staticmethod
  def upDir(dir: DirType):
    OpenSeesPpy.logLine("upDir", dir)

  @staticmethod
  def model(type = 'Basic', ndmSwch = '-ndm', numDim:int = 2, ndfSwch = '-ndf', numDf:int = -1):
    if numDf == -1:
      dict = {
        1:1, 2:3, 3:6
      }
      numDf = dict[numDim]
    OpenSeesPpy.logLine("model", [type, ndmSwch, numDim, ndfSwch, numDf])
    return oph.model(type, ndmSwch, numDim, ndfSwch, numDf)

  @staticmethod
  def node(tag:int, *args):
    OpenSeesPpy.logLine("node", [tag, *args])
    return oph.node(tag, *args)

  @staticmethod
  def mass(nodeTag:int, *mass:float):
    args = [nodeTag, *mass]
    OpenSeesPpy.logLine("mass", args)
    return oph.mass(*args)

  @staticmethod
  def uniaxialMaterial(type:str, tag:int, *params:list[str]):
    OpenSeesPpy.logLine("uniaxialMaterial", [type, tag, *params])
    return oph.uniaxialMaterial(type, tag, *params)

  @staticmethod
  def nDMaterial(type:str, tag:int, *params:list[str]):
    OpenSeesPpy.logLine("nDMaterial", [type, tag, *params])
    return oph.nDMaterial(type, tag, *params)

  @staticmethod
  def section(type:str, tag:int, *params:list[str]):
    hasBlock = False
    if type == 'fiber' or type == 'Fiber'or type == 'FiberThermal':
      hasBlock = True
    OpenSeesPpy.logLine("section", [type, tag, *params], hasBlock, False)
    return oph.section(type, tag, *params)

  @staticmethod
  def patch(type:str, *params:list[str]):
    OpenSeesPpy.logLine("patch", [type, *params], False, True)
    return oph.patch(type, *params)

  @staticmethod
  def layer(type:str, *params:list[str]):
    OpenSeesPpy.logLine("layer", [type, *params], False, True)
    return oph.layer(type, *params)

  @staticmethod
  def fiber(type:str, *params:list[str]):
    OpenSeesPpy.logLine("fiber", [type, *params], False, True)
    return oph.fiber(type, *params)

  @staticmethod
  def geomTransf(type:str, tag:int, *args:list[str]):
    OpenSeesPpy.logLine("geomTransf", [type, tag, *args])
    return oph.geomTransf(type, tag, *args)

  @staticmethod
  def element(type:str, tag:int, *args:list[str]):
    OpenSeesPpy.logLine("element", [type, tag, *args])
    return oph.element(type, tag, *args)

  @staticmethod
  def beamIntegration(type:str, tag:int, *args:list[str]):
    OpenSeesPpy.logLine("beamIntegration", [type, tag, *args])
    return oph.beamIntegration(type, tag, *args)

  @staticmethod
  def region(tag:int, *args:list[str]):
    OpenSeesPpy.logLine("region", [tag, *args])
    return oph.region(tag, *args)

  @staticmethod
  def rayleigh(*args:list[str]):
    OpenSeesPpy.logLine("rayleigh", args)
    return oph.rayleigh(*args)

  @staticmethod
  def fix(nodeTag:int, *args:list[int]):
    OpenSeesPpy.logLine("fix", [nodeTag, *args])
    return oph.fix(nodeTag, *args)

  @staticmethod
  def fixX(crd:float, *args:list[int]):
    OpenSeesPpy.logLine("fixX", [crd, *args])
    return oph.fixX(crd, *args)

  @staticmethod
  def fixY(crd:float, *args:list[int]):
    OpenSeesPpy.logLine("fixY", [crd, *args])
    return oph.fixY(crd, *args)

  @staticmethod
  def fixZ(crd:float, *args:list[int]):
    OpenSeesPpy.logLine("fixZ", [crd, *args])
    return oph.fixZ(crd, *args)

  @staticmethod
  def frictionModel(type:str, tag:int, *args:list[str]):
    OpenSeesPpy.logLine("frictionModel", [type, tag, *args])
    return oph.frictionModel(type, tag, *args)

  @staticmethod
  def equalDOF(masterNode:int, slaveNode:int, *dofs:list[int]):
    OpenSeesPpy.logLine("equalDOF", [masterNode, slaveNode, *dofs])
    return oph.equalDOF(masterNode, slaveNode, *dofs)

  @staticmethod
  def rigidDiaphragm(direction:int, masterNodeTag:int, *slaveNodeTags:list[int]):
    OpenSeesPpy.logLine("rigidDiaphragm", [direction, masterNodeTag, *slaveNodeTags])
    return oph.rigidDiaphragm(direction, masterNodeTag, *slaveNodeTags)

  @staticmethod
  def rigidLink(type:str, masterNode:int, slaveNode:int):
    OpenSeesPpy.logLine("rigidLink", [type, masterNode, slaveNode])
    return oph.rigidLink(type, masterNode, slaveNode)

  @staticmethod
  def timeSeries(type:str, tag:int, *args:list[str]):
    OpenSeesPpy.logLine("timeSeries", [type, tag, *args])
    return oph.timeSeries(type, tag, *args)

  @staticmethod
  def pattern(type:str, tag:int, *args:list[str]):
    hasBlock = False
    if type == 'Plain':
      hasBlock = True
    OpenSeesPpy.logLine("pattern", [type, tag, *args], hasBlock, False)
    return oph.pattern(type, tag, *args)

  @staticmethod
  def load(nodeTag:int, *args:list[str]):
    OpenSeesPpy.logLine("load", [nodeTag, *args], False, True)
    return oph.load(nodeTag, *args)

  @staticmethod
  def sp(nodeTag:int, *args:list[float]):
    OpenSeesPpy.logLine("sp", [nodeTag, *args], False, True)
    return oph.sp(nodeTag, *args)

  @staticmethod
  def eleLoad(tag:int, *args:list[str]):
    OpenSeesPpy.logLine("eleLoad", [tag, *args], False, True)
    return oph.eleLoad(tag, *args)

  @staticmethod
  def groundMotion(tag:int, *args:list[str]):
    OpenSeesPpy.logLine("groundMotion", [tag, *args])
    return oph.groundMotion(tag, *args)

  @staticmethod
  def imposedMotion(*args:list[str]):
    OpenSeesPpy.logLine("imposedMotion", args)
    return oph.imposedMotion(*args)

  @staticmethod
  def recorder(type:str, *args:list[str]):
    if type == "display":
      return None
    OpenSeesPpy.logLine("recorder", [type, *args])
    return oph.recorder(type, *args)

  @staticmethod
  def record(tag:int=-1):
    if tag != -1:
      OpenSeesPpy.logLine("recordSingle", tag)
      return oph.recordSingle(tag)
    OpenSeesPpy.logLine("record")
    return oph.record()

  @staticmethod
  def getNodeTags():
    OpenSeesPpy.logLine("getNodeTags")
    return oph.getNodeTags()

  @staticmethod
  def eleNodes(eleTag: int):
    OpenSeesPpy.logLine("eleNodes", eleTag)
    return oph.eleNodes(eleTag)

  @staticmethod
  def getEleTags():
    OpenSeesPpy.logLine("getEleTags")
    return oph.getEleTags()

  @staticmethod
  def eleNodes(tag:int):
    OpenSeesPpy.logLine("eleNodes", tag)
    return oph.eleNodes(tag)

  @staticmethod
  def nodeDisp(tag:int, dof:int = -1) -> list[float]:
    if dof == -1:
      OpenSeesPpy.logLine("nodeDisp", tag)
      return oph.nodeDisp(tag)
    OpenSeesPpy.logLine("nodeDisp", [tag, dof])
    return oph.nodeDisp(tag, dof)

  @staticmethod
  def flushRecorders():
    OpenSeesPpy.logLine("flushRecorders")
    return oph.flushRecorders()

  @staticmethod
  def numberer(type: str):
    # OpenSeesPpy.logLine("numberer", type)
    oph.numberer(type)

  @staticmethod
  def wipeAnalysis():
    # OpenSeesPpy.logLine("wipeAnalysis")
    oph.wipeAnalysis()

  @staticmethod
  def constraints(type: str):
    # OpenSeesPpy.logLine("constraints", type)
    oph.constraints(type)

  @staticmethod
  def system(*args:list[str]):
    # OpenSeesPpy.logLine("system", args)
    oph.system(*args)

  @staticmethod
  def test(type: str, *args:list[str]):
    # OpenSeesPpy.logLine("test", [type, *args])
    oph.test(type, *args)

  @staticmethod
  def algorithm(type: str, *args:list[str]):
    # OpenSeesPpy.logLine("algorithm", [type, *args])
    oph.algorithm(type, *args)

  @staticmethod
  def integrator(type: str, *args:list[str]):
    # OpenSeesPpy.logLine("integrator", [type, *args])
    oph.integrator(type, *args)

  @staticmethod
  def analysis(type: str):
    # OpenSeesPpy.logLine("analysis", type)
    oph.analysis(type)

  @staticmethod
  def loadConst(*args:list[str]):
    OpenSeesPpy.logLine("loadConst", args)
    oph.loadConst(*args)

  @staticmethod
  def analyze(numSteps:int, *args:list[str]):
    # OpenSeesPpy.logLine("analyze", [numSteps, *args])
    return oph.analyze(numSteps, *args)

  @staticmethod
  def eigen(numModes:int, *args:list[str]) ->list[float]:
    OpenSeesPpy.logLine("eigen", [numModes, *args])
    return oph.eigen(numModes, *args)

  @staticmethod
  def nodeCoord(tag:int, ind:int = -1):
    # OpenSeesPpy.logLine(f"nodeCoord {tag}")
    if ind == -1:
      return oph.nodeCoord(tag)
    return oph.nodeCoord(tag, ind)

  @staticmethod
  def recorderValue(recorderTag:int, *args:list[str]):
    # OpenSeesPpy.logLine(f"recorderValue {recorderTag} {' '.join(map(str, args))}")
    return oph.recorderValue(recorderTag, *args)

  @staticmethod
  def getRecorderTags(drift_only: bool = False) -> list[int]:
    tags = oph.getRecorderTags("-drift") if drift_only else oph.getRecorderTags()
    return [int(t) for t in tags]

  @staticmethod
  def getNodeTags() -> list[int]:
    return [int(t) for t in oph.getNodeTags()]

  @staticmethod
  def getNDM() -> int:
    val = oph.getNDM()
    return int(val[0]) if isinstance(val, (list, tuple)) and val else int(val or 0)

  @staticmethod
  def getNDF() -> int:
    val = oph.getNDF()
    return int(val[0]) if isinstance(val, (list, tuple)) and val else int(val or 0)

  @staticmethod
  def getTime():
    # OpenSeesPpy.logLine("getTime")
    return oph.getTime()

  @staticmethod
  def remove(*params:list[str]):
    OpenSeesPpy.logLine("remove", params)
    return oph.remove(*params)

  @staticmethod
  def wipe():
    OpenSeesPpy.logLine("wipe")
    oph.wipe()

  @staticmethod
  def reset():
    OpenSeesPpy.logLine("reset")
    oph.reset()

  @staticmethod
  def vup(*params):
    OpenSeesPpy.logLine("vup", params)
    oph.vup(*params)

  @staticmethod
  def prp(*params):
    OpenSeesPpy.logLine("prp", params)
    oph.prp(*params)

  @staticmethod
  def display(*params):
    OpenSeesPpy.logLine("display", params)
    oph.display(*params)

  @staticmethod
  def database(*params):
    OpenSeesPpy.logLine("database", params)
    oph.database(*params)

  @staticmethod
  def save(*params):
    OpenSeesPpy.logLine("save", params)
    oph.save(*params)

  @staticmethod
  def restore(*params):
    OpenSeesPpy.logLine("restore", params)
    oph.restore(*params)

  @staticmethod
  def modalProperties(*args:list[str]):
    OpenSeesPpy.logLine("modalProperties", args)
    return oph.modalProperties(*args)
  
  @staticmethod
  def setMaxOpenFiles(maxFiles: int):
    OpenSeesPpy.logLine("setMaxOpenFiles", maxFiles)
    oph.setMaxOpenFiles(maxFiles)

  @staticmethod
  def getMessages(clear: bool = True) -> list[str]:
    """Retrieve raw JSON messages recorded in OpenSees MessageHandler."""
    return oph.getMessages(clear)

  @staticmethod
  def getParsedMessages(clear: bool = True) -> list[dict[str, Any]]:
    """Retrieve parsed JSON message dictionaries recorded in OpenSees MessageHandler."""
    raw = oph.getMessages(clear)
    parsed: list[dict[str, Any]] = []
    for item in raw:
      try:
        parsed.append(json.loads(item))
      except Exception:
        parsed.append({"level": "info", "message": item, "caller": "", "tip": ""})
    return parsed

  @staticmethod
  def clearMessages() -> None:
    """Clear message buffer in OpenSees MessageHandler."""
    oph.clearMessages()

  @staticmethod
  def numMessages() -> int:
    """Query count of messages stored in OpenSees MessageHandler queue."""
    return oph.numMessages()

  @staticmethod
  def setMessageCallback(callback: Callable[[str], None]) -> None:
    """Set real-time Python callback receiving JSON messages from OpenSees."""
    oph.setMessageCallback(callback)

  @staticmethod
  def clearMessageCallback() -> None:
    """Clear real-time Python callback."""
    oph.clearMessageCallback()

  @staticmethod
  def sendMessage(level: str, message: str, caller: str = "", tip: str = "") -> None:
    """Emit a diagnostic message directly into OpenSees MessageHandler."""
    oph.sendMessage(level, message, caller, tip)

  @staticmethod
  def getLastError(clear: bool = False) -> dict[str, Any] | None:
    """Return the most recent error message dictionary, or None."""
    msgs = OpenSeesPpy.getParsedMessages(clear=clear)
    errors = [m for m in msgs if m.get("level") == "error"]
    return errors[-1] if errors else None

  @staticmethod
  def getLastMessage(clear: bool = False) -> dict[str, Any] | None:
    """Return the most recent message dictionary, or None."""
    msgs = OpenSeesPpy.getParsedMessages(clear=clear)
    return msgs[-1] if msgs else None

  @staticmethod
  @contextmanager
  def catchMessages(clear_on_start: bool = True) -> Generator[OpenSeesMessageTracker, None, None]:
    """Catch all OpenSees messages during the block and return them in tracker."""
    if clear_on_start:
      oph.clearMessages()
    tracker = OpenSeesMessageTracker()

    def _on_msg(raw_json: str) -> None:
      try:
        data = json.loads(raw_json)
      except Exception:
        data = {"level": "info", "message": raw_json, "caller": "", "tip": ""}
      tracker.messages.append(data)

    try:
      oph.setMessageCallback(_on_msg)
      yield tracker
    finally:
      oph.clearMessageCallback()
      remaining = OpenSeesPpy.getParsedMessages(clear=True)
      for m in remaining:
        if m not in tracker.messages:
          tracker.messages.append(m)
