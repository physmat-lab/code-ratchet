# code-ratchet

Zero-dependency Python AST anti-regression ratchet built for AI-assisted repositories.

## Why?

When coding agents iterate quickly, subtle silent regressions creep in:
- Trivial fake tests (`assert True`, `assert 1 == 1`, empty `pass` tests)
- Silent exception swallowing (`except: pass`)
- Circular import tangles (Tarjan SCC cycles)
- Runaway nesting depth & quietly deleted real unit tests

`code-ratchet` locks your clean repository metrics into a monotonic `ratchet_hwm.json` ledger—metrics may only improve or hold steady; any regression fails CI immediately.

## Quick Start

```bash
pip install -e .

# 1. Lock your current clean baseline
code-ratchet . --init

# 2. Enforce zero-regression in CI or pre-commit
code-ratchet . --check
```

## Live Showcase & Licensing

- **Empirical Lab Portal & 4K Benchmarks**: https://physmat-lab.github.io/
- **Commercial Licensing & Custom GPU / Optics / AI Optimization**: `fanmo2004@outlook.com`

## License

MIT — MoFan · PhysMat Lab (`fanmo2004@outlook.com`)
