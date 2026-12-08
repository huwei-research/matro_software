# MATRO solver

`matro.minimize(fun, x0)` minimizes an unconstrained scalar function from a finite starting vector of dimension at least two. MATRO uses NumPy and SciPy.

| Option | Behavior |
| --- | --- |
| `maxfev` | Maximum number of objective calls, including initialization and calls returning nonfinite values. Default 3000. |
| `initial_radius`, `final_radius` | Initial and final trust-region radii. Defaults are 1 and 1e-8. The final radius sets the requested spatial resolution. |
| `mode` | The default, `adaptive`, uses an ellipsoid derived from the model Hessian. Use `sphere` for full-interpolation NEWUOA with a Euclidean ball. |
| `callback` | Receives a copy of the evaluation number, point and value after each completed objective call. Exceptions propagate with the original cause. |
| `return_history` | Defaults to `True`. Set to `False` to omit the returned evaluation history and detailed metric diagnostics. The core still stores its evaluation journal during the run. |

The result contains the best finite observation (`x`, `fun`), the number of objective calls (`nfev`), and the termination status and message. Internal barriers handle nonfinite or very large positive values. The evaluation history records the original observations.

## Arithmetic backend

`math_backend="auto"` uses the reference arithmetic on Windows x86-64 and the platform math library elsewhere. The `reference` backend requires Windows x86-64 and executable memory for a 58-byte routine implementing paired sine and cosine. Use `portable` to use the platform math library on any supported system. Floating-point trajectories can differ between backends.

## Source and tests

The source distribution includes examples, tests, and the PDFO 2.2.0 reference routines. From its root, install the test dependencies with `python -m pip install ".[test]"` and run `python -m pytest tests`.
