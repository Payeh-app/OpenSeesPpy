# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/base.py.md
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar, Generic, TypeVar

from .meshLoc import MeshLoc

if TYPE_CHECKING:
  from .feModel import FeModel
  from .geo import GeoObject


@dataclass(frozen=True, slots=True)
class FemUsage:
  id: str = ""
  mesh_type: MeshLoc | None = None

  def toStr(self) -> str:
    return self.id

  @property
  def name(self) -> str:
    return self.id


@dataclass(frozen=True, slots=True)
class MatUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class SecUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class IntegUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class TransfUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class EleUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class NodeUsage(FemUsage):
  """FE node identity: geo joint or member usage string + ``MeshLoc``."""

  def __init__(self, geo_id: str, mesh_type: MeshLoc = MeshLoc.Central) -> None:
    suffix = f",{mesh_type.name}"
    if geo_id.endswith(suffix):
      usage_id = geo_id
    elif mesh_type == MeshLoc.Central and geo_id.endswith(",Central"):
      usage_id = geo_id
    else:
      usage_id = f"{geo_id}{suffix}"
    object.__setattr__(self, "id", usage_id)
    object.__setattr__(self, "mesh_type", mesh_type)


@dataclass(frozen=True, slots=True)
class TimeseriesUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class PatternUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class LoadUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class RecorderUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class CnstrntUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class MassUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class RegionUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class FrctnModlUsage(FemUsage):
  pass


@dataclass(frozen=True, slots=True)
class BlockUsage(FemUsage):
  pass


U_usage = TypeVar("U_usage", bound=FemUsage)


class ModelConfig(ABC):
  """Marker base for application Layer-1 input parameters passed into geo mesh.

  ``GeoObject.meshSelf`` and ``Response.meshSelf`` take
  ``(fe: FeModel, config: ModelConfig | None)``. OpenSeesPpy defines only this
  empty ABC so opx stays independent of any host application's YAML schema.

  Concrete subclasses are built once from Layer-1 input (e.g. aes
  ``InputConfig`` from ``params.yaml`` and shared ``base.yaml``) and carry
  typed fields used during meshing: model-wide options (dimension, units,
  up-direction), member/integration settings, material tables, grid
  assignments, gravity/load-case data, and response/recorder options. Geo
  mesh code in the host app narrows ``config`` to that subclass where a
  specific field is required.

  Pass ``None`` only when a mesh hook does not consult input parameters.
  """


class OpsObject(ABC):
  @abstractmethod
  def create(self) -> int:
    ...


class FemObject(OpsObject, Generic[U_usage]):
  activeModel: ClassVar[FeModel | None] = None

  usage: U_usage

  def __init__(self, usage: U_usage, geoSource: GeoObject) -> None:
    self.usage = usage
    self.geoSource = geoSource
    self.tag = 0
    geoSource.linkFem(self)

  @classmethod
  @abstractmethod
  def className(cls) -> str:
    ...

  @abstractmethod
  def create(self) -> int:
    ...
