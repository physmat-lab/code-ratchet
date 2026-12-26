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
pip install code-ratchet

# 1. Lock your current clean baseline
code-ratchet . --init

# 2. Enforce zero-regression in CI or pre-commit
code-ratchet . --check
```

## Instant Zero-Login MCP &amp; Team CI Guardrails

Connect `code-ratchet` directly to **Cursor, VS Code, Claude Code, or Windsurf** in 15 seconds (free single-call tier requires zero login):

- **Live Browser Sandbox &amp; 1-Click IDE Install**: https://physmatlab.com/mcp.html
- **Scalar OpenAPI 3.1 Playground**: https://physmatlab.com/docs.html
- **GitHub Action PR Gate**: `uses: physmat-lab/mirror-guardrail-action@v1.0.0`
- **Batch Team Tier**: $9 One-Time Starter (200 batch calls, no subscription) or $39/mo RatchetGuard Pro
- **Enterprise &amp; Custom Optimization**: `licensing@physmatlab.com`

## License

MIT — PhysMat Lab (`hello@physmatlab.com`)
