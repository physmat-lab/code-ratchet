"""Pure Python AST static analyzer: Tarjan SCC cycles, fake-test detection, nesting depth, and monotonic HWM ratchet."""

from __future__ import annotations

import ast
import json
from dataclasses import asdict, dataclass
from pathlib import Path

IGNORE_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv", "node_modules", "dist", "build"}


@dataclass(frozen=True)
class AuditMetrics:
    python_files: int
    total_functions: int
    real_test_functions: int
    scc_cycle_nodes: int
    fake_test_violations: int
    bare_except_pass: int
    max_nesting_depth: int
    findings: list[str]


def _max_block_depth(node: ast.AST, depth: int = 0) -> int:
    nest_types = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.Try, ast.With, ast.AsyncWith)
    best = depth
    for child in ast.iter_child_nodes(node):
        next_d = depth + 1 if isinstance(child, nest_types) else depth
        sub = _max_block_depth(child, next_d)
        if sub > best:
            best = sub
    return best


def _is_trivial_assert(stmt: ast.Assert) -> bool:
    test = stmt.test
    if isinstance(test, ast.Constant) and bool(test.value) is True:
        return True
    if (
        isinstance(test, ast.Compare)
        and len(test.ops) == 1
        and isinstance(test.ops[0], ast.Eq)
        and len(test.comparators) == 1
        and isinstance(test.left, ast.Constant)
        and isinstance(test.comparators[0], ast.Constant)
        and test.left.value == test.comparators[0].value
    ):
        return True
    return False


def _tarjan_scc_cycle_nodes(graph: dict[str, set[str]]) -> tuple[int, list[list[str]]]:
    index = 0
    stack: list[str] = []
    on_stack: set[str] = set()
    indices: dict[str, int] = {}
    lowlink: dict[str, int] = {}
    cycles: list[list[str]] = []

    def strongconnect(v: str) -> None:
        nonlocal index
        indices[v] = index
        lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)
        for w in sorted(graph.get(v, set())):
            if w not in graph:
                continue
            if w not in indices:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], indices[w])
        if lowlink[v] == indices[v]:
            comp: list[str] = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1:
                cycles.append(sorted(comp))

    for node in sorted(graph):
        if node not in indices:
            strongconnect(node)
    return sum(len(c) for c in cycles), cycles


def analyze_repo(root: Path) -> AuditMetrics:
    py_files: list[Path] = []
    for p in sorted(root.rglob("*.py")):
        if any(part in IGNORE_DIRS for part in p.parts):
            continue
        py_files.append(p)

    mod_map: dict[str, Path] = {}
    for p in py_files:
        rel = p.relative_to(root)
        parts = list(rel.with_suffix("").parts)
        if parts and parts[-1] == "__init__":
            parts = parts[:-1]
        if parts:
            mod_map[".".join(parts)] = p
            mod_map[parts[-1]] = p

    graph: dict[str, set[str]] = {}
    total_funcs = 0
    real_tests = 0
    fake_tests = 0
    bare_except = 0
    max_nest = 0
    findings: list[str] = []

    for p in py_files:
        rel_str = str(p.relative_to(root))
        src = p.read_text(encoding="utf-8", errors="ignore")
        try:
            tree = ast.parse(src, filename=rel_str)
        except SyntaxError as exc:
            findings.append(f"syntax_error:{rel_str}:{exc.lineno}")
            continue

        node_key = str(p.relative_to(root).with_suffix("")).replace("\\", ".").replace("/", ".")
        edges: set[str] = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                for alias in n.names:
                    target = mod_map.get(alias.name) or mod_map.get(alias.name.split(".")[0])
                    if target and target != p:
                        edges.add(str(target.relative_to(root).with_suffix("")).replace("\\", ".").replace("/", "."))
            elif isinstance(n, ast.ImportFrom) and n.module:
                target = mod_map.get(n.module) or mod_map.get(n.module.split(".")[-1])
                if target and target != p:
                    edges.add(str(target.relative_to(root).with_suffix("")).replace("\\", ".").replace("/", "."))
            elif isinstance(n, ast.ExceptHandler):
                if n.type is None and len(n.body) == 1 and isinstance(n.body[0], ast.Pass):
                    bare_except += 1
                    findings.append(f"bare_except_pass:{rel_str}:{n.lineno}")
            elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                total_funcs += 1
                d = _max_block_depth(n)
                if d > max_nest:
                    max_nest = d
                if n.name.startswith("test_"):
                    body_no_doc = [
                        s
                        for s in n.body
                        if not (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant) and isinstance(s.value.value, str))
                    ]
                    if not body_no_doc or (len(body_no_doc) == 1 and isinstance(body_no_doc[0], ast.Pass)):
                        fake_tests += 1
                        findings.append(f"empty_test:{rel_str}:{n.name}")
                    elif any(isinstance(s, ast.Assert) and _is_trivial_assert(s) for s in ast.walk(n)):
                        fake_tests += 1
                        findings.append(f"trivial_assert:{rel_str}:{n.name}")
                    else:
                        real_tests += 1
        graph[node_key] = edges

    scc_nodes, cycles = _tarjan_scc_cycle_nodes(graph)
    for cyc in cycles:
        findings.append("scc_cycle:" + " -> ".join(cyc))

    return AuditMetrics(
        python_files=len(py_files),
        total_functions=total_funcs,
        real_test_functions=real_tests,
        scc_cycle_nodes=scc_nodes,
        fake_test_violations=fake_tests,
        bare_except_pass=bare_except,
        max_nesting_depth=max_nest,
        findings=findings,
    )


def check_against_hwm(metrics: AuditMetrics, hwm_path: Path) -> list[str]:
    hwm = json.loads(hwm_path.read_text(encoding="utf-8"))
    regressions: list[str] = []
    if metrics.scc_cycle_nodes > hwm["scc_cycle_nodes"]:
        regressions.append(f"scc_cycle_nodes regressed: {hwm['scc_cycle_nodes']} -> {metrics.scc_cycle_nodes}")
    if metrics.fake_test_violations > hwm["fake_test_violations"]:
        regressions.append(f"fake_test_violations regressed: {hwm['fake_test_violations']} -> {metrics.fake_test_violations}")
    if metrics.bare_except_pass > hwm["bare_except_pass"]:
        regressions.append(f"bare_except_pass regressed: {hwm['bare_except_pass']} -> {metrics.bare_except_pass}")
    if metrics.max_nesting_depth > hwm["max_nesting_depth"]:
        regressions.append(f"max_nesting_depth regressed: {hwm['max_nesting_depth']} -> {metrics.max_nesting_depth}")
    if metrics.real_test_functions < hwm["real_test_functions"]:
        regressions.append(f"real_test_functions dropped: {hwm['real_test_functions']} -> {metrics.real_test_functions}")
    return regressions


def save_hwm(metrics: AuditMetrics, hwm_path: Path) -> None:
    payload = asdict(metrics)
    payload.pop("findings", None)
    hwm_path.parent.mkdir(parents=True, exist_ok=True)
    hwm_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
