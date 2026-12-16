# OpenSeesPpy

**OpenSeesPpy** is the official Python wrapper, typed command layer, and object-oriented finite-element / structural-modeling library for **[OpenSeesP](https://github.com/Payeh-app/OpenSeesP)** — an OpenSees C++ customization optimized for performance-based seismic analysis and structural design.

---

## Key Features

### 1. Cross-Platform Native Binary Loader (`_binary.py`)
- Automatically resolves and loads the compiled `OpenSeesP` C++ Python extension matching the active interpreter:
  - **Windows x64**: `OpenSeesP_312.pyd`, `OpenSeesP_313.pyd`, `OpenSeesP_314.pyd`
  - **Linux x86_64**: `OpenSeesP_312.cpython-312-x86_64-linux-gnu.so`, `OpenSeesP_313...so`, `OpenSeesP_314...so`
- Supports Python **3.12 – 3.14** (64-bit) with clean diagnostics if an unsupported interpreter or platform is used.

### 2. Core Command Wrapper & Logging (`OpenSeesPpy`, `Model`, `common`)
- Drop-in Python API (`OpenSeesPpy` / `opp`) wrapping all `OpenSeesP` model-building, material, element, constraint, load, recorder, and analysis commands.
- **Command Logging (`LogType`)**: Built-in `cmndsLog` recording (`LogType.File`, `LogType.Stdout`, etc.) that emits standalone, human-readable, reproducible Python scripts directly from any analysis run.
- **Unit & Coordinate Enumerations**: Strongly-typed `DirType` (`X`, `Y`, `Z`), `LengthUnit`, `ForceUnit`, and `Units` / `UnitsItem` helpers for consistent SI (`N_M`) and imperial workflows.
- **Diagnostics (`OpenSeesMessageTracker`)**: Captures OpenSees solver warnings, convergence diagnostics, and `OpenSeesP.OpenSeesError` exceptions cleanly in Python.

### 3. Typed Command & Extension Layer (`OpenSeesXpy` & `commands/`)
- `OpenSeesXpy`: Strongly-typed, structured Python interface over `OpenSeesP` commands with dedicated sub-modules:
  - `uniaxial_material_commands` & `uniaxial_extension_commands` (including **`GeneralizedIMK`** / `SmoothIMK` backbone validation via `generalizedimk_args.py`)
  - `nd_material_commands`, `section_commands`, `beam_integration_commands`
  - `element_commands`, `block_commands`, `geom_transf_commands`, `friction_model_commands`
  - `time_series_commands`, `pattern_commands`, `load_commands`, `recorder_commands`

### 4. Object-Oriented Structural Modeling Layer (`opx/`)
- Full object-oriented FE & geometry graph (`opx.feModel`, `opx.geoModel`, `opx.geo`, `opx.bim`):
  - **Nodes, Masses & Constraints**: `opx.nodes`, `opx.mass`, `opx.constraints` (`rigidDiaphragm`, `equalDOF`, `fix`)
  - **Materials & Sections**: `opx.materials`, `opx.uniaxialMaterials`, `opx.uniaxial_extensions`, `opx.nDMaterials`, `opx.sections`, `opx.fiberSection`
  - **Elements & Transformations**: `opx.elements`, `opx.geomTransf`, `opx.beamIntegration`, `opx.block`, `opx.frictionModels`
  - **Loads, Damping & Analysis**: `opx.timeSeries`, `opx.patterns`, `opx.loads`, `opx.rayleigh`, `opx.analysis`, `opx.recorders`, `opx.response`, `opx.region`
  - **Vector & Dimension Utilities**: `opx.types.vector`, `opx.modelDmnsn`, `opx.meshLoc`

---

## Installation

### From Prebuilt Wheel (Recommended)
```bash
pip install openseesppy-0.1.7-cp312-cp312-win_amd64.whl
```

### Build Wheel from Source
Ensure `OpenSeesP_312.pyd` (built from `OpenSeesP`) is present in `src/OpenSeesPpy/` (or in sibling `../OpenSeesP/Win64/proj/openSeesPy/aes/OpenSeesPpy/`), then run:
```bash
python scripts/build_wheel.py
```
This produces the installable `.whl` inside `dist/`.

---

## Quick Start (Standalone `cmndsLog` Execution)

```python
from OpenSeesPpy import DirType, OpenSeesPpy as opp

opp.model("Basic", "-ndm", 3, "-ndf", 6)
opp.upDir(DirType.Z)

opp.node(1, 0.0, 0.0, 0.0)
opp.fix(1, 1, 1, 1, 1, 1, 1)

opp.uniaxialMaterial("Elastic", 1, 2.0e11)
print("OpenSeesPpy ready!")
```

---

## Repository Layout

```text
OpenSeesPpy/
├── pyproject.toml
├── setup.py
├── LICENSE
├── README.md
├── scripts/
│   └── build_wheel.py
└── src/
    └── OpenSeesPpy/
        ├── __init__.py
        ├── _binary.py
        ├── OpenSeesPpy.py
        ├── OpenSeesXpy.py
        ├── common.py
        ├── generalizedimk_args.py
        ├── OpenSeesP_312.pyd
        ├── commands/
        └── opx/
```

## License

MIT License — see [LICENSE](LICENSE).
