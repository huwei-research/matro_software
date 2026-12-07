# Computational materials

The [v0.2.0 source release](https://github.com/huwei-research/matro_software/releases/tag/v0.2.0) reproduces Tables 1–2 and Figures 1–9 in manuscript v19.0 of
*Metric-Aware Trust Regions for Derivative-Free Optimization with Full
Quadratic Interpolation*, by Wei Hu, Pengcheng Xie, Ya-Xiang Yuan and Li Zhang.

We selected 147 test instances across several classes of objective functions.
Twenty starts per instance give 2940 paired tasks.
The archive includes the final inputs, the four target records for each of
17640 runs, the data for the fixed-model example, and the plotting inputs.

## Reproduce the tables and figures

Use Python 3.13 for the tested environment. From this directory run

```sh
python -m pip install -r data/requirements_figures.txt scipy==1.16.1
python -X utf8 data/verify_data.py
python -X utf8 statistics/analyze_statistics.py
python -X utf8 data/fixed_state_reconstruction.py --output fixed_state_recheck.json
python -X utf8 figures/redraw_figures.py
```

- Table 1 uses the success rates and mean normalized capped counts in
  `statistics/table_paired_summary.tex`. The statistical analysis reads saved
  target hits and evaluation budgets.
- Table 2 uses the results for the disk and the ellipse in
  `fixed_state_recheck.json`. Divide the ellipse value by the disk value
  before rounding to obtain the last column.
- The nine manuscript PDFs are written to `figures/`. Figure 2 uses the stated quadratic and trust-region radius. The other figures use the supplied plot data. The plotting fonts are included.

| Figure | Output PDF |
| --- | --- |
| 1 | interpolation_coverage.pdf |
| 2 | quadratic_level_set.pdf |
| 3 | data_profiles.pdf |
| 4 | performance_profiles.pdf |
| 5 | descent_nine.pdf |
| 6 | anisotropy_success.pdf |
| 7 | anisotropy_budget_linear.pdf |
| 8 | shape_descent.pdf |
| 9 | four_trajectories.pdf |

See [data](data/README.md) for the files, [statistics](statistics/README.md)
for the calculations, and [the experimental protocol](../docs/experiments.md)
for the settings and interpretation. The [manifest](source_manifest.json)
lists the files in this reproduction package with their sizes and SHA-256 hashes.
