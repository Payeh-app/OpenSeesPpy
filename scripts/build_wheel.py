"""Build OpenSeesPpy pip wheel from src/OpenSeesPpy + OpenSeesP compiled extension."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG_DIR = os.path.join(REPO_ROOT, "src", "OpenSeesPpy")
DIST_DIR = os.path.join(REPO_ROOT, "dist")
OPENSEESP_PYD = os.path.abspath(
  os.path.join(REPO_ROOT, "..", "OpenSeesP", "Win64", "proj", "openSeesPy", "aes", "OpenSeesPpy", "OpenSeesP_312.pyd")
)


def stage_binary() -> None:
  if os.path.isfile(OPENSEESP_PYD):
    shutil.copy2(OPENSEESP_PYD, os.path.join(PKG_DIR, "OpenSeesP_312.pyd"))
    print(f"Refreshed OpenSeesP_312.pyd from {OPENSEESP_PYD}")
  elif not os.path.isfile(os.path.join(PKG_DIR, "OpenSeesP_312.pyd")):
    raise FileNotFoundError("Missing OpenSeesP_312.pyd in src/OpenSeesPpy and OpenSeesP build output")


def build_wheel() -> str:
  os.makedirs(DIST_DIR, exist_ok=True)
  for f in os.listdir(DIST_DIR):
    if f.endswith(".whl"):
      os.remove(os.path.join(DIST_DIR, f))

  cmd = [
    sys.executable,
    "-m",
    "pip",
    "wheel",
    "--no-build-isolation",
    "--no-deps",
    "--wheel-dir",
    DIST_DIR,
    REPO_ROOT,
  ]
  subprocess.run(cmd, check=True)
  whls = [f for f in os.listdir(DIST_DIR) if f.endswith(".whl")]
  if not whls:
    raise RuntimeError("No wheel produced in dist/")
  whl_path = os.path.join(DIST_DIR, whls[0])
  print(f"Built wheel: {whl_path} ({os.path.getsize(whl_path):,} bytes)")
  return whl_path


if __name__ == "__main__":
  stage_binary()
  build_wheel()
