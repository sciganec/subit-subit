# C-03.3. Identity Conflicts Revalidation v1.0

**Репозиторій:** `sciganec/subit-subit`. **Baseline:** `3e5f4b7d542ac9972040fa3243a59667880bb6b8`, `decisions/C-02/`.  
**Дата перевірки:** 20.12.2026. **Тип:** незалежна read-only повторна перевірка; код, YAML, каталоги не змінювалися, валідатори й тести не запускалися.  
**Джерела:** doc01 v0.1.0 (14.11.2026), doc02 v1.0.0 DRAFT, doc03 v1.0 DRAFT, `registry/modules.yaml` (v0.1.0), додатково `ERRATA_ECOSYSTEM_v0.1.0.md`, `contracts.yaml` (v0.1.0), v6.14.5.  
**Обмеження:** порівняння виконано на рівні назв у реєстрових таблицях; семантичні визначення для всіх 39 позицій не доведені й не спростовані. «Конфлікт підтверджено» означає підтверджено розбіжність назв/записів, а не підтверджено різні сутності. `Mxx` не ототожнюється з `code6` або станом SUBIT-64.

## 1. Метод і результати

1. Незалежно розібрано 64 позиції в кожному джерелі: doc01 — заголовки `### Модуль NN — NAME`; doc02 — реєстр `| NN | NAME |`; doc03 — `| MNN | NAME |`; `modules.yaml` — поля `id`, `name`. Отримано **64 / 64 / 64 / 64** записи.
2. Порівняно назви по кожному `Mxx` між усіма чотирма джерелами. Результат:
   - **25 збігів** (усі 4 назви однакові): `M01–M18, M30, M33, M34, M35, M37, M39, M41`.
   - **39 розбіжностей**: `M19–M29, M31, M32, M36, M38, M40, M42–M64`.
3. `modules.yaml` збігається з doc01 за назвами: **64/64** (0 розбіжностей). Коди `code` в `modules.yaml`: 64 унікальні 6-бітові рядки `000000…111111`; doc01 задає ті самі коди (0 розбіжностей за кодом; див. C-03.4).
4. `doc02 ↔ doc03`: **2 розбіжності**, обидві в межах 39 конфліктів: `M49` (`SUBIT-∞` / `SUBIT-INFINITY`) і `M64` (`SUBIT-VERIFICATION-∞` / `SUBIT-VERIFICATION-INFINITY`). Це `NAME_VARIANT` всередині спільної doc02/03-лінійки; решта 37 мають однакові назви в doc02 і doc03.
5. `doc01 ↔ doc02/03`: **39 `IDENTITY_COLLISION`** — різна назва й, як правило, різний опис/роль; `doc01 ↔ yaml`: розбіжностей немає, бо yaml повторює doc01.
6. `ERRATA` E-ECO-1: текст каже «39 із 64», але наведений діапазон включає **40** ID (зайві `M30` і `M41`, які належать до 25 збігів). Точний перелік 39 — вище. Це не змінює кількість 39, але потребує виправлення в межах D-13.
7. Статуси назв у doc03/yaml: `M01–M16` — `CANONICAL-CANDIDATE` (16), `M17–M64` — `PROVISIONAL` (48), `CONFIRMED` — 0. Це **RegistryStatus**, не доказ тотожності.
8. `M30` (`SUBIT-LIPIDOME`) і `M41` (`SUBIT-CHESS`) — збіги назв, **не входять** до 39. `M41` має окремий `DEPENDENCY_CONFLICT` (див. §5).

**Відповідь на питання B (попередньо):** так, усі **39 конфліктів підтверджено** незалежною повторною перевіркою; додатково підтверджено 25 збігів назв і 2 `NAME_VARIANT`. Це підтверджує **наявність** конфліктів, але не вирішує жодного з них і не доводить ані тотожності, ані різності сутностей.

## 2. Таблиця 39 конфліктів

Позначки: **A** = `IDENTITY_COLLISION` doc01/yaml vs doc02/03; **V** = додатковий `NAME_VARIANT` doc02 vs doc03. Для всіх рядків: доказ тотожності — **відсутній** (`UNKNOWN`); доказ різності сутностей — **відсутній**; є лише відмінність назв і (для більшості) описів — `CONFIRMED` як факт джерел. Власник за кожним ID вирішує окремо (D-07-Mxx): **A** — identity за doc01-лінійкою; **B** — identity за doc02/03-лінійкою; **C** — дві різні identity (обидві зберігаються); **D** — залишити `OPEN`/`DEFERRED`. Наслідки варіантів — у §4.

| ID | doc01 = yaml | doc02 | doc03 | Клас | Що вирішує власник (D-07-Mxx) |
| :-- | :-- | :-- | :-- | :-- | :-- |
| M19 | SUBIT-COMMUNICATION | SUBIT-GRAPH-THEORY | SUBIT-GRAPH-THEORY | A | A/B/C/D; залежності комунікації vs графів |
| M20 | SUBIT-SOCIAL-COGNITION | SUBIT-TOPOLOGY | SUBIT-TOPOLOGY | A | A/B/C/D; соціальна когніція vs топологія |
| M21 | SUBIT-LINGUA | SUBIT-GEOMETRY | SUBIT-GEOMETRY | A | A/B/C/D; мова vs геометрія |
| M22 | SUBIT-MORPH | SUBIT-MEASURE-THEORY | SUBIT-MEASURE-THEORY | A | A/B/C/D; морф vs теорія міри |
| M23 | SUBIT-METAMORPHOGENESIS | SUBIT-DYNAMICS | SUBIT-DYNAMICS | A | A/B/C/D; метаморфогенез vs динаміка |
| M24 | SUBIT-ENACTIVISM | SUBIT-THERMODYNAMICS | SUBIT-THERMODYNAMICS | A | A/B/C/D; енактивізм vs термодинаміка |
| M25 | SUBIT-CATEGORY-THEORY | SUBIT-COMPLEXITY | SUBIT-COMPLEXITY | A | A/B/C/D; категорії vs складність |
| M26 | SUBIT-TOPOLOGY | SUBIT-EMERGENCE | SUBIT-EMERGENCE | A | A/B/C/D; топологія vs емерджентність (зчеплено з M20/M50/M51) |
| M27 | SUBIT-GRAPH-THEORY | SUBIT-BIO | SUBIT-BIO | A | A/B/C/D; графи vs біо (зчеплено з M19/M29) |
| M28 | SUBIT-DYNAMICAL-SYSTEMS | SUBIT-METAMORPHOGENESIS | SUBIT-METAMORPHOGENESIS | A | A/B/C/D; динамічні системи vs метаморфогенез (M23) |
| M29 | SUBIT-BIO | SUBIT-MORPHOGENESIS | SUBIT-MORPHOGENESIS | A | A/B/C/D; біо vs морфогенез (M22/M28) |
| M31 | SUBIT-NEUROSCIENCE | SUBIT-ENACTIVISM | SUBIT-ENACTIVISM | A | A/B/C/D; нейронаука vs енактивізм (M24) |
| M32 | SUBIT-ECOSYSTEMS | SUBIT-COEVOLUTION | SUBIT-COEVOLUTION | A | A/B/C/D; екосистеми vs коеволюція |
| M36 | SUBIT-INTERFACE | SUBIT-RUNTIME | SUBIT-RUNTIME | A | A/B/C/D; ключове для Q3: INTERFACE vs RUNTIME |
| M38 | SUBIT-RUNTIME | SUBIT-AI | SUBIT-AI | A | A/B/C/D; ключове для Q3: RUNTIME vs AI |
| M40 | SUBIT-AI | SUBIT-VERIFICATION | SUBIT-VERIFICATION | A | A/B/C/D; AI vs VERIFICATION |
| M42 | SUBIT-INK | SUBIT-CPU-ISA | SUBIT-CPU-ISA | A | A/B/C/D; ключове для Q3: INK vs CPU-ISA |
| M43 | SUBIT-ATLAS | SUBIT-ENGINE | SUBIT-ENGINE | A | D-08 (окремо): ATLAS vs ENGINE; C-03.3 не вирішує |
| M44 | SUBIT-EDUCATION | SUBIT-LEARNING | SUBIT-LEARNING | A | A/B/C/D; освіта vs навчання |
| M45 | SUBIT-QUANTUM | SUBIT-REASONING | SUBIT-REASONING | A | A/B/C/D; квантова vs REASONING |
| M46 | SUBIT-QUANTUM-COMPUTING | SUBIT-MEMORY | SUBIT-MEMORY | A | A/B/C/D; квантові обчислення vs пам'ять |
| M47 | SUBIT-WARP | SUBIT-AGENTS | SUBIT-AGENTS | A | A/B/C/D; WARP vs агенти (зчеплено з M50) |
| M48 | SUBIT-QPU | SUBIT-INTEROPERABILITY | SUBIT-INTEROPERABILITY | A | A/B/C/D; QPU vs інтероперабельність (M52) |
| M49 | SUBIT-CAT | SUBIT-∞ | SUBIT-INFINITY | A+V | D-09A (окремо); system-name `SUBIT-∞` vs M49 |
| M50 | SUBIT-TOPOS | SUBIT-WARP | SUBIT-WARP | A | A/B/C/D; ключове для Q3/M50: TOPOS vs WARP |
| M51 | SUBIT-VERIFICATION | SUBIT-TOPOS | SUBIT-TOPOS | A | A/B/C/D; VERIFICATION vs TOPOS |
| M52 | SUBIT-INTEROPERABILITY | SUBIT-CELESTIAL-HOLOGRAPHY | SUBIT-CELESTIAL-HOLOGRAPHY | A | A/B/C/D; інтероперабельність vs небесна голографія |
| M53 | SUBIT-COSMOLOGY | SUBIT-CHESS-META | SUBIT-CHESS-META | A | A/B/C/D; космологія vs CHESS-META |
| M54 | SUBIT-CELESTIAL-HOLOGRAPHY | SUBIT-QUANTUM-INFORMATION | SUBIT-QUANTUM-INFORMATION | A | A/B/C/D; небесна голографія vs квантова інформація |
| M55 | SUBIT-WORLD-MODELS | SUBIT-QUANTUM-OPERATORS | SUBIT-QUANTUM-OPERATORS | A | A/B/C/D; моделі світу vs квантові оператори |
| M56 | SUBIT-UNIVERSAL-SEMANTICS | SUBIT-CAUSALITY | SUBIT-CAUSALITY | A | A/B/C/D; універсальна семантика vs причинність |
| M57 | SUBIT-ENTROPY | SUBIT-EVOLUTION | SUBIT-EVOLUTION | A | A/B/C/D; ентропія vs еволюція (M62) |
| M58 | SUBIT-OPTIMIZATION | SUBIT-LINGUA | SUBIT-LINGUA | A | A/B/C/D; оптимізація vs мова (M21) |
| M59 | SUBIT-COMPLEXITY | SUBIT-INK | SUBIT-INK | A | A/B/C/D; складність vs INK (M25/M42) |
| M60 | SUBIT-EMERGENCE | SUBIT-CHESS-ANALYSIS | SUBIT-CHESS-ANALYSIS | A | A/B/C/D; емерджентність vs CHESS-ANALYSIS |
| M61 | SUBIT-META-ARCHITECTURE | SUBIT-SECURITY | SUBIT-SECURITY | A | A/B/C/D; метаархітектура vs безпека |
| M62 | SUBIT-EVOLUTION | SUBIT-GOVERNANCE | SUBIT-GOVERNANCE | A | A/B/C/D; еволюція vs управління (M57) |
| M63 | SUBIT-UNIFICATION | SUBIT-CONFORMANCE | SUBIT-CONFORMANCE | A | A/B/C/D; уніфікація vs конформність |
| M64 | SUBIT-∞ | SUBIT-VERIFICATION-∞ | SUBIT-VERIFICATION-INFINITY | A+V | D-09B (окремо); `SUBIT-∞` vs VERIFICATION-∞ |

## 3. Особливі випадки (детально)

### M36 — `SUBIT-INTERFACE` vs `SUBIT-RUNTIME`
- **Джерела:** doc01 рядок 920 (`SUBIT-INTERFACE`), `modules.yaml` рядок 294; doc02 рядок 238 і doc03 рядок 222 (`SUBIT-RUNTIME`).
- **Характер:** `IDENTITY_COLLISION`; зачіпає роль виконання. У doc02/03 `RUNTIME` — окремий модуль M36 із контрактом `C-RUNTIME-001` (провайдер `SUBIT-RUNTIME`); у doc01 на M36 — `INTERFACE`, а `RUNTIME` стоїть на M38.
- **Докази тотожності:** відсутні; `C-RUNTIME-001` — контракт doc03, не доказ тотожності з doc01-`INTERFACE`.
- **Докази різності:** різні назви та описи; але відмінність назв не є доказом різних identity.
- **Що вирішує власник:** D-07-M36: яка identity стоїть за M36; окремо — чи зберігати `INTERFACE` як другу identity, чи `RUNTIME` переходить на M36; наслідок для Q3-A/Q3-B: RUNTIME (M36) vs doc01-лінійка (M38).
- **Наслідки:** A (doc01) — `C-RUNTIME-001` доведеться переносити/узгоджувати з M36(`INTERFACE`), а RUNTIME — з M38; B (doc02/03) — doc01-`INTERFACE` лишається без слота або окремою identity; C — два модулі, один слот M36 не може мати дві назви без рішення про розщеплення.

### M38 — `SUBIT-RUNTIME` vs `SUBIT-AI`
- **Джерела:** doc01 рядок 951 (`SUBIT-RUNTIME`); doc02 рядок 240 і doc03 рядок 225 (`SUBIT-AI`); `modules.yaml` рядок 302.
- **Характер:** `IDENTITY_COLLISION`; у doc01 `RUNTIME` = M38, у doc02/03 `AI` = M38, а `RUNTIME` = M36.
- **Докази тотожності:** відсутні. **Докази різності:** різні назви/описи; недостатньо для identity.
- **Що вирішує власник:** D-07-M38 разом із D-07-M36 (вони формують «зсув» RUNTIME між doc01 і doc02/03); не можна вирішувати M36, не позначивши вплив на M38.
- **Наслідки:** A — RUNTIME на M38, AI шукає інший слот; B — AI на M38, RUNTIME на M36; C — дві identity; D — обидва `OPEN`; для Q3 це визначає, чий RUNTIME входить у модель.

### M42 — `SUBIT-INK` vs `SUBIT-CPU-ISA`
- **Джерела:** doc01 рядок 1021 (`SUBIT-INK`), `modules.yaml` рядок 312; doc02 рядок 244, doc03 рядок 231 (`SUBIT-CPU-ISA`).
- **Характер:** `IDENTITY_COLLISION` + `ROLE_CONFLICT` (у doc02/03 M42 — інструкційна архітектура; у doc01 — INK); власного контракту CPU-ISA у `contracts.yaml` немає (підтверджено Q-003).
- **Докази тотожності:** відсутні; doc03 §7.1 / §6 не дає контракту CPU-ISA. **Докази різності:** назви й описи різні; семантично не перевірено.
- **Що вирішує власник:** D-07-M42 (яка identity на слоті) і D-03 (чи існує роль CPU-ISA окремо від M42/INK). Не призначати M43 нової ролі; не плутати CPU (M37) з CPU-ISA (M42).
- **Наслідки:** A — M42 = INK, тоді CPU-ISA не має модуля (роль поза каталогом); B — M42 = CPU-ISA, тоді INK шукає інший слот; C — дві identity, потрібне розширення каталогу/нові ID рішенням; D — `OPEN`, контракт CPU-ISA не створюється.

### M43 — `SUBIT-ATLAS` vs `SUBIT-ENGINE`
- **Джерела:** doc01 рядок 1034 (`SUBIT-ATLAS`), `modules.yaml` рядок 301; doc02 рядок 232, doc03 рядок 216 (`SUBIT-ENGINE`).
- **Характер:** `IDENTITY_COLLISION` + `ROLE_CONFLICT` + `DEPENDENCY_CONFLICT`: `ENGINE` — споживач `C-CPU-001`; `CHESS → ENGINE` у doc03 §13.1; `ATLAS` не має контрактного зв'язку; у doc01 `ENGINE` відсутній.
- **Докази тотожності:** відсутні (немає ні спільного контракту, ні рішення, ні семантичного доказу). **Докази різності:** різні назви/описи/зв'язки; `ENGINE` має контрактні зв'язки, `ATLAS` — ні; але це не формальний доказ різних identity.
- **Що вирішує власник:** **D-08** (окремо): (а) дві різні versioned-identity `ATLAS` і `ENGINE`; (б) одна identity лише за наявності доказу (його немає); (в) залишити `OPEN`. C-02 рекомендує (а), але це рекомендація, не факт. **M43 не отримує нової назви чи ролі від C-03.**
- **Наслідки:** (а) обидві зберігаються; `ENGINE` отримує контракт/роль, `ATLAS` — окрему identity (потрібен слот/нове ID рішенням); (б) без доказу заборонено (порушує Rule 3); (в) `CHESS → ENGINE` лишається непідтвердженим, Q3 не може замкнути роль.

### M49 — `SUBIT-CAT` vs `SUBIT-∞` vs `SUBIT-INFINITY`
- **Джерела:** doc01 рядок 1138 (`SUBIT-CAT`), `modules.yaml` рядок 343; doc02 рядок 246 (`SUBIT-∞`); doc03 рядок 238 (`SUBIT-INFINITY`); doc02/03 мають `NAME_VARIANT`; v6.14.5 §19.3 і застереження Q-001 рядок 1085; система `SUBIT-∞` згадується в README/v6.14.x.
- **Характер:** `IDENTITY_COLLISION` + `NAME_VARIANT` + `SYSTEM_NAME_CONFLICT` (назва системи vs назва модуля). `SUBIT-∞` як назва системи не доводить identity M49.
- **Докази тотожності:** відсутні; збіг символу `∞` не є доказом. **Докази різності:** різні назви; система й модуль — різні типи об'єктів (потребує окремого рішення).
- **Що вирішує власник:** **D-09A** (окремо): identity/назва M49; і **D-09C** — правопис `∞` vs `INFINITY` (разом із M64); також питання, чи `SUBIT-∞` є системою, а не модулем (поза D-09A, окреме).
- **Наслідки:** `SUBIT-CAT` — зберегти doc01-назву; `SUBIT-∞`/`SUBIT-INFINITY` — канонізувати систему/модуль; будь-який вибір впливає на M64 і системні документи; жоден варіант не створює аліас без доказу.

### M64 — `SUBIT-∞` vs `SUBIT-VERIFICATION-∞` vs `SUBIT-VERIFICATION-INFINITY`
- **Джерела:** doc01 рядок 1352 / `modules.yaml` рядок 448 (`SUBIT-∞`); doc02 (`SUBIT-VERIFICATION-∞`); doc03 (`SUBIT-VERIFICATION-INFINITY`); `NAME_VARIANT` doc02↔doc03; doc01 M64 — `SUBIT-∞`.
- **Характер:** `IDENTITY_COLLISION` + `NAME_VARIANT`; збіг doc01 `M64 = SUBIT-∞` із назвою системи `SUBIT-∞` (не доказ тотожності; можлива колізія назв системи й модуля).
- **Докази тотожності:** відсутні. **Докази різності:** назви різні; семантика не перевірена.
- **Що вирішує власник:** **D-09B** (окремо) — identity/назва M64; **D-09C** — правопис; окремо — чи пов'язаний M64 із системою `SUBIT-∞`.
- **Наслідки:** вибір doc01 (`SUBIT-∞`) створює колізію з системною назвою; вибір `VERIFICATION-∞`/`VERIFICATION-INFINITY` відокремлює модуль від системи; жоден варіант не вирішує M49 автоматично.

## 4. Наслідки варіантів A/B/C/D для кожного конфлікту

| Варіант | Що означає | Наслідки для identity/реєстру | Наслідки для залежностей/контрактів | Ризик |
| :-- | :-- | :-- | :-- | :-- |
| **A** | Канонічна identity — doc01/yaml-лінійка; doc02/03-назва стає історичною або іншою identity | `Mxx` зберігає doc01-назву; doc02/03-назва потребує окремого запису/слота; реєстр оновлюється рішенням | Залежності/контракти doc03, що посилаються на doc02/03-назву (напр., `SUBIT-ENGINE`, `CPU-ISA`, `RUNTIME`), стають «нерозпізнаними» або потребують перемапінгу; Q3-B стає природним | Втрата ролей/контрактів doc02/03; конфлікт із `contracts.yaml` |
| **B** | Канонічна identity — doc02/03-лінійка | doc01-назва стає історичною; `modules.yaml`/коди потребують узгодження (коди doc01 залишаються) | Контракти doc03 зберігаються; doc01-залежності/назви стають історичними; Q3-A природний | Розрив із doc01 v0.1.0 і 39-ма записами; потрібні нові ID/слоти для doc01-назв |
| **C** | Дві різні versioned-identity; жодна не зникає | Потрібні два `stable_id`/слоти; одного `Mxx` недостатньо; потрібне рішення про нові ID або розщеплення слота | Обидві лінійки зберігаються; контракти прив'язуються до конкретної identity; зростає обсяг реєстру | Найбільша складність; ризик створити сутності без доказу різності (але це явне рішення, не доказ) |
| **D** | Залишити `OPEN`/`DEFERRED` | Нічого не канонізується; `Mxx` лишається слотом із двома записами | Залежності/контракти не можна вважати остаточними; Q3 лишається умовною | Неможливо замкнути каталог/реалізацію; але це чесний стан |

**Заборона:** жоден варіант не реалізується в C-03; C — це лише фіксація рішення власника, а не доказ тотожності. Аліас (`SEMANTIC_ALIAS`) не створюється без `Evidence` + `DecisionRecord`.

## 5. Пов'язані конфлікти поза 39

- **M41 `SUBIT-CHESS`:** назва збігається в усіх 4 джерелах, але `DEPENDENCY_CONFLICT`: doc03 §13.1 має `CHESS → ENGINE` і `CHESS → REASONING` (відсутні в doc01); `C-CHESS-001` є в doc03 §13.2, але відсутній у `contracts.yaml`; пілот HOPF — артефакт, не `CONFORMANCE_VERIFIED`.
- **M30 `SUBIT-LIPIDOME`:** збіг у всіх 4 джерелах; в ERRATA помилково включений у діапазон 39 — виправити діапазон (D-13), не створювати конфлікт.
- **M37 `SUBIT-CPU`:** збіг назв; роль/межі з CPU-ISA і ENGINE — `ROLE_CONFLICT`/`UNKNOWN` (див. C-03.5), не identity-конфлікт.
- **Q-004 (сховище) / Q-005 (версії):** у doc03 §16 залишаються відкритими; не входять у 39.

## 6. Висновок

1. **39 конфліктів підтверджено** незалежною перевіркою; **25 збігів** підтверджено; **2 `NAME_VARIANT`** підтверджено. Це збігається з C-02 B4/B6 і `SUBIT_64_IDENTITY_CONFLICTS_v1.0.md`.
2. **Жоден конфлікт не вирішено**; доказів тотожності немає; доказів різності identity також немає — є лише відмінність назв/описів.
3. **M43, M49, M64 вимагають окремих рішень** (D-08, D-09A, D-09B) і не входять до пакетного D-07. **M36/M38/M42** вимагають індивідуальних D-07-Mxx, але пов'язані з D-03 (роль RUNTIME/CPU-ISA).
4. **Статус:** `CONFIRMED` (кількість і перелік); `UNKNOWN` (семантична тотожність/різність); рішення — за власником.
