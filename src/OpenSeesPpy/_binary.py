# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/_binary.py.md
from __future__ import annotations

import importlib
import importlib.machinery
import importlib.util
import sys
from pathlib import Path
from types import ModuleType

_SUPPORTED_MSG = (
  "OpenSeesPpy supports Python 3.12-3.14 on Windows x64 or Linux x86_64."
)


def _is_windows() -> bool:
  return sys.platform.startswith("win")


def _is_linux() -> bool:
  return sys.platform.startswith("linux")


def _binary_basename_for_runtime() -> str:
  """
  Returns the extension module basename (without package prefix) that matches
  the running interpreter, e.g. "OpenSeesP_313".
  """
  major, minor = sys.version_info[:2]
  if major != 3:
    raise RuntimeError(_SUPPORTED_MSG)
  if minor == 12:
    return "OpenSeesP_312"
  if minor == 13:
    return "OpenSeesP_313"
  if minor == 14:
    return "OpenSeesP_314"
  raise RuntimeError(_SUPPORTED_MSG)


def _extension_filename(basename: str) -> str:
  """Filename of the extension module for the current OS."""
  if _is_windows():
    return f"{basename}.pyd"
  if _is_linux():
    # basename is OpenSeesP_312 -> tagged so uses 312
    ver = basename.rsplit("_", 1)[-1]
    return f"{basename}.cpython-{ver}-x86_64-linux-gnu.so"
  raise RuntimeError(_SUPPORTED_MSG)


def _prebuilt_roots() -> list[Path]:
  """Candidate roots that may contain ``prebuilt/<plat>/cp3xx/…``.

  Layout A lives at ``aes/OpenSeesPpy/`` so aes-root ``prebuilt/`` is primary.
  Also accept package-local and monorepo-root prebuilt trees, plus
  ``OPENSEESHPY_PREBUILT`` (the directory that *contains* ``prebuilt`` or *is* it).
  """
  pkg = Path(__file__).resolve().parent  # …/aes/OpenSeesPpy
  aes_root = pkg.parent
  mono_root = aes_root.parent
  roots: list[Path] = []
  env = ( __import__("os").environ.get("OPENSEESHPY_PREBUILT") or "").strip()
  if env:
    env_p = Path(env).resolve()
    roots.append(env_p)
    if env_p.name != "prebuilt":
      roots.append(env_p / "prebuilt")
  roots.extend(
    [
      pkg / "prebuilt",
      aes_root / "prebuilt",
      mono_root / "prebuilt",
    ]
  )
  # de-dupe preserving order
  seen: set[Path] = set()
  out: list[Path] = []
  for r in roots:
    if r not in seen:
      seen.add(r)
      out.append(r)
  return out


def _prebuilt_path(basename: str) -> Path:
  """
  Preferred layout (in-tree under aes):
    aes/prebuilt/win_amd64/cp3xx/OpenSeesP_3xx.pyd
    aes/prebuilt/linux_x86_64/cp3xx/OpenSeesP_3xx.cpython-3xx-x86_64-linux-gnu.so
  """
  cp_tag = f"cp3{basename[-2:]}"
  if _is_windows():
    plat = "win_amd64"
  elif _is_linux():
    plat = "linux_x86_64"
  else:
    raise RuntimeError(_SUPPORTED_MSG)
  rel = Path("prebuilt") / plat / cp_tag / _extension_filename(basename)
  # When root already ends with prebuilt/, use plat/... only
  candidates: list[Path] = []
  for root in _prebuilt_roots():
    if root.name == "prebuilt":
      candidates.append(root / plat / cp_tag / _extension_filename(basename))
    else:
      candidates.append(root / rel if root.name != "prebuilt" else root / plat / cp_tag / _extension_filename(basename))
      candidates.append(root / plat / cp_tag / _extension_filename(basename))
  for path in candidates:
    if path.exists():
      return path
  # Stable error path: aes/prebuilt/...
  return Path(__file__).resolve().parent.parent / "prebuilt" / plat / cp_tag / _extension_filename(basename)


def _load_extension_from_prebuilt(module_qualname: str, basename: str) -> ModuleType:
  binary_path = _prebuilt_path(basename)
  if not binary_path.exists():
    raise ModuleNotFoundError(
      f"Missing binary module '{basename}'. Expected at: {binary_path}"
    )

  loader = importlib.machinery.ExtensionFileLoader(module_qualname, str(binary_path))
  spec = importlib.util.spec_from_file_location(
    module_qualname, str(binary_path), loader=loader
  )
  if spec is None or spec.loader is None:
    raise ImportError(f"Failed to create import spec for: {binary_path}")
  module = importlib.util.module_from_spec(spec)
  sys.modules[module_qualname] = module
  spec.loader.exec_module(module)  # type: ignore[union-attr]
  return module


def import_ops() -> ModuleType:
  """
  Import and return the correct OpenSeesP extension module for this Python version.

  - In wheels/installations: imports from inside the package (OpenSeesPpy/OpenSeesP_3xx.*)
  - In the source repo: falls back to loading from prebuilt/ if src/ has no binary
  """
  basename = _binary_basename_for_runtime()
  module_qualname = f"{__package__}.{basename}"
  pkg_dir = Path(__file__).resolve().parent

  if _is_windows() and hasattr(__import__("os"), "add_dll_directory"):
    try:
      __import__("os").add_dll_directory(str(pkg_dir))
    except (OSError, ValueError):
      pass

  try:
    return importlib.import_module(module_qualname)
  except ModuleNotFoundError as err:
    in_pkg = pkg_dir / _extension_filename(basename)
    if in_pkg.is_file():
      loader = importlib.machinery.ExtensionFileLoader(module_qualname, str(in_pkg))
      spec = importlib.util.spec_from_file_location(module_qualname, str(in_pkg), loader=loader)
      if spec is not None and spec.loader is not None:
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_qualname] = module
        spec.loader.exec_module(module)
        return module
      raise ImportError(f"Cannot create spec for in-package binary {in_pkg}: {err}") from err
    # Dev/repo fallback (when src/OpenSeesPpy has no extension binary)
    return _load_extension_from_prebuilt(module_qualname, basename)
