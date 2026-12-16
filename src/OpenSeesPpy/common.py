# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/common.py.md
from __future__ import annotations

import os
from enum import Enum
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
  from .opx.types.vector import Vector


class LogType(Enum):
  python = "python"
  tcl = "tcl"


class DirType(Enum):
  X = "X"
  Y = "Y"
  Z = "Z"

  def toVec(self) -> "Vector":
    from .opx.types.vector import Vector

    if self == DirType.X:
      return Vector(1.0, 0.0, 0.0)
    if self == DirType.Y:
      return Vector(0.0, 1.0, 0.0)
    return Vector(0.0, 0.0, 1.0)


class LengthUnit(Enum):
  M = "M"
  CM = "CM"
  MM = "MM"
  FT = "FT"
  IN = "IN"


class ForceUnit(Enum):
  N = "N"
  KN = "KN"
  KGF = "KGF"
  LBF = "LBF"
  KIP = "KIP"


class UnitsItem(Enum):
  N_M = "N-M"
  N_MM = "N-MM"
  N_CM = "N-CM"
  N_IN = "N-IN"
  N_FT = "N-FT"
  KN_M = "kN-M"
  KN_MM = "kN-MM"
  KN_CM = "kN-CM"
  KN_IN = "kN-IN"
  KN_FT = "kN-FT"
  KGF_CM = "KGF-CM"
  KGF_M = "KGF-M"
  KGF_MM = "KGF-MM"
  KGF_IN = "KGF-IN"
  KGF_FT = "KGF-FT"
  LBF_FT = "LBF-FT"
  LBF_IN = "LBF-IN"
  LBF_CM = "LBF-CM"
  LBF_MM = "LBF-MM"
  LBF_M = "LBF-M"
  KIP_FT = "KIP-FT"
  KIP_IN = "KIP-IN"
  KIP_CM = "KIP-CM"
  KIP_MM = "KIP-MM"
  KIP_M = "KIP-M"

  @property
  def force_unit(self) -> ForceUnit:
    return ForceUnit[self.value.split("-")[0].upper()]

  @property
  def length_unit(self) -> LengthUnit:
    return LengthUnit[self.value.split("-")[1].upper()]

  @staticmethod
  def getForce(item: "UnitsItem") -> ForceUnit:
    return item.force_unit

  @staticmethod
  def getLength(item: "UnitsItem") -> LengthUnit:
    return item.length_unit

  def to_stress_units(self) -> float:
    """Factor converting SI stress (Pa) to model stress units.
    sigma_model = sigma_SI * to_stress_units
    """
    l_m = _LENGTH_TO_METERS[self.length_unit]
    f_n = _FORCE_TO_N[self.force_unit]
    return (l_m * l_m) / f_n

  def to_length_units(self) -> float:
    """Factor converting SI length (m) to model length units."""
    return 1.0 / _LENGTH_TO_METERS[self.length_unit]

  def to_force_units(self) -> float:
    """Factor converting SI force (N) to model force units."""
    return 1.0 / _FORCE_TO_N[self.force_unit]

  def to_mass_units(self) -> float:
    """Factor converting SI mass (kg) to model mass units."""
    return _LENGTH_TO_METERS[self.length_unit] / _FORCE_TO_N[self.force_unit]

  def to_pa(self, stress_model: float) -> float:
    """Convert stress from model units to Pa (N/m^2)."""
    return float(stress_model) / self.to_stress_units()

  def from_pa(self, stress_pa: float) -> float:
    """Convert stress from Pa (N/m^2) to model units."""
    return float(stress_pa) * self.to_stress_units()

  def to_mpa(self, stress_model: float) -> float:
    """Convert stress from model units to MPa."""
    return self.to_pa(stress_model) / 1.0e6

  def from_mpa(self, stress_mpa: float) -> float:
    """Convert stress from MPa to model units."""
    return self.from_pa(float(stress_mpa) * 1.0e6)

  def to_meters(self, length_model: float) -> float:
    """Convert length from model units to meters."""
    return float(length_model) * _LENGTH_TO_METERS[self.length_unit]

  def from_meters(self, length_m: float) -> float:
    """Convert length from meters to model units."""
    return float(length_m) * self.to_length_units()

  def to_newtons(self, force_model: float) -> float:
    """Convert force from model units to Newtons."""
    return float(force_model) * _FORCE_TO_N[self.force_unit]

  def from_newtons(self, force_n: float) -> float:
    """Convert force from Newtons to model units."""
    return float(force_n) * self.to_force_units()


Units = UnitsItem


_LENGTH_TO_METERS: dict[LengthUnit, float] = {
  LengthUnit.M: 1.0,
  LengthUnit.CM: 0.01,
  LengthUnit.MM: 0.001,
  LengthUnit.FT: 0.3048,
  LengthUnit.IN: 0.0254,
}

_FORCE_TO_N: dict[ForceUnit, float] = {
  ForceUnit.N: 1.0,
  ForceUnit.KN: 1000.0,
  ForceUnit.KGF: 9.81,
  ForceUnit.LBF: 4.44822,
  ForceUnit.KIP: 4448.22,
}


class OpenSeesCommon:
  cmndsLog: Any = None
  echoCommands = False
  BlockStarted = False
  format = LogType.python
  inLineComment = ""
  log_import_line = ""
  log_alias = "opp"

  @classmethod
  def tagNextCommand(cls, cmnt: str) -> None:
    cls.inLineComment = cmnt

  @classmethod
  def _is_number(cls, val: Any) -> bool:
    try:
      float(val)
      return True
    except (TypeError, ValueError):
      return False

  @classmethod
  def _format_arg(cls, arg: Any) -> str:
    if isinstance(arg, str) and not cls._is_number(arg):
      return f"'{arg}'"
    if isinstance(arg, float):
      # ≥5 significant digits; keep small analyze dt visible (not 0.00000)
      return format(arg, ".5g")
    return str(arg)

  @classmethod
  def logLine(
    cls,
    command: str,
    args: Any = (),
    hasBlock: bool = False,
    inBlock: bool = False,
  ) -> None:
    if not cls.cmndsLog:
      return

    if not isinstance(args, (list, tuple)):
      args = [args]
    formatted_args = [cls._format_arg(arg) for arg in args]

    if cls.format == LogType.tcl:
      line = f"{command} {' '.join(formatted_args)}"
    else:
      line = f"{cls.log_alias}.{command}({', '.join(formatted_args)})"

    if (not inBlock) and cls.BlockStarted:
      if cls.format == LogType.tcl:
        cls.cmndsLog.write("}\n")
        if cls.echoCommands:
          print("}\n")
      cls.BlockStarted = False

    if cls.BlockStarted and cls.format == LogType.tcl:
      line = f"\t{line}"

    cls.cmndsLog.write(line)
    if cls.echoCommands:
      print(line)

    if hasBlock and not cls.BlockStarted:
      cls.BlockStarted = True
      if cls.format == LogType.tcl:
        cls.cmndsLog.write(" {\n")
        if cls.echoCommands:
          print(" {\n")

    if cls.inLineComment:
      cls.cmndsLog.write(f"\t#{cls.inLineComment}")
      cls.inLineComment = ""

    cls.cmndsLog.write("\n")
    if cls.echoCommands:
      print("\n")
    cls.cmndsLog.flush()

  @classmethod
  def logComment(cls, text: str) -> None:
    """Append ``#<text>`` to the open command log (no reopen / truncate)."""
    if not text or cls.cmndsLog is None:
      return
    line = text if text.startswith("#") else f"#{text}"
    cls.cmndsLog.write(f"{line}\n")
    cls.cmndsLog.flush()

  @classmethod
  def closeLog(cls) -> None:
    """Flush and close the active command log handle, if any."""
    if cls.cmndsLog is not None:
      try:
        cls.cmndsLog.flush()
      finally:
        cls.cmndsLog.close()
        cls.cmndsLog = None

  @classmethod
  def logCommands(
    cls,
    filename: str = "",
    comment: str = "",
    echo: bool = False,
    format: LogType = LogType.python,
  ) -> None:
    if echo:
      cls.echoCommands = True
    cls.format = format

    # Mid-run timing comments: append only when the log is already open and no
    # new filename was requested (avoids truncating cmndsLog_l4.py).
    if comment and not filename and cls.cmndsLog is not None:
      cls.logComment(comment)
      return

    if filename or comment:
      if not filename:
        filename = "commandsLog.py"
      cls.closeLog()
      parent_dir = os.path.dirname(os.path.abspath(filename))
      if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)
      cls.cmndsLog = open(filename, "w")
      if cls.format == LogType.python and cls.log_import_line:
        cls.cmndsLog.write(f"{cls.log_import_line}\n")
        cls.cmndsLog.flush()

    if comment and cls.cmndsLog:
      cls.cmndsLog.write(f"#{comment}\n")
      cls.cmndsLog.flush()
