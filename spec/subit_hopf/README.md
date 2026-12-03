# SUBIT-HOPF v0.2 — Дискретно-неперервна геометрія розшарувань

**Статус:** RESEARCH DRAFT · PYTHON REFERENCE PROTOTYPE (Phase 1, 2, 4 VERIFIED)  
**Базова специфікація:** [`SUBIT_HOPF_v0.2.md`](SUBIT_HOPF_v0.2.md)

---

## Структура модуля

| Шлях | Призначення |
| :--- | :--- |
| [`SUBIT_HOPF_v0.2.md`](SUBIT_HOPF_v0.2.md) | Канонічна дослідницька специфікація v0.2 |
| [`src/subit_domain.py`](src/subit_domain.py) | Домен D = Z₄³, кодування Грея (00→0, 10→1, 11→2, 01→3), метрика Лі = Хеммінга |
| [`src/hopf_embedding.py`](src/hopf_embedding.py) | Вкладення E: D → S³, проекція Гопфа H: S³ → S², порівняння альтернативних вкладень (HF-014) |
| [`src/fiber_equivalence.py`](src/fiber_equivalence.py) | Калібрувальні зсуви ΔZ₄, 16 класів еквівалентності, реконструкція шару S¹ (HF-015) |
| [`src/discrete_connection.py`](src/discrete_connection.py) | Граф зв'язності G_B = (V_B, E_B), транспорт U(1), кривизна та голономія Hol(γ) |
| [`src/canonical_connection.py`](src/canonical_connection.py) | Канонічна зв'язність Панчаратнама-Вілсона на S³ та ΔZ₄-еквіваріантні оператори SUBIT-ALT (HF-Q04) |
| [`src/chess_holonomy_pilot.py`](src/chess_holonomy_pilot.py) | Пілот SUBIT-CHESS: розрізнення траєкторій і контекстів A(C) через голономію Hol(γ) |
| [`tests/test_hopf_v02.py`](tests/test_hopf_v02.py) | Набір верифікаційних тестів для всіх вимог HF-001..HF-015 |
| [`tests/test_canonical_connection.py`](tests/test_canonical_connection.py) | Верифікація калібрувальної інваріантності голономії та матриць ΔZ₄ (HF-Q04) |
| [`tests/test_chess_holonomy_pilot.py`](tests/test_chess_holonomy_pilot.py) | Тест пілоту голономії для SUBIT-CHESS |
| [`lean/Main.lean`](lean/Main.lean) | Точка входу Lean 4 (чернетка формалізації `HF-LEAN-001`..`011`, локально не компільовано) |
| [`lean/Domain.lean`](lean/Domain.lean) | `HF-LEAN-001`..`002`: Z₄³ та кодування Грея |
| [`lean/Equivalence.lean`](lean/Equivalence.lean) | `HF-LEAN-008`..`011`: ΔZ₄-еквівалентність та розклад `64 = 16 × 4` |
| [`lean/HopfGeometry.lean`](lean/HopfGeometry.lean) | `HF-LEAN-003`..`007`: каркас під Mathlib (HopfPoint, S2Point, проекція) |
| [`results/EXPERIMENT_LOG.md`](results/EXPERIMENT_LOG.md) | Протокол чисельних перевірок та метрик спотворення |

---

## Запуск тестів

```bash
python -m unittest discover -s spec/subit_hopf/tests -v
```

Останній прогін: **16/16 тестів PASS** (покрито `HF-001`..`HF-015`, `HF-Q04` та пілот `SUBIT-CHESS`, допуск `1e-9`).
