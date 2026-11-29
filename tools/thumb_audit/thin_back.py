# Scratch wrapper: run tools/geometry_check_variant.py with wall_back_more_mm allowed below 0 (shell stays >= 1.32 mm).
import inspect, runpy, sys
ROOT = "/Volumes/Projects_SS/Parametric_alto_C_Ocarina"
sys.path.insert(0, ROOT)
from ocarina_addon import shell_edit as se
src = inspect.getsource(se._uneven_of)
assert "b < 0 or" in src
exec(src.replace("b < 0 or", "wall + b < 1.32 or"), se.__dict__)
runpy.run_path(ROOT + "/tools/geometry_check_variant.py", run_name="__main__")
