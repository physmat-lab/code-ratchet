<div align="center">

# code-ratchet

**Zero-Dependency Python AST Guardrail Blocking AI Coding Agent Fake Tests, Swallowed Exceptions & Silent Test Weakening**

[![PyPI](https://img.shields.io/badge/PyPI-pip_install_code--ratchet-0E0E0E?style=for-the-badge&logo=pypi&logoColor=5EEAD4)](https://pypi.org/project/code-ratchet/)
[![MCP Ready](https://img.shields.io/badge/Remote_MCP-17_Tools_Zero--Login-0E0E0E?style=for-the-badge&logo=cloudflare&logoColor=E5C185)](https://physmatlab.com/mcp.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-0E0E0E?style=for-the-badge&logoColor=FAFAFA)](./LICENSE)

</div>

<p align="center">
  <img src="https://physmatlab.com/assets/hero/hero_mcp_monolith.jpg" alt="code-ratchet Deterministic AST Guardrail" width="100%" />
</p>

## What It Catches Deterministically (Zero LLM · Zero Regex)

Autonomous coding agents frequently bypass failing CI suites by inserting `assert True`, `assert 1 == 1`, `pytest.mark.skip`, or `except Exception: pass`. `code-ratchet` parses pure Python AST in milliseconds and fails CI before fake green tests merge.

| Rule | Pattern Blocked | Exit Behavior |
| :--- | :--- | :--- |
| `CR-001` | Tautological assertions (`assert True`, `assert 1 == 1`) | Hard CI Fail |
| `CR-002` | Silent exception swallowing (`except: pass`, `except Exception: pass`) | Hard CI Fail |
| `CR-003` | Unjustified test skips & empty test bodies | Hard CI Fail |
| `CR-004` | Monotonic complexity / nesting ratchet regression | Hard CI Fail |

## 10-Second Quickstart

```bash
pip install code-ratchet
code-ratchet check .
```

Or wire directly into Cursor / Claude Code via our zero-login hosted MCP (`audit_code_ratchet`):

```json
{ "mcpServers": { "physmat-guardrails": { "type": "streamable-http", "url": "https://api.physmatlab.com/mcp" } } }
```

---

### Part of the PhysMat Lab Open-Core Ecosystem

- **Interactive Web Sandbox**: [Test Code & Solidity Guardrails in Browser](https://physmatlab.com/workbench.html)
- **Zero-Login 17-Tool MCP**: `https://api.physmatlab.com/mcp` ([Setup Guide](https://physmatlab.com/mcp.html))
- **Engineering Benchmarks & Journal**: [physmatlab.com/blog.html](https://physmatlab.com/blog.html)
- **Support & Commercial Licensing**: `hello@physmatlab.com` · `licensing@physmatlab.com`
