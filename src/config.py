from pathlib import Path
import sys

script_path = Path(__file__).resolve()

project_root = script_path.parent 

if str(project_root) not in sys.path:
    sys.path.append(str(project_root))
    print(f"[INFO] Added project root to path: {project_root}")

REPO_DIR_NAME = "SuperGluePretrainedNetwork"
external_dir = project_root / "external"
repo_dir = external_dir / REPO_DIR_NAME

data_dir = project_root / "data" / "final"
output_dir = project_root / "outputs"