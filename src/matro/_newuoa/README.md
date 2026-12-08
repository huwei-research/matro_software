# NEWUOA numerical core

MATRO uses a scalar Python translation of M. J. D. Powell’s NEWUOA from PDFO 2.2.0. It preserves the Fortran operation order and adds a callback at label 100 of `NEWUOB` for updating the trust-region metric.

The Windows x86-64 reference backend uses a local x87 `FSINCOS` routine to match the paired trigonometric operations in the reference gfortran build. The portable backend uses Python’s platform math library. See `x87_math.py` for the backend implementation.

To regenerate `generated.py` and its source map, run `python generate.py` from this directory. The six original routines are in [reference_source](reference_source), and [source_map.json](source_map.json) maps translated instructions to the Fortran statements. The source and translation are distributed under the [BSD 3-Clause license](LICENSE.txt).
