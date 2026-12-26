# PhysMat Lab MCP & x402 — Automated AI Agent Installation Guide (`llms-install.md`)

> Designed for **Cline**, **Cursor**, **Claude Code**, **Windsurf**, **VS Code**, and autonomous AI agents. Zero local build, zero OAuth, zero API key required for free single-call diagnostics.

## 1. Hosted Streamable HTTP MCP Server (Recommended — Zero Local Process Risk)

- **Endpoint**: `https://api.physmatlab.com/mcp`
- **Transport**: Streamable HTTP (`2025-03-26`, JSON-RPC 2.0)
- **Registry ID**: `io.github.physmat-lab/physmat-lab-mcp` (Official MCP Registry & Glama Verified 100% Uptime)
- **Tools (13)**:
  - `audit_code_ratchet` — Catch AI agent fake assertions (`assert True`, `except: pass`, silent skips)
  - `compress_traceback` — Strip vendor stack frames (~90% LLM token savings)
  - `estimate_gpu_roofline` — Empirical RTX 4090 / A100 / H100 bandwidth wall & cloud waste calculator
  - `verify_deliverable_guardrail` — Deterministic WASM32 code, Solidity math (`div-before-mul`), prediction-clause & Stokes physics verifier
  - Plus 9 WishEngine verifiable proof-ledger & license tools

### Drop-in Configuration (`.mcp.json` / `cline_mcp_settings.json` / Cursor / VS Code)

```json
{
  "mcpServers": {
    "physmat-guardrails": {
      "type": "streamable-http",
      "url": "https://api.physmatlab.com/mcp"
    }
  }
}
```

### 1-Click IDE Deep Links

- **Cursor**: `cursor://anysphere.cursor-deeplink/mcp/install?name=physmat-guardrails&config=eyJ1cmwiOiJodHRwczovL2FwaS5waHlzbWF0bGFiLmNvbS9tY3AifQ==`
- **VS Code**: `vscode:mcp/install?%7B%22name%22%3A%22physmat-guardrails%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.physmatlab.com%2Fmcp%22%7D`

### Optional Pro Key or Machine-Native Base USDC x402 Settlement

- Free single-call tier works with **zero headers**.
- For unlimited batch calls (`20` logs / `25` files per call), pass `Authorization: Bearer PML-PRO-...` (`$39/mo` at https://physmatlab.com/pricing.html) OR pay `$0.05` Base Mainnet USDC per call via HTTP 402 `X-PAYMENT` (`https://api.physmatlab.com/.well-known/x402.json`).

## 2. Optional Zero-Install Python CLI Tools (PyPI `v0.1.2`, MIT)

```bash
uvx code-ratchet check .
uvx gpu-roofline-probe --gpu h100-sxm
pip install code-ratchet gpu-roofline-probe ai-err-slim
```

## 3. Machine Discovery & Verification Links

- **Interactive Scalar API Playground**: https://physmatlab.com/docs.html
- **x402 Bazaar Discovery Manifest (11 Paid Base USDC Routes)**: https://api.physmatlab.com/.well-known/x402.json
- **A2A Agent Discovery Card**: https://api.physmatlab.com/.well-known/agent-card.json
- **OpenAPI 3.1 Specs**: https://api.physmatlab.com/openapi.json | https://fast-intel-edge.physmatlab.workers.dev/openapi.json
- **5 Free Live QED Samples (`HTTP 200`)**: `https://api.physmatlab.com/qed/v1/sample/{tomo,magnet,funding,sports,security}`
