# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/recorders.py.md
# Hand-maintained typed opx recorders — see OpenSeesPpySrc/docs/command_layers.md
from __future__ import annotations

from typing import Any, Literal, Sequence

from ..OpenSeesXpy import OpenSeesXpy
from .base import FemObject, RecorderUsage
from .elements import Element
from .geo import GeoObject
from .nodes import Node

ProcessKind = Literal["sum", "max", "min", "maxAbs", "minAbs", "SRSS"]


class Recorder(FemObject[RecorderUsage]):
  def __init__(self, usage: RecorderUsage, geoSource: GeoObject, *, time: bool = False) -> None:
    self.time = time
    super().__init__(usage, geoSource)


def _normalize_node_response(resp: str) -> str:
  r = resp.lower()
  if r in ("acceleration", "accel"):
    return "accel"
  if r in ("displacement", "disp"):
    return "disp"
  if r in ("velocity", "vel"):
    return "vel"
  return resp


def _node_tags(nodes: Sequence[Node] | None) -> list[int] | None:
  if nodes is None:
    return None
  return [n.tag for n in nodes]


def _element_tags(elements: Sequence[Element] | None) -> list[int] | None:
  if elements is None:
    return None
  return [e.tag for e in elements]


def _dofs_list(dofs: Sequence[int] | None) -> list[int] | None:
  if dofs is None:
    return None
  return list(dofs)


class NodeRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    response: str,
    *,
    nodes: Sequence[Node] | None = None,
    dofs: Sequence[int] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | None = None,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.response = _normalize_node_response(response)
    self.nodes = list(nodes) if nodes is not None else None
    self.dofs = dofs
    self.file = file
    self.process = process

  @classmethod
  def className(cls) -> str:
    return "Node"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.Node(
      self.response,
      nodes=_node_tags(self.nodes),
      dofs=_dofs_list(self.dofs),
      file=self.file,
      time=self.time,
      process=self.process,
    ))
    return self.tag


class EnvelopeNodeRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    response: str,
    *,
    nodes: Sequence[Node] | None = None,
    dofs: Sequence[int] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | None = None,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.response = _normalize_node_response(response)
    self.nodes = list(nodes) if nodes is not None else None
    self.dofs = dofs
    self.file = file
    self.process = process

  @classmethod
  def className(cls) -> str:
    return "EnvelopeNode"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.EnvelopeNode(
      self.response,
      nodes=_node_tags(self.nodes),
      dofs=_dofs_list(self.dofs),
      file=self.file,
      time=self.time,
      process=self.process,
    ))
    return self.tag


class ResidNodeRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    response: str,
    *,
    nodes: Sequence[Node] | None = None,
    dofs: Sequence[int] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | None = None,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.response = _normalize_node_response(response)
    self.nodes = list(nodes) if nodes is not None else None
    self.dofs = dofs
    self.file = file
    self.process = process

  @classmethod
  def className(cls) -> str:
    return "ResidNode"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.ResidNode(
      self.response,
      nodes=_node_tags(self.nodes),
      dofs=_dofs_list(self.dofs),
      file=self.file,
      time=self.time,
      process=self.process,
    ))
    return self.tag


class ConditionalNodeRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    response: str,
    controlRecorder: Recorder,
    *,
    nodes: Sequence[Node] | None = None,
    dofs: Sequence[int] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | None = None,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.response = _normalize_node_response(response)
    self.controlRecorder = controlRecorder
    self.nodes = list(nodes) if nodes is not None else None
    self.dofs = dofs
    self.file = file
    self.process = process

  @classmethod
  def className(cls) -> str:
    return "ConditionalNode"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.ConditionalNode(
      self.response,
      self.controlRecorder.tag,
      nodes=_node_tags(self.nodes),
      dofs=_dofs_list(self.dofs),
      file=self.file,
      time=self.time,
      process=self.process,
    ))
    return self.tag


class ElementRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    response_args: Sequence[Any],
    *,
    elements: Sequence[Element] | None = None,
    dofs: Sequence[int] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | Sequence[str] | None = None,
    proc_grp_num: int | None = None,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.response_args = list(response_args)
    self.elements = list(elements) if elements is not None else None
    self.dofs = dofs
    self.file = file
    self.process = process
    self.proc_grp_num = proc_grp_num

  @classmethod
  def className(cls) -> str:
    return "Element"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.Element(
      self.response_args,
      elements=_element_tags(self.elements),
      dofs=_dofs_list(self.dofs),
      file=self.file,
      time=self.time,
      process=self.process,
      proc_grp_num=self.proc_grp_num,
    ))
    return self.tag


class EnvelopeElementRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    response_args: Sequence[Any],
    *,
    elements: Sequence[Element] | None = None,
    dofs: Sequence[int] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | Sequence[str] | None = None,
    proc_grp_num: int | None = None,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.response_args = list(response_args)
    self.elements = list(elements) if elements is not None else None
    self.dofs = dofs
    self.file = file
    self.process = process
    self.proc_grp_num = proc_grp_num

  @classmethod
  def className(cls) -> str:
    return "EnvelopeElement"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.EnvelopeElement(
      self.response_args,
      elements=_element_tags(self.elements),
      dofs=_dofs_list(self.dofs),
      file=self.file,
      time=self.time,
      process=self.process,
      proc_grp_num=self.proc_grp_num,
    ))
    return self.tag


class ResidElementRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    response_args: Sequence[Any],
    *,
    elements: Sequence[Element] | None = None,
    dofs: Sequence[int] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | None = None,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.response_args = list(response_args)
    self.elements = list(elements) if elements is not None else None
    self.dofs = dofs
    self.file = file
    self.process = process

  @classmethod
  def className(cls) -> str:
    return "ResidElement"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.ResidElement(
      self.response_args,
      elements=_element_tags(self.elements),
      dofs=_dofs_list(self.dofs),
      file=self.file,
      time=self.time,
      process=self.process,
    ))
    return self.tag


class ConditionalElementRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    response_args: Sequence[Any],
    controlRecorder: Recorder,
    *,
    elements: Sequence[Element] | None = None,
    dofs: Sequence[int] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | Sequence[str] | None = None,
    proc_grp_num: int | None = None,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.response_args = list(response_args)
    self.controlRecorder = controlRecorder
    self.elements = list(elements) if elements is not None else None
    self.dofs = dofs
    self.file = file
    self.process = process
    self.proc_grp_num = proc_grp_num

  @classmethod
  def className(cls) -> str:
    return "ConditionalElement"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.ConditionalElement(
      self.response_args,
      self.controlRecorder.tag,
      elements=_element_tags(self.elements),
      dofs=_dofs_list(self.dofs),
      file=self.file,
      time=self.time,
      process=self.process,
      proc_grp_num=self.proc_grp_num,
    ))
    return self.tag


class DriftRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    i_nodes: Sequence[Node],
    j_nodes: Sequence[Node],
    *,
    dof: int | Sequence[int] = 1,
    perp_dirn: int = 2,
    dirs: Sequence[str] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | Sequence[ProcessKind] | None = None,
    proc_grp_num: int | Sequence[int] | None = None,
    dofs_first: bool = False,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.i_nodes = list(i_nodes)
    self.j_nodes = list(j_nodes)
    self.dof = dof
    self.perp_dirn = perp_dirn
    self.dirs = list(dirs) if dirs is not None else None
    self.file = file
    self.process = process
    self.proc_grp_num = proc_grp_num
    self.dofs_first = dofs_first

  @classmethod
  def className(cls) -> str:
    return "Drift"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.Drift(
      _node_tags(self.i_nodes) or [],
      _node_tags(self.j_nodes) or [],
      dofs=self.dof,
      perp_dirn=self.perp_dirn,
      dirs=self.dirs,
      file=self.file,
      time=self.time,
      process=self.process,
      proc_grp_num=self.proc_grp_num,
      dofs_first=self.dofs_first,
    ))
    return self.tag


class EnvelopeDriftRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    i_nodes: Sequence[Node],
    j_nodes: Sequence[Node],
    *,
    dof: int | Sequence[int] = 1,
    perp_dirn: int = 2,
    dirs: Sequence[str] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | Sequence[ProcessKind] | None = None,
    proc_grp_num: int | Sequence[int] | None = None,
    dofs_first: bool = False,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.i_nodes = list(i_nodes)
    self.j_nodes = list(j_nodes)
    self.dof = dof
    self.perp_dirn = perp_dirn
    self.dirs = list(dirs) if dirs is not None else None
    self.file = file
    self.process = process
    self.proc_grp_num = proc_grp_num
    self.dofs_first = dofs_first

  @classmethod
  def className(cls) -> str:
    return "EnvelopeDrift"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.EnvelopeDrift(
      _node_tags(self.i_nodes) or [],
      _node_tags(self.j_nodes) or [],
      dofs=self.dof,
      perp_dirn=self.perp_dirn,
      dirs=self.dirs,
      file=self.file,
      time=self.time,
      process=self.process,
      proc_grp_num=self.proc_grp_num,
      dofs_first=self.dofs_first,
    ))
    return self.tag


class ResidDriftRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    i_nodes: Sequence[Node],
    j_nodes: Sequence[Node],
    *,
    dof: int | Sequence[int] = 1,
    perp_dirn: int = 2,
    dirs: Sequence[str] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | Sequence[ProcessKind] | None = None,
    proc_grp_num: int | Sequence[int] | None = None,
    dofs_first: bool = False,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.i_nodes = list(i_nodes)
    self.j_nodes = list(j_nodes)
    self.dof = dof
    self.perp_dirn = perp_dirn
    self.dirs = list(dirs) if dirs is not None else None
    self.file = file
    self.process = process
    self.proc_grp_num = proc_grp_num
    self.dofs_first = dofs_first

  @classmethod
  def className(cls) -> str:
    return "ResidDrift"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.ResidDrift(
      _node_tags(self.i_nodes) or [],
      _node_tags(self.j_nodes) or [],
      dofs=self.dof,
      perp_dirn=self.perp_dirn,
      dirs=self.dirs,
      file=self.file,
      time=self.time,
      process=self.process,
      proc_grp_num=self.proc_grp_num,
      dofs_first=self.dofs_first,
    ))
    return self.tag


class ConditionalDriftRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    i_nodes: Sequence[Node],
    j_nodes: Sequence[Node],
    controlRecorder: Recorder,
    *,
    dof: int | Sequence[int] = 1,
    perp_dirn: int = 2,
    dirs: Sequence[str] | None = None,
    file: str | None = None,
    time: bool = False,
    process: ProcessKind | Sequence[ProcessKind] | None = None,
    proc_grp_num: int | Sequence[int] | None = None,
    dofs_first: bool = False,
  ) -> None:
    super().__init__(usage, geoSource, time=time)
    self.i_nodes = list(i_nodes)
    self.j_nodes = list(j_nodes)
    self.controlRecorder = controlRecorder
    self.dof = dof
    self.perp_dirn = perp_dirn
    self.dirs = list(dirs) if dirs is not None else None
    self.file = file
    self.process = process
    self.proc_grp_num = proc_grp_num
    self.dofs_first = dofs_first

  @classmethod
  def className(cls) -> str:
    return "ConditionalDrift"

  def create(self) -> int:
    self.tag = int(OpenSeesXpy.recorder.ConditionalDrift(
      _node_tags(self.i_nodes) or [],
      _node_tags(self.j_nodes) or [],
      self.controlRecorder.tag,
      dofs=self.dof,
      perp_dirn=self.perp_dirn,
      dirs=self.dirs,
      file=self.file,
      time=self.time,
      process=self.process,
      proc_grp_num=self.proc_grp_num,
      dofs_first=self.dofs_first,
    ))
    return self.tag


class DisplayRecorder(Recorder):
  def __init__(
    self,
    usage: RecorderUsage,
    geoSource: GeoObject,
    *,
    title: str = "Frame",
    x_loc: int = 10,
    y_loc: int = 10,
    width: int = 500,
    height: int = 500,
    wipe: bool = True,
  ) -> None:
    super().__init__(usage, geoSource)
    self.title = title
    self.x_loc = x_loc
    self.y_loc = y_loc
    self.width = width
    self.height = height
    self.wipe = wipe

  @classmethod
  def className(cls) -> str:
    return "display"

  def create(self) -> int:
    OpenSeesXpy.recorder.Display(
      self.title,
      self.x_loc,
      self.y_loc,
      self.width,
      self.height,
      wipe=self.wipe,
    )
    return 0
