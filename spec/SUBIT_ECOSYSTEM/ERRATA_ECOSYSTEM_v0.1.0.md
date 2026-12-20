# ERRATA SUBIT-ECOSYSTEM v0.1.0

Документ фіксує розбіжності, знайдені під час побудови машинозчитуваного реєстру (`registry/modules.yaml`, `registry/modules.json`).

## E-ECO-1. Каталог 64 модулів: документ 01 і документ 03 не збігаються (Q-001)

- **Джерело 1:** `01_SUBIT_ECOSYSTEM_UNIVERSAL_MASTER_SPECIFICATION_v0.1.0.md` — повний каталог 64 модулів із назвами, кодами станів і координатами WHO × WHERE.
- **Джерело 2:** `03_SUBIT_64_DEPENDENCY_GRAPH_&_CONTRACT_REGISTRY_v1.0.md` — робочий реєстр із статусами `CANONICAL-CANDIDATE` / `PROVISIONAL`. Документ сам застерігає, що це не затверджений канонічний перелік.
- **Розбіжність:** назви різняться для **39 із 64** позицій (M19–M32, M36, M38, M40, M42–M64).

Приклади:

| ID | Документ 01 (Master) | Документ 03 (робочий реєстр) |
| :-- | :-- | :-- |
| M21 | SUBIT-LINGUA | SUBIT-GEOMETRY |
| M25 | SUBIT-CATEGORY-THEORY | SUBIT-COMPLEXITY |
| M36 | SUBIT-INTERFACE | SUBIT-RUNTIME |
| M47 | SUBIT-WARP | SUBIT-AGENTS |
| M50 | SUBIT-TOPOS | SUBIT-WARP |
| M64 | SUBIT-∞ | SUBIT-VERIFICATION-INFINITY |

**Стан:** Q-001 (канонічний каталог) і Q-002 (координатна прив'язка) лишаються відкритими. Робочий реєстр `registry/modules.yaml` побудовано за документом 01 (Master Specification) як основним джерелом; назви з документа 03 збережено в ERRATA для звірки.

## E-ECO-2. Що перевіряє `scripts/validate_ecosystem.py`

- 64 модулі з ідентифікаторами M01..M64;
- унікальність назв;
- коди станів покривають усі 64 шестибітові рядки;
- код узгоджений з координатами WHO × WHERE;
- друкує кількість розбіжностей із документом 03 (очікувано 39, поки Q-001 відкрите).

## E-ECO-3. Формат (Q-004)

YAML — основне джерело: `spec/SUBIT_ECOSYSTEM/registry/modules.yaml`.
JSON — похідний: генерується командою `python3 scripts/validate_ecosystem.py --write-json` у `spec/SUBIT_ECOSYSTEM/registry/modules.json`.

## E-ECO-4. Контракти (Q-003, Q-005)

- `registry/contracts.yaml` містить 9 контрактів із розділу 6 документа 03: `C-CORE-001`…`C-CORE-004`, `C-LANG-001`, `C-DATA-001`, `C-RUNTIME-001`, `C-CPU-001`, `C-VERIFICATION-001`.
- Скорочені назви споживачів у `C-CORE-004` (`DATA, AI, TOOLS, VERIFICATION`) приведено до повних назв модулів.
- Нерозпізнане посилання: **`SUBIT-ENGINE`** у споживачах `C-CPU-001`. У документі 03 це модуль M43, але в каталозі документа 01 M43 = `SUBIT-ATLAS`, а `SUBIT-ENGINE` відсутній. Це ще один прояв Q-001.
- Валідатор перевіряє унікальність ID, наявність полів, а провайдера й споживачів звіряє з назвами модулів; нерозпізнані посилання виводить як попередження.
