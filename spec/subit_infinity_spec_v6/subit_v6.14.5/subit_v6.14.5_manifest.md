# Маніфест релізу SUBIT-∞ v6.14.5

**Версія:** v6.14.5  
**Статус:** INTEGRATED DRAFT SPECIFICATION · NOT STABLE (HOPF FIBER INTEGRATION)  
**Базова специфікація:** `subit_v6.14.4` (RC1 baseline)  
**Дата:** 2 грудня 2026 року

---

## Залежності та сумісність
- Не змінює жодного означення чи доказу замороженого ядра `SUBIT-∞ v6.13.39 Stable`.
- Зберігає всі результати `ALT-1`..`ALT-12` (`v6.14.1`..`v6.14.4`), `WARP T-001`..`T-021`, `TETRAKSIS v0.2`, `SUBIT-ECOSYSTEM`.
- Додає результати `HOPF-1`..`HOPF-3` із референтним кодом у [`spec/subit_hopf/`](../../subit_hopf/README.md).

## Ворота готовності (Release Gates)
- Усі перевірки `HF-001`..`HF-015`, `HF-Q04` та пілот `SUBIT-CHESS` проходять у Python (`16/16 PASS`, допуск `1e-9`).
- Файли Lean 4 у `spec/subit_hopf/lean/` мають статус **DRAFT / UNVERIFIED** (потребують компіляції у Lean 4 + Mathlib).
- Глобальні ворота `G-12`..`G-15` (W20 suite, Lean WARP W45, Rust audit, CLEAN-REPRODUCIBLE-BUILD) залишаються відкритими.
