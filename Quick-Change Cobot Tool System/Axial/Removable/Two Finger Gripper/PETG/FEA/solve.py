# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["gmsh==4.15.2","numpy>=2","scipy==1.18.1","matplotlib","meshio","pypardiso"]
# ///
"""Linear static PETG screening study. Units are N, mm, MPa, radians."""
from pathlib import Path
import os, sys
HERE=Path(__file__).resolve().parent
os.environ.update(OMP_NUM_THREADS='5',MKL_NUM_THREADS='5',OPENBLAS_NUM_THREADS='1')
if os.name=='nt':
    for m in Path(sys.prefix).rglob('mkl_rt*.dll'):
        os.environ['PYPARDISO_MKL_RT']=str(m)
        dll_path=os.add_dll_directory(str(m.parent))
        break

import numpy as np
import scipy.sparse as sp
import gmsh
from pypardiso import PyPardisoSolver
if __name__=='__main__':
    from results import tables,cases
    from plots import maps,compare
    from model import condense,cache
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--reuse',action='store_true',help='Reuse local condensed components if CAD, material and boundary conditions are unchanged.')
    args=ap.parse_args()
    levels=[1.65,1.15,.85]
    for h in levels:
        for tag in ['Drive','Driven','Outer','Jaw','Bridge','T_Drive','T_Driven','T_Outer','Palm']:
            condense(tag,h,PyPardisoSolver,refresh=not args.reuse)
    tables(levels)
    models=cases(levels[-1])
    compare(levels[-1],models)
    maps(levels[-1],models)
