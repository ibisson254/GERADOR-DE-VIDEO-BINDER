"""Ponte para ../arte_folhas_v1/lib.py (funções de desenho partilhadas; o compor_sep.py faz `from lib import *`)."""
import importlib.util as _u, os as _os
_spec = _u.spec_from_file_location('_lib_v1', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'arte_folhas_v1', 'lib.py'))
_m = _u.module_from_spec(_spec); _spec.loader.exec_module(_m)
globals().update({k: v for k, v in vars(_m).items() if not k.startswith('__')})
