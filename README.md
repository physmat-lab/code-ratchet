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

- **Empirical Lab Portal & 4K Benchmarks**: https://physmatlab.com/
- **Commercial Licensing & Custom GPU / Optics / AI Optimization**: `licensing@physmatlab.com`

## License

MIT — PhysMat Lab (`hello@physmatlab.com`)
---

## Hosted Zero-Login MCP, Base Mainnet x402 & Pro / Enterprise Suite

- **Connect Instant Remote MCP (Zero Login Free Tier)**: `https://api.physmatlab.com/mcp` — [Live Browser Sandbox & .mcp.json Setup](https://physmatlab.com/mcp.html?utm_source=github&utm_medium=readme&utm_campaign=code-ratchet)
- **Official Base Mainnet x402 Signal & Tool Manifest**: [`https://api.physmatlab.com/.well-known/x402.json`](https://api.physmatlab.com/.well-known/x402.json) (PayAI gasless EIP-3009 USDC, `.05–.25/call` + 5 free live samples at [`/qed/v1/sample/tomo`](https://api.physmatlab.com/qed/v1/sample/tomo))
- **Pro & Commercial Licensing**: [RatchetGuard Pro ($39/mo) · 4K PBR+SSS Studio Pack ($19–) · 5-Day GPU Roofline Audit ($3,500)](https://physmatlab.com/pricing.html?utm_source=github&utm_medium=readme&utm_campaign=code-ratchet) · [Enterprise NDA & Custom Pipelines](https://physmatlab.com/enterprise.html?utm_source=github&utm_medium=readme&utm_campaign=code-ratchet)