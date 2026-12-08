# MATRO

MATRO minimizes smooth scalar functions without derivatives, using quadratic interpolation and Hessian-derived ellipsoidal trust regions.

Install the [wheel](https://github.com/huwei-research/matro_software/releases/tag/v0.2.1) with `python -m pip install matro-0.2.1-py3-none-any.whl`, or run `python -m pip install .` from the source directory.

```python
from matro import minimize

def rosenbrock(x):
    return (1 - x[0])**2 + 100 * (x[1] - x[0]**2)**2

result = minimize(rosenbrock, [-1.2, 1.0], maxfev=1500)
print(result.x, result.fun, result.nfev)
```

The [solver guide](SOLVER.md) describes options and stopping criteria. The [algorithm and implementation guide](docs/README.md) describes the metric and model updates.

To reproduce Tables 1–2 and Figures 1–9, download the source distribution from the [release page](https://github.com/huwei-research/matro_software/releases/tag/v0.2.1) and follow the [reproduction guide](reproduction/README.md).

MATRO uses the [MIT license](LICENSE). The NEWUOA translation and bundled PDFO sources use the [BSD 3-Clause license](src/matro/_newuoa/LICENSE.txt).
