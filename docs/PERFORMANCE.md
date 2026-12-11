# Performance and reproducibility

The architecture generates aggregates once during build, then uses native DOM and SVG in the browser. The standard-library pipeline reads no original dataset and needs no runtime Python server. This is a lightweight design, not a demonstrated improvement over the supplied notebooks.

## Measured baseline

Exact checkpoint: 7afc77d973a4a508300035bc4f15e0376e2b2084, [CI run 48825493099](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48825493099).

| Python | Repeats | Median generation | Peak traced bytes | JSON bytes |
|---|---:|---:|---:|---:|
| 3.11.18 | 7 | 22.738 ms | 2,179,932 | 46,681 |
| 3.12.16 | 7 | 24.189 ms | 2,115,657 | 46,681 |

Both reports were generated from 6,053 fictional input rows. Both produced SHA-256 `157ae9177d049c83a4975f5cc7ae24622f50d240d3e40e1c6bfb498fd380dac1`. The benchmark checks repeated byte equality and records median elapsed time and tracemalloc peak. Peak traced allocation is not operating-system RSS; timings are CI-specific and are not throughput, browser rendering or large-data performance claims.

## Repeat the benchmark

```sh
python scripts/benchmark.py
```

Compare exact report hash and fixture size before comparing timings. CI runs the benchmark on both tested Python versions without a timing threshold. Changes to rounding or synthetic generation should explain any intentional hash change. No original CSVs or personal records are required.
