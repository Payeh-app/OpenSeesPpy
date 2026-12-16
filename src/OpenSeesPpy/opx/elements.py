# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/elements.py.md
from __future__ import annotations

from typing import Any, Sequence

from ..OpenSeesXpy import OpenSeesXpy
from .base import EleUsage, FemObject
from .geo import GeoObject
from .materials import Material
from .geomTransf import GeomTransf
from .beamIntegration import BeamIntegration
from .sections import Section
from .nodes import Node
from .types.vector import Vector, as_seq

class Element(FemObject):
  def __init__(self, usage: EleUsage, geoSource: GeoObject, nodes: list[Node], doRayleigh: bool = True) -> None:
    super().__init__(usage, geoSource)
    self.nodes = nodes
    self.doRayleigh: bool = doRayleigh

  def nodeTags(self) -> list[int]:
    return [n.tag for n in self.nodes]

class ZeroLength(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mats: Sequence[Material],
    dirs: Sequence[int],
    rFlag: bool | None = None,
    vecx: Vector | Sequence[float] | None = None,
    vecyp: Vector | Sequence[float] | None = None,
  ) -> None:
    """
    This command is used to construct a zeroLength element object, which is defined by two nodes at the same location. The nodes are connected by multiple UniaxialMaterial objects to represent the force-deformation relationship for the element.

    Args:
      mats: a list of tags associated with previously-defined UniaxialMaterials
      dirs: a list of material directions: 1,2,3 - translation along local x,y,z axes, respectively; 4,5,6 - rotation about local x,y,z axes, respectively
      rFlag: optional, default = 0 NO RAYLEIGH DAMPING (default), 1 include Rayleigh damping (optional)
      vecx: a list of vector components in global coordinates defining local x-axis (optional) (optional)
      vecyp: a list of vector components in global coordinates defining vector yp which lies in the local x-y plane for the element. (optional) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(rFlag))
    self.mats = mats
    self.dirs = dirs
    self.rFlag = rFlag
    self.vecx = vecx
    self.vecyp = vecyp

  @classmethod
  def className(cls) -> str:
    return "zeroLength"

  def create(self) -> int:
    OpenSeesXpy.element.ZeroLength(
      self.tag,
      self.nodeTags(),
      [x.tag for x in self.mats],
      self.dirs,
      self.rFlag,
      as_seq(self.vecx),
      as_seq(self.vecyp),
    )
    return self.tag

class zeroLengthSection(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    sec: Section,
    vecx: Vector | Sequence[float] | None = None,
    vecyp: Vector | Sequence[float] | None = None,
    rFlag: bool | None = None,
  ) -> None:
    """
    This command is used to construct a zero length element object, which is defined by two nodes at the same location. The nodes are connected by a single section object to represent the force-deformation relationship for the element.

    Args:
      sec: tag associated with previously-defined Section object
      vecx: a list of vector components in global coordinates defining local x-axis (optional) (optional)
      vecyp: a list of vector components in global coordinates defining vector yp which lies in the local x-y plane for the element. (optional) (optional)
      rFlag: optional, default = 0 rFlag = 0 NO RAYLEIGH DAMPING (default) rFlag = 1 include rayleigh damping (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(rFlag))
    self.sec = sec
    self.vecx = vecx
    self.vecyp = vecyp
    self.rFlag = rFlag

  @classmethod
  def className(cls) -> str:
    return "zeroLengthSection"

  def create(self) -> int:
    OpenSeesXpy.element.zeroLengthSection(
      self.tag,
      self.nodeTags(),
      self.sec.tag,
      as_seq(self.vecx),
      as_seq(self.vecyp),
      self.rFlag,
    )
    return self.tag

class Truss(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    A: float,
    mat: Material,
    rho: float | None = None,
    cFlag: bool | None = None,
    rFlag: bool | None = None,
  ) -> None:
    """
    One way is to specify an area and a UniaxialMaterial identifier:

    Args:
      A: cross-sectional area of element
      mat: tag associated with previously-defined UniaxialMaterial
      rho: mass per unit length, optional, default = 0.0 (optional)
      cFlag: consistent mass flag, optional, default = 0 cFlag = 0 lumped mass matrix (default) cFlag = 1 consistent mass matrix (optional)
      rFlag: Rayleigh damping flag, optional, default = 0 rFlag = 0 NO RAYLEIGH DAMPING (default) rFlag = 1 include Rayleigh damping (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(rFlag))
    self.A = A
    self.mat = mat
    self.rho = rho
    self.cFlag = cFlag
    self.rFlag = rFlag

  @classmethod
  def className(cls) -> str:
    return "truss"

  def create(self) -> int:
    OpenSeesXpy.element.Truss(
      self.tag,
      self.nodeTags(),
      self.A,
      self.mat.tag,
      self.rho,
      self.cFlag,
      self.rFlag,
    )
    return self.tag

class TrussSection(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    sec: Section,
    rho: float | None = None,
    cFlag: bool | None = None,
    rFlag: bool | None = None,
  ) -> None:
    """
    One way is to specify an area and a UniaxialMaterial identifier:

    Args:
      sec: tag associated with previously-defined Section
      rho: mass per unit length, optional, default = 0.0 (optional)
      cFlag: consistent mass flag, optional, default = 0 cFlag = 0 lumped mass matrix (default) cFlag = 1 consistent mass matrix (optional)
      rFlag: Rayleigh damping flag, optional, default = 0 rFlag = 0 NO RAYLEIGH DAMPING (default) rFlag = 1 include Rayleigh damping (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(rFlag))
    self.sec = sec
    self.rho = rho
    self.cFlag = cFlag
    self.rFlag = rFlag

  @classmethod
  def className(cls) -> str:
    return "TrussSection"

  def create(self) -> int:
    OpenSeesXpy.element.TrussSection(
      self.tag,
      self.nodeTags(),
      self.sec.tag,
      self.rho,
      self.cFlag,
      self.rFlag,
    )
    return self.tag

class CorotTruss(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    A: float,
    mat: Material,
    rho: float | None = None,
    cFlag: bool | None = None,
    rFlag: bool | None = None,
  ) -> None:
    """
    One way is to specify an area and a UniaxialMaterial identifier:

    Args:
      A: cross-sectional area of element
      mat: tag associated with previously-defined UniaxialMaterial
      rho: mass per unit length, optional, default = 0.0 (optional)
      cFlag: consistent mass flag, optional, default = 0 cFlag = 0 lumped mass matrix (default) cFlag = 1 consistent mass matrix (optional)
      rFlag: Rayleigh damping flag, optional, default = 0 rFlag = 0 NO RAYLEIGH DAMPING (default) rFlag = 1 include Rayleigh damping (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(rFlag))
    self.A = A
    self.mat = mat
    self.rho = rho
    self.cFlag = cFlag
    self.rFlag = rFlag

  @classmethod
  def className(cls) -> str:
    return "corotTruss"

  def create(self) -> int:
    OpenSeesXpy.element.CorotTruss(
      self.tag,
      self.nodeTags(),
      self.A,
      self.mat.tag,
      self.rho,
      self.cFlag,
      self.rFlag,
    )
    return self.tag

class CorotTrussSection(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    sec: Section,
    rho: float | None = None,
    cFlag: bool | None = None,
    rFlag: bool | None = None,
  ) -> None:
    """
    One way is to specify an area and a UniaxialMaterial identifier:

    Args:
      sec: tag associated with previously-defined Section
      rho: mass per unit length, optional, default = 0.0 (optional)
      cFlag: consistent mass flag, optional, default = 0 cFlag = 0 lumped mass matrix (default) cFlag = 1 consistent mass matrix (optional)
      rFlag: Rayleigh damping flag, optional, default = 0 rFlag = 0 NO RAYLEIGH DAMPING (default) rFlag = 1 include Rayleigh damping (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(rFlag))
    self.sec = sec
    self.rho = rho
    self.cFlag = cFlag
    self.rFlag = rFlag

  @classmethod
  def className(cls) -> str:
    return "corotTrussSection"

  def create(self) -> int:
    OpenSeesXpy.element.CorotTrussSection(
      self.tag,
      self.nodeTags(),
      self.sec.tag,
      self.rho,
      self.cFlag,
      self.rFlag,
    )
    return self.tag

class ElasticBeamColumn2D(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    Area: float,
    E_mod: float,
    Iz: float,
    transf: GeomTransf,
    mass: float | None = None,
    cMass: bool | None = None,
    releaseCode: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    For a two-dimensional problem

    Args:
      Area: cross-sectional area of element
      E_mod: Young’s Modulus
      Iz: second moment of area about the local z-axis
      transf: identifier for previously-defined coordinate-transformation (CrdTransf) object
      mass: element mass per unit length (optional, default = 0.0) (optional)
      cMass: element mass per unit length (optional, default = 0.0) (optional)
      releaseCode (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.Area = Area
    self.E_mod = E_mod
    self.Iz = Iz
    self.transf = transf
    self.mass = mass
    self.cMass = cMass
    self.releaseCode = releaseCode

  @classmethod
  def className(cls) -> str:
    return "elasticBeamColumn"

  def create(self) -> int:
    OpenSeesXpy.element.ElasticBeamColumn2D(
      self.tag,
      self.nodeTags(),
      self.Area,
      self.E_mod,
      self.Iz,
      self.transf.tag,
      self.mass,
      self.cMass,
      self.releaseCode,
    )
    return self.tag

class ElasticBeamColumn3D(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    Area: float,
    E_mod: float,
    G_mod: float,
    J: float,
    Iy: float,
    Iz: float,
    transf: GeomTransf,
    mass: float | None = None,
    cMass: bool | None = None,
    releasez: int | None = None,
    releasey: int | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    For a three-dimensional problem

    Args:
      Area: cross-sectional area of element
      E_mod: Young's Modulus
      G_mod: Shear Modulus
      J: torsional moment of inertia of cross section
      Iy: second moment of area about the local y-axis
      Iz: second moment of area about the local z-axis
      transf: identifier for previously-defined coordinate-transformation (CrdTransf) object
      mass: element mass per unit length (optional, default = 0.0) (optional)
      cMass: use consistent mass matrix (optional) (optional)
      releasez: release code about local z-axis (optional)
      releasey: release code about local y-axis (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.Area = Area
    self.E_mod = E_mod
    self.G_mod = G_mod
    self.J = J
    self.Iy = Iy
    self.Iz = Iz
    self.transf = transf
    self.mass = mass
    self.cMass = cMass
    self.releasez = releasez
    self.releasey = releasey

  @classmethod
  def className(cls) -> str:
    return "elasticBeamColumn"

  def create(self) -> int:
    OpenSeesXpy.element.ElasticBeamColumn3D(
      self.tag,
      self.nodeTags(),
      self.Area,
      self.E_mod,
      self.G_mod,
      self.J,
      self.Iy,
      self.Iz,
      self.transf.tag,
      self.mass,
      self.cMass,
      self.releasez,
      self.releasey,
    )
    return self.tag

class ModElasticBeam2d(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    Area: float,
    E_mod: float,
    Iz: float,
    K11: float,
    K33: float,
    K44: float,
    transf: GeomTransf,
    massDens: float | None = None,
    cMass: bool | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a ModElasticBeam2d element object. The arguments for the construction of an elastic beam-column element with stiffness modifiers is applicable for 2-D problems. This element should be used for modelling of a structural element with an equivalent combination of one elastic element with stiffness-proportional damping, and two springs at its two ends with no stiffness proportional damping to represent a prismatic section. The modelling technique is based on a number of analytical studies discussed in Zareian and Medina (2010) and Zareian and Krawinkler (2009) and is utilized in order to solve problems related to numerical damping in dynamic analysis of frame structures with concentrated plasticity springs.

    Args:
      Area: cross-sectional area of element
      E_mod: Young’s Modulus
      Iz: second moment of area about the local z-axis
      K11: stiffness modifier for translation
      K33: stiffness modifier for translation
      K44: stiffness modifier for rotation
      transf: identifier for previously-defined coordinate-transformation (CrdTransf) object
      massDens: element mass per unit length (optional, default = 0.0) (optional)
      cMass: element mass per unit length (optional, default = 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.Area = Area
    self.E_mod = E_mod
    self.Iz = Iz
    self.K11 = K11
    self.K33 = K33
    self.K44 = K44
    self.transf = transf
    self.massDens = massDens
    self.cMass = cMass

  @classmethod
  def className(cls) -> str:
    return "ModElasticBeam2d"

  def create(self) -> int:
    OpenSeesXpy.element.ModElasticBeam2d(
      self.tag,
      self.nodeTags(),
      self.Area,
      self.E_mod,
      self.Iz,
      self.K11,
      self.K33,
      self.K44,
      self.transf.tag,
      self.massDens,
      self.cMass,
    )
    return self.tag

class ElasticTimoshenkoBeam(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    E_mod: float,
    G_mod: float,
    Area: float,
    Iz: float,
    Avy: float,
    transf: GeomTransf,
    massDens: float | None = None,
    cMass: bool | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    For a two-dimensional problem:

    Args:
      E_mod: Young’s Modulus
      G_mod: Shear Modulus
      Area: cross-sectional area of element
      Iz: second moment of area about the local z-axis
      Avy: Shear area for the local y-axis
      transf: identifier for previously-defined coordinate-transformation (CrdTransf) object
      massDens: element mass per unit length (optional, default = 0.0) (optional)
      cMass: element mass per unit length (optional, default = 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.E_mod = E_mod
    self.G_mod = G_mod
    self.Area = Area
    self.Iz = Iz
    self.Avy = Avy
    self.transf = transf
    self.massDens = massDens
    self.cMass = cMass

  @classmethod
  def className(cls) -> str:
    return "ElasticTimoshenkoBeam"

  def create(self) -> int:
    OpenSeesXpy.element.ElasticTimoshenkoBeam(
      self.tag,
      self.nodeTags(),
      self.E_mod,
      self.G_mod,
      self.Area,
      self.Iz,
      self.Avy,
      self.transf.tag,
      self.massDens,
      self.cMass,
    )
    return self.tag

class ElasticTimoshenkoBeam3D(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    E_mod: float,
    G_mod: float,
    Area: float,
    J: float,
    Iy: float,
    Iz: float,
    Avy: float,
    Avz: float,
    transf: GeomTransf,
    massDens: float | None = None,
    cMass: bool | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    For a three-dimensional problem:

    Args:
      E_mod: Young's Modulus
      G_mod: Shear Modulus
      Area: cross-sectional area of element
      J: torsional constant of cross section
      Iy: second moment of area about the local y-axis
      Iz: second moment of area about the local z-axis
      Avy: shear area for the local y-axis
      Avz: shear area for the local z-axis
      transf: identifier for previously-defined coordinate-transformation (CrdTransf) object
      massDens: element mass per unit length (optional, default = 0.0) (optional)
      cMass: use consistent mass matrix (optional) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.E_mod = E_mod
    self.G_mod = G_mod
    self.Area = Area
    self.J = J
    self.Iy = Iy
    self.Iz = Iz
    self.Avy = Avy
    self.Avz = Avz
    self.transf = transf
    self.massDens = massDens
    self.cMass = cMass

  @classmethod
  def className(cls) -> str:
    return "ElasticTimoshenkoBeam"

  def create(self) -> int:
    OpenSeesXpy.element.ElasticTimoshenkoBeam3D(
      self.tag,
      self.nodeTags(),
      self.E_mod,
      self.G_mod,
      self.Area,
      self.J,
      self.Iz,
      self.Iy,
      self.Avy,
      self.Avz,
      self.transf.tag,
      self.massDens,
      self.cMass,
    )
    return self.tag

class beamWithHinges(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    secI: Section,
    LpI: float,
    secJ: Section,
    LpJ: float,
    E: float,
    A: float,
    Iz: float,
    transf: GeomTransf,
    massDens: float | None = None,
    maxIters: float | None = None,
    tol: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a forceBeamColumn element object, which is based on the non-iterative (or iterative) flexibility formulation. The locations and weights of the element integration points are based on so-called plastic hinge integration, which allows the user to specify plastic hinge lenghts at the element ends. Two-point Gauss integration is used on the element interior while two-point Gauss-Radau integration is applied over lengths of 4LpI and 4LpJ at the element ends, viz. “modified Gauss-Radau plastic hinge integration”. A total of six integration points are used in the element state determination (two for each hinge and two for the interior).

    Args:
      secI
      LpI
      secJ
      LpJ
      E
      A
      Iz
      transf
      massDens (optional)
      maxIters (optional)
      tol (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.secI = secI
    self.LpI = LpI
    self.secJ = secJ
    self.LpJ = LpJ
    self.E = E
    self.A = A
    self.Iz = Iz
    self.transf = transf
    self.massDens = massDens
    self.maxIters = maxIters
    self.tol = tol

  @classmethod
  def className(cls) -> str:
    return "beamWithHinges"

  def create(self) -> int:
    OpenSeesXpy.element.beamWithHinges(
      self.tag,
      self.nodeTags(),
      self.secI.tag,
      self.LpI,
      self.secJ.tag,
      self.LpJ,
      self.E,
      self.A,
      self.Iz,
      self.transf.tag,
      self.massDens,
      self.maxIters,
      self.tol,
    )
    return self.tag

class DispBeamColumn(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    transf: GeomTransf,
    integration: BeamIntegration,
    mass: float | None = None,
    cMass: bool | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    Create a dispBeamColumn element.

    Args:
      transf: tag of transformation
      integration: tag of beamIntegration()
      mass: element mass per unit length (-mass switch; optional, default 0.0)
      cMass: use consistent mass matrix instead of lumped (optional flag)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.transf = transf
    self.integration = integration
    self.mass = mass
    self.cMass = cMass

  @classmethod
  def className(cls) -> str:
    return "dispBeamColumn"

  def create(self) -> int:
    OpenSeesXpy.element.DispBeamColumn(
      self.tag,
      self.nodeTags(),
      self.transf.tag,
      self.integration.tag,
      self.mass,
      self.cMass,
    )
    return self.tag

class TimoshenkoBeamColumn(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    transf: GeomTransf,
    integration: BeamIntegration,
    mass: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    Create a timoshenkoBeamColumn element (displacement-based, shear-flexible).

    Args:
      transf: tag of transformation
      integration: tag of beamIntegration()
      mass: element mass per unit length (-mass switch; lumped only; optional, default 0.0)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.transf = transf
    self.integration = integration
    self.mass = mass

  @classmethod
  def className(cls) -> str:
    return "timoshenkoBeamColumn"

  def create(self) -> int:
    OpenSeesXpy.element.TimoshenkoBeamColumn(
      self.tag,
      self.nodeTags(),
      self.transf.tag,
      self.integration.tag,
      self.mass,
    )
    return self.tag

class ForceBeamColumn(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    transf: GeomTransf,
    integration: BeamIntegration,
    maxIter: int | None = None,
    tol: float | None = None,
    e: float | None = None,
    mass: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    Create a ForceBeamColumn element.

    Args:
      transf: tag of transformation
      integration: tag of beamIntegration()
      maxIter: maximum number of iterations to undertake to satisfy element compatibility (optional) (optional)
      tol: tolerance for satisfaction of element compatibility (optional) (optional)
      e: tolerance for satisfaction of element compatibility (optional) (optional)
      mass: element mass per unit length (-mass switch; lumped mass only; optional, default 0.0)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.transf = transf
    self.integration = integration
    self.maxIter = maxIter
    self.tol = tol
    self.e = e
    self.mass = mass

  @classmethod
  def className(cls) -> str:
    return "forceBeamColumn"

  def create(self) -> int:
    OpenSeesXpy.element.ForceBeamColumn(
      self.tag,
      self.nodeTags(),
      self.transf.tag,
      self.integration.tag,
      self.maxIter,
      self.tol,
      self.e,
      self.mass,
    )
    return self.tag

class nonlinearBeamColumn(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    numIntgrPts: int,
    sec: Section,
    transf: GeomTransf,
    maxIter: int | None = None,
    tol: float | None = None,
    e: float | None = None,
    mass: float | None = None,
    intType: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    Create a nonlinearBeamColumn element. This element is for backward compatability.

    Args:
      numIntgrPts: number of integration points.
      sec: tag of section
      transf: tag of transformation
      maxIter: maximum number of iterations to undertake to satisfy element compatibility (optional) (optional)
      tol: tolerance for satisfaction of element compatibility (optional) (optional)
      e: tolerance for satisfaction of element compatibility (optional) (optional)
      mass: element mass density (per unit length), from which a lumped-mass matrix is formed (optional) (optional)
      intType: integration type (optional, default is 'Lobatto') 'Lobatto' 'Legendre' 'Radau' 'NewtonCotes' 'Trapezoidal' (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.numIntgrPts = numIntgrPts
    self.sec = sec
    self.transf = transf
    self.maxIter = maxIter
    self.tol = tol
    self.e = e
    self.mass = mass
    self.intType = intType

  @classmethod
  def className(cls) -> str:
    return "nonlinearBeamColumn"

  def create(self) -> int:
    OpenSeesXpy.element.nonlinearBeamColumn(
      self.tag,
      self.nodeTags(),
      self.numIntgrPts,
      self.sec.tag,
      self.transf.tag,
      self.maxIter,
      self.tol,
      self.e,
      self.mass,
      self.intType,
    )
    return self.tag

class MVLEM(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    Dens: float,
    m: int,
    c: float,
    thick: Sequence[float],
    widths: Sequence[float],
    rho: Sequence[float],
    matConcretes: Sequence[Material],
    matSteels: Sequence[Material],
    matShear: Material,
    doRayleigh: bool = True,
  ) -> None:
    """

    Args:
      Dens: Wall density
      m: Number of element macro-fibers
      c: Location of center of rotation from the iNode, c = 0.4 (recommended)
      thick: a list of m macro-fiber thicknesses
      widths: a list of m macro-fiber widths
      rho: a list of m reinforcing ratios corresponding to macro-fibers; for each fiber: \\(rho_i = A_{s,i}/A_{gross,i} (1 &lt; i &lt; m)\\)
      matConcretes: a list of m uniaxialMaterial tags for concrete
      matSteels: a list of m uniaxialMaterial tags for steel
      matShear: Tag of uniaxialMaterial for shear material
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.Dens = Dens
    self.m = m
    self.c = c
    self.thick = thick
    self.widths = widths
    self.rho = rho
    self.matConcretes = matConcretes
    self.matSteels = matSteels
    self.matShear = matShear

  @classmethod
  def className(cls) -> str:
    return "MVLEM"

  def create(self) -> int:
    OpenSeesXpy.element.MVLEM(
      self.tag,
      self.nodeTags(),
      self.Dens,
      self.m,
      self.c,
      self.thick,
      self.widths,
      self.rho,
      [x.tag for x in self.matConcretes],
      [x.tag for x in self.matSteels],
      self.matShear.tag,
    )
    return self.tag

class SFI_MVLEM(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    m: int,
    c: float,
    thick: float,
    widths: float,
    mat_tags: float,
    doRayleigh: bool = True,
  ) -> None:
    """

    Args:
      m: Number of element macro-fibers
      c: Location of center of rotation with from the iNode, c = 0.4 (recommended)
      thick: Location of center of rotation with from the iNode, c = 0.4 (recommended)
      widths: Location of center of rotation with from the iNode, c = 0.4 (recommended)
      mat_tags: Location of center of rotation with from the iNode, c = 0.4 (recommended)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.m = m
    self.c = c
    self.thick = thick
    self.widths = widths
    self.mat_tags = mat_tags

  @classmethod
  def className(cls) -> str:
    return "SFI_MVLEM"

  def create(self) -> int:
    OpenSeesXpy.element.SFI_MVLEM(
      self.tag,
      self.nodeTags(),
      self.m,
      self.c,
      self.thick,
      self.widths,
      self.mat_tags,
    )
    return self.tag

class Joint2D(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    MatC: int,
    LrgDspTag: int,
    Mat1: int | None = None,
    Mat2: int | None = None,
    Mat3: int | None = None,
    Mat4: int | None = None,
    DmgTag: int | None = None,
    Dmg1: int | None = None,
    Dmg2: int | None = None,
    Dmg3: int | None = None,
    Dmg4: int | None = None,
    DmgC: int | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a two-dimensional beam-column-joint element object. The two dimensional beam-column joint is idealized as a parallelogram shaped shear panel with adjacent elements connected to its mid-points. The midpoints of the parallelogram are referred to as external nodes. These nodes are the only analysis components that connect the joint element to the surrounding structure.

    Args:
      MatC: uniaxial material tag for rotational spring of the central node that describes shear panel behavior
      LrgDspTag: an integer indicating the flag for considering large deformations: * 0 - for small deformations and constant geometry * 1 - for large deformations and time varying geometry * 2 - for large deformations ,time varying geometry and length correction
      Mat1: uniaxial material tag for interface rotational spring at node 1. Use a zero tag to indicate the case that a beam-column element is rigidly framed to the joint. (optional) (optional)
      Mat2: uniaxial material tag for interface rotational spring at node 2. Use a zero tag to indicate the case that a beam-column element is rigidly framed to the joint. (optional) (optional)
      Mat3: uniaxial material tag for interface rotational spring at node 3. Use a zero tag to indicate the case that a beam-column element is rigidly framed to the joint. (optional) (optional)
      Mat4: uniaxial material tag for interface rotational spring at node 4. Use a zero tag to indicate the case that a beam-column element is rigidly framed to the joint. (optional) (optional)
      DmgTag: damage model tag (optional)
      Dmg1: damage model tag for Mat1 (optional)
      Dmg2: damage model tag for Mat2 (optional)
      Dmg3: damage model tag for Mat3 (optional)
      Dmg4: damage model tag for Mat4 (optional)
      DmgC: panel damage model tag (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.MatC = MatC
    self.LrgDspTag = LrgDspTag
    self.Mat1 = Mat1
    self.Mat2 = Mat2
    self.Mat3 = Mat3
    self.Mat4 = Mat4
    self.DmgTag = DmgTag
    self.Dmg1 = Dmg1
    self.Dmg2 = Dmg2
    self.Dmg3 = Dmg3
    self.Dmg4 = Dmg4
    self.DmgC = DmgC

  @classmethod
  def className(cls) -> str:
    return "Joint2D"

  def create(self) -> int:
    OpenSeesXpy.element.Joint2D(
      self.tag,
      self.nodeTags(),
      self.MatC,
      self.LrgDspTag,
      self.Mat1,
      self.Mat2,
      self.Mat3,
      self.Mat4,
      self.DmgTag,
      self.Dmg1,
      self.Dmg2,
      self.Dmg3,
      self.Dmg4,
      self.DmgC,
    )
    return self.tag

class TwoNodeLink(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mats: Sequence[Material],
    dirs: Sequence[int],
    vecx: Vector | Sequence[float] | None = None,
    vecyp: Vector | Sequence[float] | None = None,
    pDeltaVals: Sequence[float] | None = None,
    sDratios: Sequence[float] | None = None,
    doRayleigh: bool | None = None,
    m: float | None = None,
  ) -> None:
    """
    This command is used to construct a twoNodeLink element object, which is defined by two nodes. The element can have zero or non-zero length. This element can have 1 to 6 degrees of freedom, where only the transverse and rotational degrees of freedom are coupled as long as the element has non-zero length. In addition, if the element length is larger than zero, the user can optionally specify how the P-Delta moments around the local x- and y-axis are distributed among a moment at node i, a moment at node j, and a shear couple. The sum of these three ratios is always equal to 1. In addition the shear center can be specified as a fraction of the element length from the iNode. The element does not contribute to the Rayleigh damping by default. If the element has non-zero length, the local x-axis is determined from the nodal geometry unless the optional x-axis vector is specified in which case the nodal geometry is ignored and the user-defined orientation is utilized. It is important to recognize that if this element has zero length, it does not consider the geometry as given by the nodal coordinates, but utilizes the user-defined orientation vectors to determine the directions of the springs.

    Args:
      mats: a list of tags associated with previously-defined UniaxialMaterial objects
      dirs: a list material directions: 2D-case: 1 , 2 - translations along local x,y axes; 3 - rotation about local z axis 3D-case: 1, 2, 3 - translations along local x,y,z axes; 4, 5, 6 - rotations about local x,y,z axes
      vecx: vector components in global coordinates defining local x-axis (optional) (optional)
      vecyp: vector components in global coordinates defining local y-axis (optional) (optional)
      pDeltaVals: P-Delta moment contribution ratios, size of ratio vector is 2 for 2D-case and 4 for 3D-case (entries: [My_iNode, My_jNode, Mz_iNode, Mz_jNode]) My_iNode + My_jNode &lt;= 1.0, Mz_iNode + Mz_jNode &lt;= 1.0. Remaining P-Delta moments are resisted by shear couples. (optional) (optional)
      sDratios: shear distances from iNode as a fraction of the element length, size of ratio vector is 1 for 2D-case and 2 for 3D-case. (entries: [dy_iNode, dz_iNode]) (optional, default = [0.5, 0.5]) (optional)
      doRayleigh: shear distances from iNode as a fraction of the element length, size of ratio vector is 1 for 2D-case and 2 for 3D-case. (entries: [dy_iNode, dz_iNode]) (optional, default = [0.5, 0.5]) (optional)
      m: element mass (optional, default = 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(doRayleigh))
    self.mats = mats
    self.dirs = dirs
    self.vecx = vecx
    self.vecyp = vecyp
    self.pDeltaVals = pDeltaVals
    self.sDratios = sDratios
    self.m = m

  @classmethod
  def className(cls) -> str:
    return "twoNodeLink"

  def create(self) -> int:
    OpenSeesXpy.element.TwoNodeLink(
      self.tag,
      self.nodeTags(),
      [x.tag for x in self.mats],
      self.dirs,
      as_seq(self.vecx),
      as_seq(self.vecyp),
      self.pDeltaVals,
      self.sDratios,
      self.doRayleigh,
      self.m,
    )
    return self.tag

class flatSliderBearing(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    frnMdlTag: float,
    kInit: float,
    pMat: Material,
    mzMat: Material,
    x1: float | None = None,
    x2: float | None = None,
    x3: float | None = None,
    y1: float | None = None,
    y2: float | None = None,
    y3: float | None = None,
    sDratio: float | None = None,
    doRayleigh: bool | None = None,
    m: float | None = None,
    iter: int | None = None,
    tol: float | None = None,
  ) -> None:
    """
    For a two-dimensional problem

    Args:
      frnMdlTag: tag associated with previously-defined FrictionModel
      kInit: initial elastic stiffness in local shear direction
      pMat: tag associated with previously-defined UniaxialMaterial in axial direction
      mzMat: tag associated with previously-defined UniaxialMaterial in moment direction around local z-axis
      x1: vector components in global coordinates defining local x-axis (optional) (optional)
      x2: vector components in global coordinates defining local x-axis (optional) (optional)
      x3: vector components in global coordinates defining local x-axis (optional) (optional)
      y1: vector components in global coordinates defining local y-axis (optional) (optional)
      y2: vector components in global coordinates defining local y-axis (optional) (optional)
      y3: vector components in global coordinates defining local y-axis (optional) (optional)
      sDratio: shear distance from iNode as a fraction of the element length (optional, default = 0.0) (optional)
      doRayleigh: shear distance from iNode as a fraction of the element length (optional, default = 0.0) (optional)
      m: element mass (optional, default = 0.0) (optional)
      iter: maximum number of iterations to undertake to satisfy element equilibrium (optional, default = 20) (optional)
      tol: convergence tolerance to satisfy element equilibrium (optional, default = 1E-8) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(doRayleigh))
    self.frnMdlTag = frnMdlTag
    self.kInit = kInit
    self.pMat = pMat
    self.mzMat = mzMat
    self.x1 = x1
    self.x2 = x2
    self.x3 = x3
    self.y1 = y1
    self.y2 = y2
    self.y3 = y3
    self.sDratio = sDratio
    self.m = m
    self.iter = iter
    self.tol = tol

  @classmethod
  def className(cls) -> str:
    return "flatSliderBearing"

  def create(self) -> int:
    OpenSeesXpy.element.flatSliderBearing(
      self.tag,
      self.nodeTags(),
      self.frnMdlTag,
      self.kInit,
      self.pMat.tag,
      self.mzMat.tag,
      self.x1,
      self.x2,
      self.x3,
      self.y1,
      self.y2,
      self.y3,
      self.sDratio,
      self.doRayleigh,
      self.m,
      self.iter,
      self.tol,
    )
    return self.tag

class singleFPBearing(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    frnMdlTag: float,
    Reff: float,
    kInit: float,
    pMat: Material,
    mzMat: Material,
    x1: float | None = None,
    x2: float | None = None,
    x3: float | None = None,
    y1: float | None = None,
    y2: float | None = None,
    y3: float | None = None,
    sDratio: float | None = None,
    doRayleigh: bool | None = None,
    m: float | None = None,
    maxIter: int | None = None,
    tol: float | None = None,
  ) -> None:
    """
    For a two-dimensional problem

    Args:
      frnMdlTag: tag associated with previously-defined FrictionModel
      Reff: effective radius of concave sliding surface
      kInit: initial elastic stiffness in local shear direction
      pMat: tag associated with previously-defined UniaxialMaterial in axial direction
      mzMat: tag associated with previously-defined UniaxialMaterial in moment direction around local z-axis
      x1: vector components in global coordinates defining local x-axis (optional) (optional)
      x2: vector components in global coordinates defining local x-axis (optional) (optional)
      x3: vector components in global coordinates defining local x-axis (optional) (optional)
      y1: vector components in global coordinates defining local y-axis (optional) (optional)
      y2: vector components in global coordinates defining local y-axis (optional) (optional)
      y3: vector components in global coordinates defining local y-axis (optional) (optional)
      sDratio: shear distance from iNode as a fraction of the element length (optional, default = 0.0) (optional)
      doRayleigh: shear distance from iNode as a fraction of the element length (optional, default = 0.0) (optional)
      m: element mass (optional, default = 0.0) (optional)
      maxIter: maximum number of iterations to undertake to satisfy element equilibrium (optional, default = 20) (optional)
      tol: convergence tolerance to satisfy element equilibrium (optional, default = 1E-8) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(doRayleigh))
    self.frnMdlTag = frnMdlTag
    self.Reff = Reff
    self.kInit = kInit
    self.pMat = pMat
    self.mzMat = mzMat
    self.x1 = x1
    self.x2 = x2
    self.x3 = x3
    self.y1 = y1
    self.y2 = y2
    self.y3 = y3
    self.sDratio = sDratio
    self.m = m
    self.maxIter = maxIter
    self.tol = tol

  @classmethod
  def className(cls) -> str:
    return "singleFPBearing"

  def create(self) -> int:
    OpenSeesXpy.element.singleFPBearing(
      self.tag,
      self.nodeTags(),
      self.frnMdlTag,
      self.Reff,
      self.kInit,
      self.pMat.tag,
      self.mzMat.tag,
      self.x1,
      self.x2,
      self.x3,
      self.y1,
      self.y2,
      self.y3,
      self.sDratio,
      self.doRayleigh,
      self.m,
      self.maxIter,
      self.tol,
    )
    return self.tag

class TripleFrictionPendulum(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    frnTag1: int,
    frnTag2: int,
    frnTag3: int,
    vertMat: Material,
    rotZMat: Material,
    rotXMat: Material,
    rotYMat: Material,
    L1: float,
    L2: float,
    L3: float,
    d1: float,
    d2: float,
    d3: float,
    W: float,
    uy: float,
    kvt: float,
    minFv: float,
    tol: float,
    doRayleigh: bool = True,
  ) -> None:
    """

    Args:
      frnTag1: = tags associated with previously-defined FrictionModels at the three sliding interfaces
      frnTag2: = tags associated with previously-defined FrictionModels at the three sliding interfaces
      frnTag3: = tags associated with previously-defined FrictionModels at the three sliding interfaces
      vertMat: = Pre-defined material tag for COMPRESSION behavior of the bearing
      rotZMat: = Pre-defined material tags for rotational behavior about 3-axis, 1-axis and 2-axis, respectively.
      rotXMat: = Pre-defined material tags for rotational behavior about 3-axis, 1-axis and 2-axis, respectively.
      rotYMat: = Pre-defined material tags for rotational behavior about 3-axis, 1-axis and 2-axis, respectively.
      L1: = effective radii. Li = R_i - h_i (see Figure 1)
      L2: = effective radii. Li = R_i - h_i (see Figure 1)
      L3: = effective radii. Li = R_i - h_i (see Figure 1)
      d1: = displacement limits of pendulums (Figure 1). Displacement limit of the bearing is 2 d1 + d2 + d3 + L1. d3/ L3 - L1. d2/ L2
      d2: = displacement limits of pendulums (Figure 1). Displacement limit of the bearing is 2 d1 + d2 + d3 + L1. d3/ L3 - L1. d2/ L2
      d3: = displacement limits of pendulums (Figure 1). Displacement limit of the bearing is 2 d1 + d2 + d3 + L1. d3/ L3 - L1. d2/ L2
      W: = axial force used for the first trial of the first analysis step.
      uy: = lateral displacement where sliding of the bearing starts. Recommended value = 0.25 to 1 mm. A smaller value may cause convergence problem.
      kvt: = Tension stiffness k_vt of the bearing.
      minFv: = minimum vertical compression force in the bearing used for computing the horizontal tangent stiffness matrix from the normalized tangent stiffness matrix of the element. minFv is substituted for the actual compressive force when it is less than minFv, and prevents the element from using a negative stiffness matrix in the horizontal direction when uplift occurs. The vertical nodal force returned to nodes is always computed from kvc (or kvt) and vertical deformation, and thus is not affected by minFv.
      tol: = relative tolerance for checking the convergence of the element. Recommended value = 1.e-10 to 1.e-3.
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.frnTag1 = frnTag1
    self.frnTag2 = frnTag2
    self.frnTag3 = frnTag3
    self.vertMat = vertMat
    self.rotZMat = rotZMat
    self.rotXMat = rotXMat
    self.rotYMat = rotYMat
    self.L1 = L1
    self.L2 = L2
    self.L3 = L3
    self.d1 = d1
    self.d2 = d2
    self.d3 = d3
    self.W = W
    self.uy = uy
    self.kvt = kvt
    self.minFv = minFv
    self.tol = tol

  @classmethod
  def className(cls) -> str:
    return "TripleFrictionPendulum"

  def create(self) -> int:
    f1 = self.frnTag1.tag if hasattr(self.frnTag1, "tag") else int(self.frnTag1)
    f2 = self.frnTag2.tag if hasattr(self.frnTag2, "tag") else int(self.frnTag2)
    f3 = self.frnTag3.tag if hasattr(self.frnTag3, "tag") else int(self.frnTag3)
    vm = self.vertMat.tag if hasattr(self.vertMat, "tag") else int(self.vertMat)
    rz = self.rotZMat.tag if hasattr(self.rotZMat, "tag") else int(self.rotZMat)
    rx = self.rotXMat.tag if hasattr(self.rotXMat, "tag") else int(self.rotXMat)
    ry = self.rotYMat.tag if hasattr(self.rotYMat, "tag") else int(self.rotYMat)
    OpenSeesXpy.element.TripleFrictionPendulum(
      self.tag,
      self.nodeTags(),
      f1,
      f2,
      f3,
      vm,
      rz,
      rx,
      ry,
      self.L1,
      self.L2,
      self.L3,
      self.d1,
      self.d2,
      self.d3,
      self.W,
      self.uy,
      self.kvt,
      self.minFv,
      self.tol,
    )
    return self.tag

class MultipleSupport(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    node: Node,
    dof: float,
    gmTag: int,
    doRayleigh: bool = True,
  ) -> None:
    """

    Args:
      node
      dof
      gmTag
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.node = node
    self.dof = dof
    self.gmTag = gmTag

  @classmethod
  def className(cls) -> str:
    return "MultipleSupport"

  def create(self) -> int:
    OpenSeesXpy.element.MultipleSupport(
      self.tag,
      self.nodeTags(),
      self.node.tag,
      self.dof,
      self.gmTag,
    )
    return self.tag

class ElastomericX(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    Fy: float,
    alpha: float,
    Gr: float,
    Kbulk: float,
    D1: float,
    D2: float,
    ts: float,
    tr: float,
    n: int,
    x1: float | None = None,
    x2: float | None = None,
    x3: float | None = None,
    y1: float | None = None,
    y2: float | None = None,
    y3: float | None = None,
    kc: float | None = None,
    PhiM: float | None = None,
    ac: float | None = None,
    sDratio: float | None = None,
    m: float | None = None,
    cd: float | None = None,
    tc: float | None = None,
    tag1: float | None = None,
    tag2: float | None = None,
    tag3: float | None = None,
    tag4: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    For 3D problem

    Args:
      Fy: yield strength
      alpha: post-yield stiffness ratio
      Gr: shear modulus of elastomeric bearing
      Kbulk: bulk modulus of rubber
      D1: internal diameter
      D2: outer diameter (excluding cover thickness)
      ts: single steel shim layer thickness
      tr: single rubber layer thickness
      n: number of rubber layers
      x1: vector components in global coordinates defining local x-axis (optional) (optional)
      x2: vector components in global coordinates defining local x-axis (optional) (optional)
      x3: vector components in global coordinates defining local x-axis (optional) (optional)
      y1: vector components in global coordinates defining local y-axis (optional) (optional)
      y2: vector components in global coordinates defining local y-axis (optional) (optional)
      y3: vector components in global coordinates defining local y-axis (optional) (optional)
      kc: cavitation parameter (optional, default = 10.0) (optional)
      PhiM: damage parameter (optional, default = 0.5) (optional)
      ac: strength reduction parameter (optional, default = 1.0) (optional)
      sDratio: shear distance from iNode as a fraction of the element length (optional, default = 0.5) (optional)
      m: element mass (optional, default = 0.0) (optional)
      cd: viscous damping parameter (optional, default = 0.0) (optional)
      tc: cover thickness (optional, default = 0.0) (optional)
      tag1: Tag to include cavitation and post-cavitation (optional, default = 0) (optional)
      tag2: Tag to include buckling load variation (optional, default = 0) (optional)
      tag3: Tag to include horizontal stiffness variation (optional, default = 0) (optional)
      tag4: Tag to include vertical stiffness variation (optional, default = 0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.Fy = Fy
    self.alpha = alpha
    self.Gr = Gr
    self.Kbulk = Kbulk
    self.D1 = D1
    self.D2 = D2
    self.ts = ts
    self.tr = tr
    self.n = n
    self.x1 = x1
    self.x2 = x2
    self.x3 = x3
    self.y1 = y1
    self.y2 = y2
    self.y3 = y3
    self.kc = kc
    self.PhiM = PhiM
    self.ac = ac
    self.sDratio = sDratio
    self.m = m
    self.cd = cd
    self.tc = tc
    self.tag1 = tag1
    self.tag2 = tag2
    self.tag3 = tag3
    self.tag4 = tag4

  @classmethod
  def className(cls) -> str:
    return "ElastomericX"

  def create(self) -> int:
    OpenSeesXpy.element.ElastomericX(
      self.tag,
      self.nodeTags(),
      self.Fy,
      self.alpha,
      self.Gr,
      self.Kbulk,
      self.D1,
      self.D2,
      self.ts,
      self.tr,
      self.n,
      self.x1,
      self.x2,
      self.x3,
      self.y1,
      self.y2,
      self.y3,
      self.kc,
      self.PhiM,
      self.ac,
      self.sDratio,
      self.m,
      self.cd,
      self.tc,
      self.tag1,
      self.tag2,
      self.tag3,
      self.tag4,
    )
    return self.tag

class LeadRubberX(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    Fy: float,
    alpha: float,
    Gr: float,
    Kbulk: float,
    D1: float,
    D2: float,
    ts: float,
    tr: float,
    n: int,
    x1: float | None = None,
    x2: float | None = None,
    x3: float | None = None,
    y1: float | None = None,
    y2: float | None = None,
    y3: float | None = None,
    kc: float | None = None,
    PhiM: float | None = None,
    ac: float | None = None,
    sDratio: float | None = None,
    m: float | None = None,
    cd: float | None = None,
    tc: float | None = None,
    qL: float | None = None,
    cL: float | None = None,
    kS: float | None = None,
    aS: float | None = None,
    tag1: int | None = None,
    tag2: int | None = None,
    tag3: int | None = None,
    tag4: int | None = None,
    tag5: int | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a LeadRubberX bearing element object in three-dimension. The 3D continuum geometry of a lead rubber bearing is modeled as a 2-node, 12 DOF discrete element. It extends the formulation of ElastomericX by including strength degradation in lead rubber bearing due to heating of the lead-core. The LeadRubberX element requires only the geometric and material properties of an elastomeric bearing as arguments. The material models in six direction are formulated within the element from input arguments. The time-dependent values of mechanical properties (e.g., shear stiffness, buckling load capacity, temperature in the lead-core, yield strength) can also be recorded using the “parameters” recorder.

    Args:
      Fy: yield strength
      alpha: post-yield stiffness ratio
      Gr: shear modulus of elastomeric bearing
      Kbulk: bulk modulus of rubber
      D1: internal diameter
      D2: outer diameter (excluding cover thickness)
      ts: single steel shim layer thickness
      tr: single rubber layer thickness
      n: number of rubber layers
      x1: vector components in global coordinates defining local x-axis (optional) (optional)
      x2: vector components in global coordinates defining local x-axis (optional) (optional)
      x3: vector components in global coordinates defining local x-axis (optional) (optional)
      y1: vector components in global coordinates defining local y-axis (optional) (optional)
      y2: vector components in global coordinates defining local y-axis (optional) (optional)
      y3: vector components in global coordinates defining local y-axis (optional) (optional)
      kc: cavitation parameter (optional, default = 10.0) (optional)
      PhiM: damage parameter (optional, default = 0.5) (optional)
      ac: strength reduction parameter (optional, default = 1.0) (optional)
      sDratio: shear distance from iNode as a fraction of the element length (optional, default = 0.5) (optional)
      m: element mass (optional, default = 0.0) (optional)
      cd: viscous damping parameter (optional, default = 0.0) (optional)
      tc: cover thickness (optional, default = 0.0) (optional)
      qL: density of lead (optional, default = 11200 kg/m3) (optional)
      cL: specific heat of lead (optional, default = 130 N-m/kg oC) (optional)
      kS: thermal conductivity of steel (optional, default = 50 W/m oC) (optional)
      aS: thermal diffusivity of steel (optional, default = 1.41e-05 m2/s) (optional)
      tag1: Tag to include cavitation and post-cavitation (optional, default = 0) (optional)
      tag2: Tag to include buckling load variation (optional, default = 0) (optional)
      tag3: Tag to include horizontal stiffness variation (optional, default = 0) (optional)
      tag4: Tag to include vertical stiffness variation (optional, default = 0) (optional)
      tag5: Tag to include strength degradation in shear due to heating of lead core (optional, default = 0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.Fy = Fy
    self.alpha = alpha
    self.Gr = Gr
    self.Kbulk = Kbulk
    self.D1 = D1
    self.D2 = D2
    self.ts = ts
    self.tr = tr
    self.n = n
    self.x1 = x1
    self.x2 = x2
    self.x3 = x3
    self.y1 = y1
    self.y2 = y2
    self.y3 = y3
    self.kc = kc
    self.PhiM = PhiM
    self.ac = ac
    self.sDratio = sDratio
    self.m = m
    self.cd = cd
    self.tc = tc
    self.qL = qL
    self.cL = cL
    self.kS = kS
    self.aS = aS
    self.tag1 = tag1
    self.tag2 = tag2
    self.tag3 = tag3
    self.tag4 = tag4
    self.tag5 = tag5

  @classmethod
  def className(cls) -> str:
    return "LeadRubberX"

  def create(self) -> int:
    OpenSeesXpy.element.LeadRubberX(
      self.tag,
      self.nodeTags(),
      self.Fy,
      self.alpha,
      self.Gr,
      self.Kbulk,
      self.D1,
      self.D2,
      self.ts,
      self.tr,
      self.n,
      self.x1,
      self.x2,
      self.x3,
      self.y1,
      self.y2,
      self.y3,
      self.kc,
      self.PhiM,
      self.ac,
      self.sDratio,
      self.m,
      self.cd,
      self.tc,
      self.qL,
      self.cL,
      self.kS,
      self.aS,
      self.tag1,
      self.tag2,
      self.tag3,
      self.tag4,
      self.tag5,
    )
    return self.tag

class HDR(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    Gr: float,
    Kbulk: float,
    D1: float,
    D2: float,
    ts: float,
    tr: float,
    n: int,
    a1: float,
    a2: float,
    a3: float,
    b1: float,
    b2: float,
    b3: float,
    c1: float,
    c2: float,
    c3: float,
    c4: float,
    x1: float | None = None,
    x2: float | None = None,
    x3: float | None = None,
    y1: float | None = None,
    y2: float | None = None,
    y3: float | None = None,
    kc: float | None = None,
    PhiM: float | None = None,
    ac: float | None = None,
    sDratio: float | None = None,
    m: float | None = None,
    tc: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    For 3D problem

    Args:
      Gr: shear modulus of elastomeric bearing
      Kbulk: bulk modulus of rubber
      D1: internal diameter
      D2: outer diameter (excluding cover thickness)
      ts: single steel shim layer thickness
      tr: single rubber layer thickness
      n: number of rubber layers
      a1: parameters of the Grant model
      a2: parameters of the Grant model
      a3: parameters of the Grant model
      b1: parameters of the Grant model
      b2: parameters of the Grant model
      b3: parameters of the Grant model
      c1: parameters of the Grant model
      c2: parameters of the Grant model
      c3: parameters of the Grant model
      c4: parameters of the Grant model
      x1: vector components in global coordinates defining local x-axis (optional) (optional)
      x2: vector components in global coordinates defining local x-axis (optional) (optional)
      x3: vector components in global coordinates defining local x-axis (optional) (optional)
      y1: vector components in global coordinates defining local y-axis (optional) (optional)
      y2: vector components in global coordinates defining local y-axis (optional) (optional)
      y3: vector components in global coordinates defining local y-axis (optional) (optional)
      kc: cavitation parameter (optional, default = 10.0) (optional)
      PhiM: damage parameter (optional, default = 0.5) (optional)
      ac: strength reduction parameter (optional, default = 1.0) (optional)
      sDratio: shear distance from iNode as a fraction of the element length (optional, default = 0.5) (optional)
      m: element mass (optional, default = 0.0) (optional)
      tc: cover thickness (optional, default = 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.Gr = Gr
    self.Kbulk = Kbulk
    self.D1 = D1
    self.D2 = D2
    self.ts = ts
    self.tr = tr
    self.n = n
    self.a1 = a1
    self.a2 = a2
    self.a3 = a3
    self.b1 = b1
    self.b2 = b2
    self.b3 = b3
    self.c1 = c1
    self.c2 = c2
    self.c3 = c3
    self.c4 = c4
    self.x1 = x1
    self.x2 = x2
    self.x3 = x3
    self.y1 = y1
    self.y2 = y2
    self.y3 = y3
    self.kc = kc
    self.PhiM = PhiM
    self.ac = ac
    self.sDratio = sDratio
    self.m = m
    self.tc = tc

  @classmethod
  def className(cls) -> str:
    return "HDR"

  def create(self) -> int:
    OpenSeesXpy.element.HDR(
      self.tag,
      self.nodeTags(),
      self.Gr,
      self.Kbulk,
      self.D1,
      self.D2,
      self.ts,
      self.tr,
      self.n,
      self.a1,
      self.a2,
      self.a3,
      self.b1,
      self.b2,
      self.b3,
      self.c1,
      self.c2,
      self.c3,
      self.c4,
      self.x1,
      self.x2,
      self.x3,
      self.y1,
      self.y2,
      self.y3,
      self.kc,
      self.PhiM,
      self.ac,
      self.sDratio,
      self.m,
      self.tc,
    )
    return self.tag

class FPBearingPTV(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    MuRef: float,
    IsPressureDependent: int,
    pRef: float,
    IsTemperatureDependent: int,
    Diffusivity: float,
    Conductivity: float,
    IsVelocityDependent: int,
    rateParameter: float,
    ReffectiveFP: float,
    Radius_Contact: float,
    kInitial: float,
    theMaterialA: int,
    theMaterialB: int,
    theMaterialC: int,
    theMaterialD: int,
    x1: float,
    x2: float,
    x3: float,
    y1: float,
    y2: float,
    y3: float,
    sDratios: float,
    doRayleigh: int,
    mass: float,
    iter: int,
    tol: float,
    unit: int,
  ) -> None:
    """
    The FPBearingPTV command creates a single Friction Pendulum bearing element, which is capable of accounting for the changes in the coefficient of friction at the sliding surface with instantaneous values of the sliding velocity, axial pressure and temperature at the sliding surface. The constitutive modelling is similar to the existing singleFPBearing element, otherwise. The FPBearingPTV element has been verified and validated in accordance with the ASME guidelines, details of which are presented in Chapter 4 of Kumar et al. (2015a).

    Args:
      MuRef: Reference coefficient of friction
      IsPressureDependent: 1 if the coefficient of friction is a function of instantaneous axial pressure
      pRef: Reference axial pressure (the bearing pressure under static loads)
      IsTemperatureDependent: 1 if the coefficient of friction is a function of instantaneous temperature at the sliding surface
      Diffusivity: Thermal diffusivity of steel
      Conductivity: Thermal conductivity of steel
      IsVelocityDependent: 1 if the coefficient of friction is a function of instantaneous velocity at the sliding surface
      rateParameter: The exponent that determines the shape of the coefficient of friction vs. sliding velocity curve
      ReffectiveFP: Effective radius of curvature of the sliding surface of the FPbearing
      Radius_Contact: Radius of contact area at the sliding surface
      kInitial: Lateral stiffness of the sliding bearing before sliding begins
      theMaterialA: Tag for the uniaxial material in the axial direction
      theMaterialB: Tag for the uniaxial material in the torsional direction
      theMaterialC: Tag for the uniaxial material for rocking about local Y axis
      theMaterialD: Tag for the uniaxial material for rocking about local Z axis
      x1: Vector components to define local X axis
      x2: Vector components to define local X axis
      x3: Vector components to define local X axis
      y1: Vector components to define local Y axis
      y2: Vector components to define local Y axis
      y3: Vector components to define local Y axis
      sDratios: Vector components to define local Y axis
      doRayleigh: To include Rayleigh damping from the bearing
      mass: Element mass
      iter: Maximum number of iterations to satisfy the equilibrium of element
      tol: Convergence tolerance to satisfy the equilibrium of the element
      unit: Tag to identify the unit from the list below. 1: N, m, s, C 2: kN, m, s, C 3: N, mm, s, C 4: kN, mm, s, C 5: lb, in, s, C 6: kip, in, s, C 7: lb, ft, s, C 8: kip, ft, s, C
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=bool(doRayleigh))
    self.MuRef = MuRef
    self.IsPressureDependent = IsPressureDependent
    self.pRef = pRef
    self.IsTemperatureDependent = IsTemperatureDependent
    self.Diffusivity = Diffusivity
    self.Conductivity = Conductivity
    self.IsVelocityDependent = IsVelocityDependent
    self.rateParameter = rateParameter
    self.ReffectiveFP = ReffectiveFP
    self.Radius_Contact = Radius_Contact
    self.kInitial = kInitial
    self.theMaterialA = theMaterialA
    self.theMaterialB = theMaterialB
    self.theMaterialC = theMaterialC
    self.theMaterialD = theMaterialD
    self.x1 = x1
    self.x2 = x2
    self.x3 = x3
    self.y1 = y1
    self.y2 = y2
    self.y3 = y3
    self.sDratios = sDratios
    self.doRayleigh = doRayleigh
    self.mass = mass
    self.iter = iter
    self.tol = tol
    self.unit = unit

  @classmethod
  def className(cls) -> str:
    return "FPBearingPTV"

  def create(self) -> int:
    OpenSeesXpy.element.FPBearingPTV(
      self.tag,
      self.nodeTags(),
      self.MuRef,
      self.IsPressureDependent,
      self.pRef,
      self.IsTemperatureDependent,
      self.Diffusivity,
      self.Conductivity,
      self.IsVelocityDependent,
      self.rateParameter,
      self.ReffectiveFP,
      self.Radius_Contact,
      self.kInitial,
      self.theMaterialA,
      self.theMaterialB,
      self.theMaterialC,
      self.theMaterialD,
      self.x1,
      self.x2,
      self.x3,
      self.y1,
      self.y2,
      self.y3,
      self.sDratios,
      self.doRayleigh,
      self.mass,
      self.iter,
      self.tol,
      self.unit,
    )
    return self.tag

class quad(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    thick: float,
    type: float,
    mat: Material,
    pressure: float | None = None,
    rho: float | None = None,
    b1: float | None = None,
    b2: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a FourNodeQuad element object which uses a bilinear isoparametric formulation.

    Args:
      thick: element thickness
      type: string representing material behavior. The type parameter can be either 'PlaneStrain' or 'PlaneStress'
      mat: tag of nDMaterial
      pressure: surface pressure (optional, default = 0.0) (optional)
      rho: element mass density (per unit volume) from which a lumped element mass matrix is computed (optional, default=0.0) (optional)
      b1: constant body forces defined in the isoparametric domain (optional, default=0.0) (optional)
      b2: constant body forces defined in the isoparametric domain (optional, default=0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.thick = thick
    self.type = type
    self.mat = mat
    self.pressure = pressure
    self.rho = rho
    self.b1 = b1
    self.b2 = b2

  @classmethod
  def className(cls) -> str:
    return "quad"

  def create(self) -> int:
    OpenSeesXpy.element.quad(
      self.tag,
      self.nodeTags(),
      self.thick,
      self.type,
      self.mat.tag,
      self.pressure,
      self.rho,
      self.b1,
      self.b2,
    )
    return self.tag

class shell(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    sec: Section,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a ShellMITC4 element object, which uses a bilinear isoparametric formulation in combination with a modified shear interpolation to improve thin-plate bending performance.

    Args:
      sec: tag associated with previously-defined SectionForceDeformation object. Currently must be either a 'PlateFiberSection', or 'ElasticMembranePlateSection'
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.sec = sec

  @classmethod
  def className(cls) -> str:
    return "ShellMITC4"

  def create(self) -> int:
    OpenSeesXpy.element.shell(
      self.tag,
      self.nodeTags(),
      self.sec.tag,
    )
    return self.tag

class ShellDKGQ(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    sec: Section,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a ShellDKGQ element object, which is a quadrilateral shell element based on the theory of generalized conforming element.

    Args:
      sec: tag associated with previously-defined SectionForceDeformation object. Currently can be a 'PlateFiberSection', a 'ElasticMembranePlateSection' and a 'LayeredShell' section
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.sec = sec

  @classmethod
  def className(cls) -> str:
    return "ShellDKGQ"

  def create(self) -> int:
    OpenSeesXpy.element.ShellDKGQ(
      self.tag,
      self.nodeTags(),
      self.sec.tag,
    )
    return self.tag

class ShellDKGT(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    sec: Section,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a ShellDKGT element object, which is a triangular shell element based on the theory of generalized conforming element.

    Args:
      sec: tag associated with previously-defined SectionForceDeformation object. currently can be a 'PlateFiberSection', a 'ElasticMembranePlateSection' and a 'LayeredShell' section
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.sec = sec

  @classmethod
  def className(cls) -> str:
    return "ShellDKGT"

  def create(self) -> int:
    OpenSeesXpy.element.ShellDKGT(
      self.tag,
      self.nodeTags(),
      self.sec.tag,
    )
    return self.tag

class ShellNLDKGQ(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    sec: Section,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a ShellNLDKGQ element object accounting for the geometric nonlinearity of large deformation using the updated Lagrangian formula, which is developed based on the ShellDKGQ element.

    Args:
      sec: tag associated with previously-defined SectionForceDeformation object. currently can be a 'PlateFiberSection', a 'ElasticMembranePlateSection' and a 'LayeredShell' section
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.sec = sec

  @classmethod
  def className(cls) -> str:
    return "ShellNLDKGQ"

  def create(self) -> int:
    OpenSeesXpy.element.ShellNLDKGQ(
      self.tag,
      self.nodeTags(),
      self.sec.tag,
    )
    return self.tag

class ShellNLDKGT(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    sec: Section,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a ShellNLDKGT element object accounting for the geometric nonlinearity of large deformation using the updated Lagrangian formula, which is developed based on the ShellDKGT element.

    Args:
      sec: tag associated with previously-defined SectionForceDeformation object. currently can be a 'PlateFiberSection', a 'ElasticMembranePlateSection' and a 'LayeredShell' section
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.sec = sec

  @classmethod
  def className(cls) -> str:
    return "ShellNLDKGT"

  def create(self) -> int:
    OpenSeesXpy.element.ShellNLDKGT(
      self.tag,
      self.nodeTags(),
      self.sec.tag,
    )
    return self.tag

class ShellNL(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    sec: Section,
    doRayleigh: bool = True,
  ) -> None:
    """

    Args:
      sec: tag associated with previously-defined SectionForceDeformation object. currently can be a 'PlateFiberSection', a 'ElasticMembranePlateSection' and a 'LayeredShell' section
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.sec = sec

  @classmethod
  def className(cls) -> str:
    return "ShellNL"

  def create(self) -> int:
    OpenSeesXpy.element.ShellNL(
      self.tag,
      self.nodeTags(),
      self.sec.tag,
    )
    return self.tag

class SSPquad(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    type: float,
    thick: float,
    b1: float | None = None,
    b2: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a SSPquad element object.

    Args:
      mat: unique integer tag associated with previously-defined nDMaterial object
      type: string to relay material behavior to the element, can be either 'PlaneStrain' or 'PlaneStress'
      thick: thickness of the element in out-of-plane direction
      b1: constant body forces in global x- and y-directions, respectively (optional, default = 0.0) (optional)
      b2: constant body forces in global x- and y-directions, respectively (optional, default = 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.type = type
    self.thick = thick
    self.b1 = b1
    self.b2 = b2

  @classmethod
  def className(cls) -> str:
    return "SSPquad"

  def create(self) -> int:
    OpenSeesXpy.element.SSPquad(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.type,
      self.thick,
      self.b1,
      self.b2,
    )
    return self.tag

class MVLEM_3D(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    m: int,
    thick: Sequence[float],
    widths: Sequence[float],
    rho: Sequence[float],
    matConcretes: Sequence[Material],
    matSteels: Sequence[Material],
    matShear: Material,
    c: float | None = None,
    tMod: float | None = None,
    Nu: float | None = None,
    Dens: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """

    Args:
      m: number of element uniaxial fibers
      thick: a list of m macro-fiber thicknesses
      widths: a list of m macro-fiber widths
      rho: a list of m reinforcing ratios corresponding to macro-fibers; for each fiber: \\(rho_i = A_{s,i}/A_{gross,i} (1 &lt; i &lt; m)\\)
      matConcretes: a list of m uniaxialMaterial tags for concrete
      matSteels: a list of m uniaxialMaterial tags for steel
      matShear: tag of uniaxialMaterial for shear material
      c: location of center of rotation from the base (optional; default = 0.4 (recommended)) (optional)
      tMod: thickness multiplier (optional; default = 0.63 equivalent to 0.25Ig for out-of-plane bending) (optional)
      Nu: Poisson ratio for out-of-plane bending (optional; default = 0.25) (optional)
      Dens: density (optional; default = 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.m = m
    self.thick = thick
    self.widths = widths
    self.rho = rho
    self.matConcretes = matConcretes
    self.matSteels = matSteels
    self.matShear = matShear
    self.c = c
    self.tMod = tMod
    self.Nu = Nu
    self.Dens = Dens

  @classmethod
  def className(cls) -> str:
    return "MVLEM_3D"

  def create(self) -> int:
    OpenSeesXpy.element.MVLEM_3D(
      self.tag,
      self.nodeTags(),
      self.m,
      self.thick,
      self.widths,
      self.rho,
      [x.tag for x in self.matConcretes],
      [x.tag for x in self.matSteels],
      self.matShear.tag,
      self.c,
      self.tMod,
      self.Nu,
      self.Dens,
    )
    return self.tag

class SFI_MVLEM_3D(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    m: int,
    thicks: Sequence[float],
    widths: Sequence[float],
    mats: Sequence[Material],
    c: float | None = None,
    tMod: float | None = None,
    Nu: float | None = None,
    Dens: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """

    Args:
      m: number of element uniaxial fibers
      thicks: a list of m macro-fiber thicknesses
      widths: a list of m macro-fiber widths
      mats: a list of m material tags corresponding to nDmaterial FSAM
      c: location of center of rotation from the base (optional; default = 0.4 (recommended)) (optional)
      tMod: thickness multiplier (optional; default = 0.63 equivalent to 0.25Ig for out-of-plane bending) (optional)
      Nu: Poisson ratio for out-of-plane bending (optional; default = 0.25) (optional)
      Dens: density (optional; default = 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.m = m
    self.thicks = thicks
    self.widths = widths
    self.mats = mats
    self.c = c
    self.tMod = tMod
    self.Nu = Nu
    self.Dens = Dens

  @classmethod
  def className(cls) -> str:
    return "SFI_MVLEM_3D"

  def create(self) -> int:
    OpenSeesXpy.element.SFI_MVLEM_3D(
      self.tag,
      self.nodeTags(),
      self.m,
      self.thicks,
      self.widths,
      [x.tag for x in self.mats],
      self.c,
      self.tMod,
      self.Nu,
      self.Dens,
    )
    return self.tag

class stdBrick(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    b1: float | None = None,
    b2: float | None = None,
    b3: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This element is used to construct an eight-node brick element object, which uses a trilinear isoparametric formulation.

    Args:
      mat: tag of nDMaterial
      b1: body forces in global x,y,z directions (optional)
      b2: body forces in global x,y,z directions (optional)
      b3: body forces in global x,y,z directions (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.b1 = b1
    self.b2 = b2
    self.b3 = b3

  @classmethod
  def className(cls) -> str:
    return "stdBrick"

  def create(self) -> int:
    OpenSeesXpy.element.stdBrick(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.b1,
      self.b2,
      self.b3,
    )
    return self.tag

class bbarBrick(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    b1: float | None = None,
    b2: float | None = None,
    b3: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct an eight-node mixed volume/pressure brick element object, which uses a trilinear isoparametric formulation.

    Args:
      mat: tag of nDMaterial
      b1: body forces in global x,y,z directions (optional)
      b2: body forces in global x,y,z directions (optional)
      b3: body forces in global x,y,z directions (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.b1 = b1
    self.b2 = b2
    self.b3 = b3

  @classmethod
  def className(cls) -> str:
    return "bbarBrick"

  def create(self) -> int:
    OpenSeesXpy.element.bbarBrick(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.b1,
      self.b2,
      self.b3,
    )
    return self.tag

class Twenty_Node_Brick(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    bf1: float,
    bf2: float,
    bf3: float,
    massDen: float,
    doRayleigh: bool = True,
  ) -> None:
    """
    The element is used to construct a twenty-node three dimensional element object

    Args:
      mat: material tag associated with previsouly-defined NDMaterial object
      bf1: body force in the direction of global coordinates x, y and z
      bf2: body force in the direction of global coordinates x, y and z
      bf3: body force in the direction of global coordinates x, y and z
      massDen: mass density (mass/volume)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.bf1 = bf1
    self.bf2 = bf2
    self.bf3 = bf3
    self.massDen = massDen

  @classmethod
  def className(cls) -> str:
    return "20NodeBrick"

  def create(self) -> int:
    OpenSeesXpy.element.Twenty_Node_Brick(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.bf1,
      self.bf2,
      self.bf3,
      self.massDen,
    )
    return self.tag

class SSPbrick(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    b1: float | None = None,
    b2: float | None = None,
    b3: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a SSPbrick element object.

    Args:
      mat: unique integer tag associated with previously-defined nDMaterial object
      b1: constant body forces in global x-, y-, and z-directions, respectively (optional, default = 0.0) (optional)
      b2: constant body forces in global x-, y-, and z-directions, respectively (optional, default = 0.0) (optional)
      b3: constant body forces in global x-, y-, and z-directions, respectively (optional, default = 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.b1 = b1
    self.b2 = b2
    self.b3 = b3

  @classmethod
  def className(cls) -> str:
    return "SSPbrick"

  def create(self) -> int:
    OpenSeesXpy.element.SSPbrick(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.b1,
      self.b2,
      self.b3,
    )
    return self.tag

class quadUP(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    thick: float,
    mat: Material,
    bulk: float,
    fmass: float,
    hPerm: float,
    vPerm: float,
    b1: float | None = None,
    b2: float | None = None,
    t: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    FourNodeQuadUP is a four-node plane-strain element using bilinear isoparametric formulation. This element is implemented for simulating dynamic response of solid-fluid fully coupled material, based on Biot’s theory of porous medium. Each element node has 3 degrees-of-freedom (DOF): DOF 1 and 2 for solid displacement (u) and DOF 3 for fluid pressure (p).

    Args:
      thick: Element thickness
      mat: Tag of an NDMaterial object (previously defined) of which the element is composed
      bulk: Combined undrained bulk modulus Bc relating changes in pore pressure and volumetric strain, may be approximated by: \\(B_c \\approx B_f/n\\) where \\(B_f\\) is the bulk modulus of fluid phase (\\(2.2\\times 10^6\\) kPa (or \\(3.191\\times 10^5\\) psi) for water), and n the initial porosity.
      fmass: Fluid mass density
      hPerm: Permeability coefficient in horizontal and vertical directions respectively.
      vPerm: Permeability coefficient in horizontal and vertical directions respectively.
      b1: Optional gravity acceleration components in horizontal and vertical directions respectively (defaults are 0.0) (optional)
      b2: Optional gravity acceleration components in horizontal and vertical directions respectively (defaults are 0.0) (optional)
      t: Optional uniform element normal traction, positive in tension (default is 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.thick = thick
    self.mat = mat
    self.bulk = bulk
    self.fmass = fmass
    self.hPerm = hPerm
    self.vPerm = vPerm
    self.b1 = b1
    self.b2 = b2
    self.t = t

  @classmethod
  def className(cls) -> str:
    return "quadUP"

  def create(self) -> int:
    OpenSeesXpy.element.quadUP(
      self.tag,
      self.nodeTags(),
      self.thick,
      self.mat.tag,
      self.bulk,
      self.fmass,
      self.hPerm,
      self.vPerm,
      self.b1,
      self.b2,
      self.t,
    )
    return self.tag

class brickUP(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    bulk: float,
    fmass: float,
    permX: float,
    permY: float,
    permZ: float,
    bX: float | None = None,
    bY: float | None = None,
    bZ: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    BrickUP is an 8-node hexahedral linear isoparametric element. Each node has 4 degrees-of-freedom (DOF): DOFs 1 to 3 for solid displacement (u) and DOF 4 for fluid pressure (p). This element is implemented for simulating dynamic response of solid-fluid fully coupled material, based on Biot’s theory of porous medium.

    Args:
      mat: Tag of an NDMaterial object (previously defined) of which the element is composed
      bulk: Combined undrained bulk modulus Bc relating changes in pore pressure and volumetric strain, may be approximated by: \\(B_c \\approx B_f/n\\) where \\(B_f\\) is the bulk modulus of fluid phase (\\(2.2\\times 10^6\\) kPa (or \\(3.191\\times 10^5\\) psi) for water), and n the initial porosity.
      fmass: Fluid mass density
      permX: Permeability coefficients in x, y, and z directions respectively.
      permY: Permeability coefficients in x, y, and z directions respectively.
      permZ: Permeability coefficients in x, y, and z directions respectively.
      bX: Optional gravity acceleration components in x, y, and z directions directions respectively (defaults are 0.0) (optional)
      bY: Optional gravity acceleration components in x, y, and z directions directions respectively (defaults are 0.0) (optional)
      bZ: Optional gravity acceleration components in x, y, and z directions directions respectively (defaults are 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.bulk = bulk
    self.fmass = fmass
    self.permX = permX
    self.permY = permY
    self.permZ = permZ
    self.bX = bX
    self.bY = bY
    self.bZ = bZ

  @classmethod
  def className(cls) -> str:
    return "brickUP"

  def create(self) -> int:
    OpenSeesXpy.element.brickUP(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.bulk,
      self.fmass,
      self.permX,
      self.permY,
      self.permZ,
      self.bX,
      self.bY,
      self.bZ,
    )
    return self.tag

class bbarBrickUP(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    bulk: float,
    fmass: float,
    permX: float,
    permY: float,
    permZ: float,
    bX: float | None = None,
    bY: float | None = None,
    bZ: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    bbarBrickUP is a 8-node mixed volume/pressure element, which uses a tri-linear isoparametric formulation.

    Args:
      mat: Tag of an NDMaterial object (previously defined) of which the element is composed
      bulk: Combined undrained bulk modulus Bc relating changes in pore pressure and volumetric strain, may be approximated by: \\(B_c \\approx B_f/n\\) where \\(B_f\\) is the bulk modulus of fluid phase (\\(2.2\\times 10^6\\) kPa (or \\(3.191\\times 10^5\\) psi) for water), and n the initial porosity.
      fmass: Fluid mass density
      permX: Permeability coefficients in x, y, and z directions respectively.
      permY: Permeability coefficients in x, y, and z directions respectively.
      permZ: Permeability coefficients in x, y, and z directions respectively.
      bX: Optional gravity acceleration components in x, y, and z directions directions respectively (defaults are 0.0) (optional)
      bY: Optional gravity acceleration components in x, y, and z directions directions respectively (defaults are 0.0) (optional)
      bZ: Optional gravity acceleration components in x, y, and z directions directions respectively (defaults are 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.bulk = bulk
    self.fmass = fmass
    self.permX = permX
    self.permY = permY
    self.permZ = permZ
    self.bX = bX
    self.bY = bY
    self.bZ = bZ

  @classmethod
  def className(cls) -> str:
    return "bbarBrickUP"

  def create(self) -> int:
    OpenSeesXpy.element.bbarBrickUP(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.bulk,
      self.fmass,
      self.permX,
      self.permY,
      self.permZ,
      self.bX,
      self.bY,
      self.bZ,
    )
    return self.tag

class Nine_Four_Node_QuadUP(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    thick: float,
    mat: Material,
    bulk: float,
    fmass: float,
    hPerm: float,
    vPerm: float,
    b1: float | None = None,
    b2: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    Nine_Four_Node_QuadUP is a 9-node quadrilateral plane-strain element. The four corner nodes have 3 degrees-of-freedom (DOF) each: DOF 1 and 2 for solid displacement (u) and DOF 3 for fluid pressure (p). The other five nodes have 2 DOFs each for solid displacement. This element is implemented for simulating dynamic response of solid-fluid fully coupled material, based on Biot’s theory of porous medium.

    Args:
      thick: Element thickness
      mat: Tag of an NDMaterial object (previously defined) of which the element is composed
      bulk: Combined undrained bulk modulus Bc relating changes in pore pressure and volumetric strain, may be approximated by: \\(B_c \\approx B_f/n\\) where \\(B_f\\) is the bulk modulus of fluid phase (\\(2.2\\times 10^6\\) kPa (or \\(3.191\\times 10^5\\) psi) for water), and n the initial porosity.
      fmass: Fluid mass density
      hPerm: Permeability coefficient in horizontal and vertical directions respectively.
      vPerm: Permeability coefficient in horizontal and vertical directions respectively.
      b1: Optional gravity acceleration components in horizontal and vertical directions respectively (defaults are 0.0) (optional)
      b2: Optional gravity acceleration components in horizontal and vertical directions respectively (defaults are 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.thick = thick
    self.mat = mat
    self.bulk = bulk
    self.fmass = fmass
    self.hPerm = hPerm
    self.vPerm = vPerm
    self.b1 = b1
    self.b2 = b2

  @classmethod
  def className(cls) -> str:
    return "9_4_QuadUP"

  def create(self) -> int:
    OpenSeesXpy.element.Nine_Four_Node_QuadUP(
      self.tag,
      self.nodeTags(),
      self.thick,
      self.mat.tag,
      self.bulk,
      self.fmass,
      self.hPerm,
      self.vPerm,
      self.b1,
      self.b2,
    )
    return self.tag

class Twenty_Eight_Node_BrickUP(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    bulk: float,
    fmass: float,
    permX: float,
    permY: float,
    permZ: float,
    bX: float | None = None,
    bY: float | None = None,
    bZ: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    Twenty_Eight_Node_BrickUP is a 20-node hexahedral isoparametric element.

    Args:
      mat: Tag of an NDMaterial object (previously defined) of which the element is composed
      bulk: Combined undrained bulk modulus Bc relating changes in pore pressure and volumetric strain, may be approximated by: \\(B_c \\approx B_f/n\\) where \\(B_f\\) is the bulk modulus of fluid phase (\\(2.2\\times 10^6\\) kPa (or \\(3.191\\times 10^5\\) psi) for water), and n the initial porosity.
      fmass: Fluid mass density
      permX: Permeability coefficients in x, y, and z directions respectively.
      permY: Permeability coefficients in x, y, and z directions respectively.
      permZ: Permeability coefficients in x, y, and z directions respectively.
      bX: Optional gravity acceleration components in x, y, and z directions directions respectively (defaults are 0.0) (optional)
      bY: Optional gravity acceleration components in x, y, and z directions directions respectively (defaults are 0.0) (optional)
      bZ: Optional gravity acceleration components in x, y, and z directions directions respectively (defaults are 0.0) (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.bulk = bulk
    self.fmass = fmass
    self.permX = permX
    self.permY = permY
    self.permZ = permZ
    self.bX = bX
    self.bY = bY
    self.bZ = bZ

  @classmethod
  def className(cls) -> str:
    return "20_8_BrickUP"

  def create(self) -> int:
    OpenSeesXpy.element.Twenty_Eight_Node_BrickUP(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.bulk,
      self.fmass,
      self.permX,
      self.permY,
      self.permZ,
      self.bX,
      self.bY,
      self.bZ,
    )
    return self.tag

class SSPquadUP(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    thick: float,
    fBulk: float,
    fDen: float,
    k1: float,
    k2: float,
    void: float,
    alpha: float,
    b1: float | None = None,
    b2: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a SSPquadUP element object.

    Args:
      mat: unique integer tag associated with previously-defined nDMaterial object
      thick: thickness of the element in out-of-plane direction
      fBulk: bulk modulus of the pore fluid
      fDen: mass density of the pore fluid
      k1: permeability coefficients in global x- and y-directions, respectively
      k2: permeability coefficients in global x- and y-directions, respectively
      void: voids ratio
      alpha: spatial pressure field stabilization parameter (see discussion below for more information)
      b1: constant body forces in global x- and y-directions, respectively (optional, default = 0.0) - See Note 3 (optional)
      b2: constant body forces in global x- and y-directions, respectively (optional, default = 0.0) - See Note 3 (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.thick = thick
    self.fBulk = fBulk
    self.fDen = fDen
    self.k1 = k1
    self.k2 = k2
    self.void = void
    self.alpha = alpha
    self.b1 = b1
    self.b2 = b2

  @classmethod
  def className(cls) -> str:
    return "SSPquadUP"

  def create(self) -> int:
    OpenSeesXpy.element.SSPquadUP(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.thick,
      self.fBulk,
      self.fDen,
      self.k1,
      self.k2,
      self.void,
      self.alpha,
      self.b1,
      self.b2,
    )
    return self.tag

class SSPbrickUP(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    mat: Material,
    fBulk: float,
    fDen: float,
    k1: float,
    k2: float,
    k3: float,
    void: float,
    alpha: float,
    b1: float | None = None,
    b2: float | None = None,
    b3: float | None = None,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a SSPbrickUP element object.

    Args:
      mat: unique integer tag associated with previously-defined nDMaterial object
      fBulk: bulk modulus of the pore fluid
      fDen: mass density of the pore fluid
      k1: permeability coefficients in global x-, y-, and z-directions, respectively
      k2: permeability coefficients in global x-, y-, and z-directions, respectively
      k3: permeability coefficients in global x-, y-, and z-directions, respectively
      void: voids ratio
      alpha: spatial pressure field stabilization parameter (see discussion below for more information)
      b1: constant body forces in global x-, y-, and z-directions, respectively (optional, default = 0.0) - See Note 3 (optional)
      b2: constant body forces in global x-, y-, and z-directions, respectively (optional, default = 0.0) - See Note 3 (optional)
      b3: constant body forces in global x-, y-, and z-directions, respectively (optional, default = 0.0) - See Note 3 (optional)
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.mat = mat
    self.fBulk = fBulk
    self.fDen = fDen
    self.k1 = k1
    self.k2 = k2
    self.k3 = k3
    self.void = void
    self.alpha = alpha
    self.b1 = b1
    self.b2 = b2
    self.b3 = b3

  @classmethod
  def className(cls) -> str:
    return "SSPbrickUP"

  def create(self) -> int:
    OpenSeesXpy.element.SSPbrickUP(
      self.tag,
      self.nodeTags(),
      self.mat.tag,
      self.fBulk,
      self.fDen,
      self.k1,
      self.k2,
      self.k3,
      self.void,
      self.alpha,
      self.b1,
      self.b2,
      self.b3,
    )
    return self.tag

class CatenaryCable(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    iNode: int,
    jNode: int,
    weight: float,
    E: float,
    A: float,
    L0: float,
    alpha: float,
    temperature_change: float,
    rho: float,
    errorTol: float,
    Nsubsteps: int,
    massType: int,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a catenary cable element object.

    Args:
      iNode: end nodes (3 dof per node)
      jNode: end nodes (3 dof per node)
      weight: undefined
      E: elastic modulus of the cable material
      A: cross-sectional area of element
      L0: unstretched length of the cable
      alpha: coefficient of thermal expansion
      temperature_change: temperature change for the element
      rho: mass per unit length
      errorTol: allowed tolerance for within-element equilbrium (Newton-Rhapson iterations)
      Nsubsteps: number of within-element substeps into which equilibrium iterations are subdivided (not number of steps to convergence)
      massType: Mass matrix model to use (massType = 0 lumped mass matrix, massType = 1 rigid-body mass matrix (in development))
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.iNode = iNode
    self.jNode = jNode
    self.weight = weight
    self.E = E
    self.A = A
    self.L0 = L0
    self.alpha = alpha
    self.temperature_change = temperature_change
    self.rho = rho
    self.errorTol = errorTol
    self.Nsubsteps = Nsubsteps
    self.massType = massType

  @classmethod
  def className(cls) -> str:
    return "CatenaryCable"

  def create(self) -> int:
    OpenSeesXpy.element.CatenaryCable(
      self.tag,
      self.iNode,
      self.jNode,
      self.weight,
      self.E,
      self.A,
      self.L0,
      self.alpha,
      self.temperature_change,
      self.rho,
      self.errorTol,
      self.Nsubsteps,
      self.massType,
    )
    return self.tag

class SurfaceLoad(Element):
  def __init__(
    self,
    usage: EleUsage,
    geoSource: GeoObject,
    nodes: list[Node],
    p: float,
    doRayleigh: bool = True,
  ) -> None:
    """
    This command is used to construct a SurfaceLoad element object.

    Args:
      p: applied pressure loading normal to the surface, outward is positive, inward is negative
    """
    super().__init__(usage, geoSource, nodes, doRayleigh=doRayleigh)
    self.p = p

  @classmethod
  def className(cls) -> str:
    return "SurfaceLoad"

  def create(self) -> int:
    OpenSeesXpy.element.SurfaceLoad(
      self.tag,
      self.nodeTags(),
      self.p,
    )
    return self.tag
