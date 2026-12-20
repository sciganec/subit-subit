#!/usr/bin/env python3
"""Перевірка машинозчитуваного реєстру SUBIT-ECOSYSTEM (Q-001, Q-002, Q-004).

YAML — основне джерело (spec/SUBIT_ECOSYSTEM/registry/modules.yaml).
JSON — похідний: `python3 scripts/validate_ecosystem.py --write-json`.

Запуск: python3 scripts/validate_ecosystem.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "spec", "SUBIT_ECOSYSTEM", "registry")
YAML_PATH = os.path.join(REG, "modules.yaml")
JSON_PATH = os.path.join(REG, "modules.json")
CONTRACTS_PATH = os.path.join(REG, "contracts.yaml")
DOC03 = os.path.join(ROOT, "spec", "SUBIT_ECOSYSTEM", "03_SUBIT_64_DEPENDENCY_GRAPH_&_CONTRACT_REGISTRY_v1.0.md")

WHO_PREFIX = {"THEY": "00", "YOU": "01", "ME": "10", "WE": "11"}
WHERE_BITS = {"EAST": "10", "SOUTH": "11", "WEST": "01", "NORTH": "00"}
REQUIRED = ["id", "name", "code", "who", "where", "registry_status", "summary"]


def fail(msg, errors):
    print(f"ERROR: {msg}")
    errors.append(msg)


def load_yaml(path):
    """Мінімальний парсер фіксованого формату реєстру (без зовнішніх залежностей)."""
    head = {}
    modules = []
    cur = None
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("- "):
            if cur is not None:
                modules.append(cur)
            cur = {}
            line = "  " + line[2:]
        if not line.startswith("  "):
            k, _, v = line.partition(":")
            head[k.strip()] = v.strip().strip('"')
            continue
        if cur is None:
            continue
        k, _, v = line.strip().partition(":")
        v = v.strip()
        if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
            v = v[1:-1]
        cur[k.strip()] = v
    if cur is not None:
        modules.append(cur)
    return head, modules


def main() -> int:
    errors = []
    head, mods = load_yaml(YAML_PATH)

    if head.get("version") != "0.1.0":
        fail(f"невідома версія реєстру: {head.get('version')}", errors)
    if len(mods) != 64:
        fail(f"очікується 64 модулі, знайдено {len(mods)}", errors)

    ids = [m["id"] for m in mods]
    expected_ids = [f"M{i:02d}" for i in range(1, 65)]
    if sorted(ids) != expected_ids:
        fail("ідентифікатори мають бути рівно M01..M64 без пропусків", errors)

    for m in mods:
        for key in REQUIRED:
            if not m.get(key):
                fail(f"{m.get('id', '?')}: відсутнє поле {key}", errors)

    names = [m["name"] for m in mods]
    if len(set(names)) != len(names):
        fail("назви модулів не унікальні", errors)

    codes = [m["code"] for m in mods]
    if sorted(codes) != sorted(f"{i:06b}" for i in range(64)):
        fail("коди станів не покривають усі 64 шестибітові рядки", errors)

    for m in mods:
        if m["who"] not in WHO_PREFIX:
            fail(f"{m['id']}: невідомий who={m['who']}", errors)
            continue
        if m["where"] not in WHERE_BITS:
            fail(f"{m['id']}: невідомий where={m['where']}", errors)
            continue
        expected = WHO_PREFIX[m["who"]] + WHERE_BITS[m["where"]]
        if not m["code"].startswith(expected):
            fail(f"{m['id']}: код {m['code']} не узгоджений з {m['who']} x {m['where']}", errors)

    # Звірка з робочим каталогом документа 03 (Q-001 ще відкрите).
    with open(DOC03, encoding="utf-8") as f:
        doc03 = f.read()
    d03 = {a: b.strip() for a, b in re.findall(r"^\| (M\d\d) \| ([^|]+?) \| [^|]+? \|$", doc03, re.M)}
    mismatch = [m["id"] for m in mods if d03.get(m["id"]) != m["name"]]
    print(f"модулів: {len(mods)}, збігів з документом 03: {len(mods) - len(mismatch)}, розбіжностей: {len(mismatch)}")
    print("Q-001: канонічний каталог ще не затверджено (розбіжності з документом 03 очікувані).")

    # Контракти (Q-003, Q-005).
    known = set(names)
    _, contracts = load_yaml(CONTRACTS_PATH)
    if not contracts:
        fail("contracts.yaml порожній", errors)
    cids = [c.get("id") for c in contracts]
    if len(set(cids)) != len(cids):
        fail("ідентифікатори контрактів не унікальні", errors)
    unresolved = []
    for c in contracts:
        for key in ("id", "title", "provider", "consumers", "record", "invariants"):
            if not c.get(key):
                fail(f"{c.get('id', '?')}: відсутнє поле {key}", errors)
        if c.get("provider") and c["provider"] not in known:
            unresolved.append(f"{c['id']}: provider {c['provider']}")
        for consumer in (c.get("consumers") or "").split(","):
            consumer = consumer.strip()
            if consumer.startswith("SUBIT-") and consumer not in known:
                unresolved.append(f"{c['id']}: consumer {consumer}")
    print(f"контрактів: {len(contracts)}, нерозпізнаних посилань: {len(unresolved)}")
    for item in unresolved:
        print(f"WARN Q-003: {item}")

    if errors:
        print(f"ПРОВАЛЕНО: {len(errors)} помилок")
        return 1

    if "--write-json" in sys.argv:
        payload = {
            "version": head.get("version"),
            "source": head.get("source"),
            "modules": mods,
        }
        with open(JSON_PATH, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
            f.write("\n")
        print(f"JSON записано: {JSON_PATH}")
    print("OK: реєстр валідний")
    return 0


if __name__ == "__main__":
    sys.exit(main())
