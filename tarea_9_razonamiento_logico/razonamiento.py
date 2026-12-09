#!/usr/bin/env python3
"""Encadenamiento hacia adelante y hacia atrás para cláusulas definidas."""
from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

try:
    import yaml
except ImportError as exc:
    raise SystemExit("Falta PyYAML. Instala con: python -m pip install -r requirements.txt") from exc


@dataclass(frozen=True)
class Atom:
    pred: str
    args: tuple[str, ...]

    def __str__(self) -> str:
        return self.pred + (f"({', '.join(self.args)})" if self.args else "")


@dataclass(frozen=True)
class Rule:
    id: str
    body: tuple[Atom, ...]
    head: Atom


def parse(text: str) -> Atom:
    m = re.fullmatch(r"\s*([A-Za-z_]\w*)\s*(?:\((.*)\))?\s*", text)
    if not m:
        raise ValueError(f"Átomo inválido: {text}")
    args = tuple(x.strip() for x in m.group(2).split(",")) if m.group(2) else ()
    return Atom(m.group(1), args)


def variable(term: str) -> bool:
    return bool(term) and term[0].islower()


def resolve(term: str, subst: dict[str, str]) -> str:
    seen = set()
    while variable(term) and term in subst and term not in seen:
        seen.add(term)
        term = subst[term]
    return term


def apply(atom: Atom, subst: dict[str, str]) -> Atom:
    return Atom(atom.pred, tuple(resolve(x, subst) for x in atom.args))


def unify(a: Atom, b: Atom, subst: dict[str, str]) -> dict[str, str] | None:
    if a.pred != b.pred or len(a.args) != len(b.args):
        return None
    out = dict(subst)
    for left, right in zip(a.args, b.args):
        left, right = resolve(left, out), resolve(right, out)
        if left == right:
            continue
        if variable(left):
            out[left] = right
        elif variable(right):
            out[right] = left
        else:
            return None
    return out


def load(path: Path) -> tuple[list[Atom], list[Rule]]:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    return ([parse(x) for x in raw["facts"]],
            [Rule(x["id"], tuple(parse(p) for p in x["if"]), parse(x["then"]))
             for x in raw["rules"]])


def fresh(rule: Rule, serial: int) -> Rule:
    mapping: dict[str, str] = {}
    def ren(atom: Atom) -> Atom:
        args = []
        for term in atom.args:
            if variable(term):
                mapping.setdefault(term, f"{term}_{serial}")
                args.append(mapping[term])
            else:
                args.append(term)
        return Atom(atom.pred, tuple(args))
    return Rule(rule.id, tuple(ren(p) for p in rule.body), ren(rule.head))


def satisfy(body: tuple[Atom, ...], facts: list[Atom], subst: dict[str, str]) -> list[dict[str, str]]:
    if not body:
        return [subst]
    goal = apply(body[0], subst)
    answers = []
    for fact in facts:
        theta = unify(goal, fact, subst)
        if theta is not None:
            answers.extend(satisfy(body[1:], facts, theta))
    return answers


def forward(facts0: list[Atom], rules: list[Rule], query: Atom) -> tuple[bool, list[Atom], list[str]]:
    facts = list(facts0)
    inferred: list[Atom] = []
    trace = [f"Hechos iniciales: {', '.join(map(str, facts))}", f"Consulta: {query}"]
    serial = 0
    while True:
        new: list[Atom] = []
        trace.append(f"-- Ronda {len([x for x in trace if x.startswith('-- Ronda')]) + 1}; base al inicio: {', '.join(map(str, facts))}")
        for rule in rules:
            serial += 1
            r = fresh(rule, serial)
            for theta in satisfy(r.body, facts, {}):
                head = apply(r.head, theta)
                if head not in facts and head not in new:
                    new.append(head)
                    inferred.append(head)
                    trace.append(f"Dispara {rule.id} con {theta}: {head}")
        if not new:
            trace.append("Punto fijo: no hay hechos nuevos.")
            break
        facts.extend(new)
    found = next((unify(query, fact, {}) for fact in facts if unify(query, fact, {}) is not None), None)
    trace.append(f"Resultado: {'SÍ' if found is not None else 'NO'}")
    return found is not None, inferred, trace


def backward(facts: list[Atom], rules: list[Rule], query: Atom) -> tuple[bool, list[str]]:
    trace = [f"Consulta: {query}"]
    serial = 0
    def or_goal(goal: Atom, subst: dict[str, str], depth: int, stack: tuple[str, ...]):
        nonlocal serial
        goal = apply(goal, subst)
        prefix, key = "  " * depth, str(goal)
        if key in stack:
            trace.append(f"{prefix}CICLO: {key} ya está en la pila; se corta.")
            return None
        trace.append(f"{prefix}Meta: {key}")
        for fact in facts:
            theta = unify(goal, fact, subst)
            if theta is not None:
                trace.append(f"{prefix}Hecho: {fact}")
                return theta
        for rule in rules:
            serial += 1
            r = fresh(rule, serial)
            theta = unify(goal, r.head, subst)
            if theta is None:
                continue
            trace.append(f"{prefix}Prueba {rule.id}: {r.head}")
            answer = and_goals(r.body, theta, depth + 1, stack + (key,))
            if answer is not None:
                return answer
            trace.append(f"{prefix}Falla {rule.id}")
        trace.append(f"{prefix}Falla meta: {key}")
        return None
    def and_goals(goals: tuple[Atom, ...], subst: dict[str, str], depth: int, stack: tuple[str, ...]):
        for i, goal in enumerate(goals):
            subst = or_goal(goal, subst, depth, stack)
            if subst is None:
                return None
        return subst
    answer = or_goal(query, {}, 0, ())
    trace.append(f"Resultado: {'SÍ' if answer is not None else 'NO'}")
    return answer is not None, trace


def run(facts: list[Atom], rules: list[Rule], query_text: str, title: str) -> tuple[list[str], list[str]]:
    query = parse(query_text)
    yes_f, inferred, ft = forward(facts, rules, query)
    yes_b, bt = backward(facts, rules, query)
    assert yes_f == yes_b, f"Algoritmos discrepan en {query}"
    return ([f"## {title} — {query_text}", "### Forward chaining",
             *ft, "Átomos nuevos (orden): " + (", ".join(map(str, inferred)) or "(ninguno)")],
            ["### Backward chaining", *bt])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kb", type=Path, default=Path(__file__).with_name("kb.yaml"))
    ap.add_argument("--query", help="Ejecuta una consulta individual en ambos algoritmos.")
    ap.add_argument("--add-fact", help="Añade un hecho solo a esta corrida.")
    ap.add_argument("--output", type=Path, help="Guarda el reporte de la corrida.")
    args = ap.parse_args()
    facts, rules = load(args.kb)
    if args.add_fact:
        facts.append(parse(args.add_fact))
    queries = [args.query] if args.query else [
        "AccesoNoche(Ana)", "AccesoNoche(Luis)", "AccesoNoche(Marta)"
    ]
    report: list[str] = []
    for q in queries:
        f, b = run(facts, rules, q, "Corrida con hecho adicional" if args.add_fact else "Consulta")
        report.extend(f + b + [""])
    text = "\n".join(report)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
