"""Numerical screening via the existing C++ n=7 scorer, separate from exact proof."""
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.append(str(Path(__file__).resolve().parents[1]/'search'))
from probe import batch,full,np
known='3456210 2456310 2356410 3456120 3465210 3564210 4563210 3465120'.split()
