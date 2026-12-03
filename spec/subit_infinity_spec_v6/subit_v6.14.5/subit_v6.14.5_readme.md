# SUBIT-∞ v6.14.5 — Інтегрована специфікація (SUBIT-HOPF v0.2)

**Статус:** INTEGRATED DRAFT SPECIFICATION · NOT STABLE (HOPF FIBER INTEGRATION)  
**Базова версія:** [`../subit_v6.14.4/`](../subit_v6.14.4/subit_v6.14.4.md)  
**Дата:** 2 грудня 2026 року

---

## Склад пакета v6.14.5

| Файл | Призначення |
| :--- | :--- |
| [`subit_v6.14.5.md`](subit_v6.14.5.md) | Повний текст інтегрованої специфікації (включає §23 SUBIT-HOPF v0.2, теореми HOPF-1..3, пункти 23–25 принципу незгортання) |
| [`subit_v6.14.5_release_notes.md`](subit_v6.14.5_release_notes.md) | Зміни переходу v6.14.4 → v6.14.5 |
| [`subit_v6.14.5_manifest.md`](subit_v6.14.5_manifest.md) | Релізний маніфест та зведення артефактів |
| [`ERRATA_v6.14.5.md`](ERRATA_v6.14.5.md) | Реєстр уточнень і відомих обмежень v6.14.5 |
| [`verify_hopf.py`](verify_hopf.py) | Скрипт запуску верифікації інтеграції SUBIT-HOPF v0.2 |
| [`verify_hopf.log`](verify_hopf.log) | Журнал прогону `verify_hopf.py` (16/16 PASS) |
| [`SHA256SUMS`](SHA256SUMS) | Контрольні суми SHA-256 файлів релізу |

---

## Верифікація

```bash
python verify_hopf.py
```

Очікуваний результат: **16/16 PASS** (`HF-001`..`HF-015`, `HF-Q04`, пілот `SUBIT-CHESS`, допуск `1e-9`).
