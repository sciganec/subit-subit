# SUBIT Versioned Identity Model — концептуальна специфікація v1.0

**Репозиторій:** `sciganec/subit-subit`, `main`, HEAD `bf17a643c2dbdb1d529e5e0b72e0a2b030866819`. **Дата підготовки:** 20.12.2026.  
**Статус:** `IDENTITY_MODEL: SPECIFICATION_READY`; це проєкт моделі, не реалізація, не зміна реєстру й не затвердження канону.  
**Принцип:** `DO NOT COLLAPSE — CONTEXTUALIZE`; `IDENTITY ≠ ID ≠ NAME ≠ ROLE ≠ CONTEXT ≠ STATE`; `DEFINITION ≠ IMPLEMENTATION`.

## 1. Мета, межі, нецілі

**Мета:** описати концептуальну систему обліку ідентичності модулів SUBIT, їхніх назв, визначень, версій, походження, контекстів, відношень, статусу реалізації, доказів і конфліктів так, щоб:
- 39 конфліктів ідентичності між doc01, doc02, doc03 зберігалися, а не зникали;
- історичні назви й визначення не втрачалися;
- канонічний шар формувався лише рішеннями власника з provenance та версією;
- жоден документ не прирівнювався до реалізації, а координата — до ідентичності чи стану.

**У межах:** 11 обов'язкових сутностей (Stable ID, Canonical Name, Historical Name, Definition, Version, Provenance, Context, Relations, Implementation Status, Evidence, Conflict Status) і допоміжні сутності; правила 1–7 та додаткові правила; концептуальна валідація й governance.

**Не є метою:** змінювати doc01/doc02/doc03/`modules.yaml`/`contracts.yaml`/ERRATA/CI/валідатор; перейменовувати M01–M64; створювати нові ID; затверджувати канонічний каталог; вирішувати 39 конфліктів; пропонувати конкретну реалізацію (YAML/JSON/БД/код).

**Джерела моделі (доказова база):**
- doc03 v1.0 (`ARCHITECTURE DRAFT`), §2.1–2.2 (рядки 71–119): `Mxx` стабільний, назва може змінюватися, ID/назва/версія/специфікація/реалізація розрізняються; §2.3 (121–143): ID, координатний стан, внутрішній стан, версія не взаємозамінні; §14.1 (1171–1183): заборона перейменування ID, втрати історії, зміни семантики без версії/ChangeRequest; §15 (1229–1231): `Реалізація: NOT VERIFIED`.
- doc01 v0.1.0, 14.11.2026: §3 (104–186), §14 (1407–1434), рядки 2520–2524 — каталог і координатна бієкція як чернетка, без повних специфікацій.
- doc02 v1.0.0 DRAFT: рядки 174, 260 — назви й координати потребують звірки; групи ME/WE/YOU/THEY не доведені.
- doc06 v0.1.0 DRAFT: CORE-контракти й версіонування (немає каталогу 64 модулів).
- v6.14.5: §19.3 рядок 1085 (застереження Q-001), §21 рядки 1264–1268 (Q-001…Q-005 OPEN).
- v6.14.4 рядки 27, 522, 830; ERRATA_v6.14.4 рядок 50 — модельний вибір ALT-12.
- `contracts.yaml` v0.1.0: `C-CORE-003` Context (рядки 18–23), `C-VERIFICATION-001` статуси `NOT_SPECIFIED … VERIFIED` (рядки 54–59); `modules.yaml` v0.1.0 (64 коди 0…63, поле `when` відсутнє); README 35–46 (`лише специфікація`, `IMPLEMENTED (conformant) ⛔`).
- `SUBIT_64_IDENTITY_CONFLICTS_v1.0.md`, `SUBIT_64_ARCHITECTURE_MAP_v1.0.md`, `SUBIT_64_MODULE_RECONSTRUCTION_v1.0.md` — реконструкція й класифікація.

## 2. Базові принципи й статуси доказів

**Принципи:** (1) джерело первинне — запис без джерела не є доказом; (2) історія append-only; (3) конфлікт — це об'єкт, а не помилка, яку треба приховати; (4) рішення власника — єдине джерело канонічної зміни; (5) різні виміри (ідентичність, назва, визначення, версія, координата, контекст, стан, реалізація) мають різні типи записів.

**Статуси доказу:** `CONFIRMED`, `SUPPORTED`, `HYPOTHESIS`, `UNKNOWN`, `CONFLICTED`.  
**Статуси назви** (з doc03 §3.1, рядки 155–158): `PROVISIONAL`, `CANONICAL-CANDIDATE`, `CONFIRMED`; `CONFIRMED` не ставиться без рішення/звірки.  
**Статуси реалізації** (не змішувати зі статусом назви; орієнтир — doc03 `C-VERIFICATION-001`, рядки 54–59): `NOT_SPECIFIED`, `SPECIFIED`, `IMPLEMENTED`, `TESTED`, `VERIFIED`, `FAILED`, `BLOCKED`; додатково для опису стану документа/прототипу: `CONCEPT_ONLY`, `SPEC_ONLY`, `PARTIAL_PROTOTYPE`, `DEMO_APP`, `CONFORMANCE_VERIFIED` (класи з P3).  
**Статуси конфлікту:** `OPEN`, `UNDER_REVIEW`, `DECIDED`, `DEFERRED`; після рішення конфлікт не видаляється, а отримує посилання на рішення.

## 3. Концептуальна метамодель

```text
SourceVersion (документ + версія + дата + хеш)
      │ містить
      ▼
SourceSlot (наприклад, doc01:M43, doc03:M43) ──(mapping, evidence, decision?)──► ModuleIdentity
                                                                                      │
ModuleIdentity (Stable ID)                                                           │
   ├── 1..* NameRecord (Canonical Name — не більше одного на реліз; Historical Name — 1..*)
   ├── 1..* DefinitionRecord (текст/формальне визначення, версія, джерело, статус)
   ├── 1..* VersionRecord (історія змін identity/назви/визначення)
   ├── 1..* ProvenanceRecord (джерело, лінійка, рішення, дата, хеш)
   ├── 0..* ContextRef (посилання на Context, C-CORE-003)
   ├── 0..* Relation (типізований зв'язок з іншою identity/версією)
   ├── 0..* CoordinateBinding (опційно; схема SUBIT-64, версія, доказ, статус)
   ├── 0..* StateReference (динамічний стан/контекстне посилання; не ідентичність)
   ├── 1 ImplementationStatus (поточна оцінка; історія окремо)
   ├── 0..* EvidenceRecord
   └── 0..* ConflictRecord (відкриті/вирішені; не видаляються)
```

**Ключове рішення метамоделі:** `SourceSlot` (запис `Mxx` у конкретному джерелі/версії) **не є** автоматично `ModuleIdentity`. Зв'язок `SourceSlot → ModuleIdentity` встановлюється лише з доказом і/або рішенням власника. Якщо доказу немає, слот лишається окремим об'єктом, а розбіжність — `ConflictRecord`. Це прямо відповідає факту: один `Mxx` у doc01 і doc02/03 позначає різні сутності для 39 ID.

## 4. Обов'язкові сутності

| Сутність | Визначення | Ключові поля (концептуально) | Кардинальність / примітки |
| :-- | :-- | :-- | :-- |
| **Stable ID** | Постійний ідентифікатор identity-запису; не змінюється при перейменуванні, зміні версії/реалізації/контексту/стану | `stable_id`, `identity_kind`, `created_by_decision`, `status`, `valid_from` | 1 на `ModuleIdentity`; не обов'язково дорівнює legacy `Mxx`; новий ID не створюється без рішення власника |
| **Canonical Name** | Затверджена назва identity для конкретного канонічного релізу | `name`, `valid_from_version`, `decision_ref`, `status`, `supersedes` | 0..1 на реліз; 0 → канонічної назви немає (стан `NOT_APPROVED`); не є аліасом |
| **Historical Name** | Будь-яка назва, зафіксована в джерелі/версії, включно з `PROVISIONAL`, `CANONICAL-CANDIDATE`, попередніми канонічними | `name`, `source`, `locator`, `valid_from_source_version`, `status`, `note` | 1..*; не видаляється; не означає тотожності |
| **Definition** | Опис/формальне визначення сутності з джерела або рішення | `definition_id`, `text_or_ref`, `language`, `formality_level`, `source`, `status` (CONFIRMED…CONFLICTED) | 1..*; різні визначення можуть співіснувати; не зливаються без доказу |
| **Version** | Версія identity-запису, назви або визначення | `version`, `version_type` (identity/name/definition/coordinate), `change_class`, `previous_version`, `decision_ref` | 1..*; семантична зміна визначення — нова версія; версія не дорівнює версії реалізації |
| **Provenance** | Походження запису: джерело, місце, дата, автор/рішення, хеш | `provenance_id`, `source_id`, `source_version`, `locator` (файл/розділ/рядки), `observed_at`, `hash`, `decision_ref` | 1..*; без provenance запис не вважається доказовим |
| **Context** | Умови застосування/значення (не ідентичність): посилання на `Context(context_id, scope, environment, conditions, perspective, temporal_scope)` | `context_ref`, `context_id`, `scope`, `validity`, `source` | 0..*; контекст може бути множинним; не змінює Stable ID |
| **Relations** | Типізовані зв'язки між identities/версіями: dependency, provider/consumer, alias-proven, conflict, derived-from, implements, supersedes | `relation_id`, `type`, `from`, `to`, `direction`, `evidence`, `status` | 0..*; `alias` дозволений лише з доказом `SEMANTIC_ALIAS`; залежності не тотожні контрактам |
| **Implementation Status** | Оцінка фактичної реалізації identity/версії | `status`, `evidence_ref`, `as_of`, `scope`, `conformance` (`NOT_VERIFIED` за замовчуванням) | 1 поточна + історія; не виводиться з наявності файлу/назви |
| **Evidence** | Окремий доказовий запис | `evidence_id`, `claim`, `source`, `locator`, `quote_or_hash`, `status` (CONFIRMED/SUPPORTED/HYPOTHESIS/UNKNOWN/CONFLICTED), `limitations`, `asserted_at` | 0..*; кожне істотне твердження посилається на Evidence |
| **Conflict Status** | Стан конфлікту як об'єкта аудиту | `conflict_id`, `class` (IDENTITY_COLLISION, ROLE_CONFLICT, …), `involved_objects`, `sources`, `status`, `decision_ref` | 0..*; не видаляється; після рішення зберігає історію |

**Допоміжні сутності:** `SourceVersion` (документ, версія, дата, хеш); `SourceSlot` (конкретне входження `Mxx` у джерелі); `CoordinateScheme` (SUBIT-64: `WHO × WHERE × WHEN = 64`, версія кодування `code6`); `CoordinateBinding` (identity + scheme_version + coordinate + evidence + status; опційний); `StateReference` (посилання на динамічний стан/контекст, не ідентичність); `DecisionRecord` (рішення власника: ID, питання, вибір, дата, обґрунтування, наслідки, підпис); `ChangeRequest` (за doc03 §14.1: `affected_modules`, `reason`, `compatibility_impact`, версія).

## 5. Правила моделі

### Правило 1. Stable ID не змінюється через перейменування
- `stable_id` є незмінним атрибутом `ModuleIdentity`; перейменування створює новий `NameRecord` і `VersionRecord`, але не змінює `stable_id` і не створює нову identity.
- Зміна `stable_id` можлива лише як явне рішення про нову identity (розділення/об'єднання) з `DecisionRecord` і `ChangeRequest`.
- Legacy `Mxx` не стає автоматично `stable_id`: спочатку потрібне відображення `SourceSlot → ModuleIdentity` з доказом.
- **Джерело:** doc03 §2.1–2.2 (рядки 71–119); §14.1 (1171–1183). **Статус:** `CONFIRMED` як вимога doc03; застосування до конкретних 39 ID — рішення власника.

### Правило 2. Історичні назви не зникають
- Кожна назва з кожного джерела/версії зберігається як `Historical Name` з provenance (джерело, версія, рядок, дата).
- Заборонено видаляти, переписувати або приховувати історичну назву; зміна статусу назви додає новий запис, а не перезаписує старий.
- Історична назва не стає `Canonical Name` і не стає аліасом автоматично.
- **Джерело:** doc03 §2.2 (119); §14.1 (1171–1183); принцип репозиторію «незворотність історії» (README рядок 258). **Статус:** `CONFIRMED` як принцип; реалізація відсутня.

### Правило 3. Різні визначення не об'єднуються без доказів
- Два визначення (з різних джерел/версій) зберігаються як окремі `DefinitionRecord`; об'єднання (`merge`) можливе лише за наявності `Evidence` зі статусом `CONFIRMED`/`SUPPORTED`, яке прямо доводить тотожність сутності, та `DecisionRecord` власника.
- Збіг назви, номера `Mxx`, опису або теми не є доказом тотожності; відмінність назв не є доказом різних сутностей — обидва випадки потребують перевірки.
- `SEMANTIC_ALIAS` дозволений лише для доведеної тотожності; інакше — `IDENTITY_COLLISION` або `UNKNOWN`.
- **Джерело:** doc03 §2.1–2.2; 39 конфліктів (`SUBIT_64_IDENTITY_CONFLICTS_v1.0.md`); doc03 §14.1. **Статус:** `CONFIRMED` як вимога; доказів тотожності для 39 ID немає.

### Правило 4. Конфлікти зберігаються як окремі об'єкти аудиту
- Кожна суперечність між джерелами/версіями/назвами/ролями/залежностями/координатами створює `ConflictRecord` з класом, учасниками, джерелами, доказом і статусом.
- `ConflictRecord` не видаляється після рішення; він отримує `status=DECIDED` і `decision_ref`, а учасники — нові версії/записи.
- Відкритий конфлікт блокує автоматичне поширення канонічної назви/координати/реалізації на спірні ID.
- **Джерело:** doc03 §14.1 (1171–1183); §16 Q-001…Q-003; класифікація P2. **Статус:** `CONFIRMED` як принцип; 39 відкритих `IDENTITY_COLLISION` + 2 `NAME_VARIANT` зафіксовано.

### Правило 5. Документальне визначення не прирівнюється до програмної реалізації
- `Definition`/`ImplementationStatus`/`Evidence` — різні сутності; `Implementation Status` не виводиться з наявності документа, HTML-файлу, назви або слова «ENGINE».
- Можливі статуси: `NOT_SPECIFIED`/`SPECIFIED`/`IMPLEMENTED`/`TESTED`/`VERIFIED`/`FAILED`/`BLOCKED` (doc03 `C-VERIFICATION-001`, рядки 54–59); `VERIFIED` — лише з відтворюваним доказом (`CONFORMANCE_VERIFIED`).
- Приклад фактичного стану: 61 модуль — `CONCEPT_ONLY`, M37 — `SPEC_ONLY`, M41 — `PARTIAL_PROTOTYPE` (пілот HOPF), M50 doc01 — `DEMO_APP`; `CONFORMANCE_VERIFIED` — 0.
- **Джерело:** doc03 §15 (1229–1231); README 35–46; doc01 2520–2524; `SUBIT_64_ARCHITECTURE_MAP_v1.0.md`. **Статус:** `CONFIRMED`.

### Правило 6. Наявність координати не доводить відповідність стану SUBIT-64
- `CoordinateBinding` і `StateReference` — окремі версійовані сутності; вони не змінюють `Stable ID`, `Canonical Name` і `Definition`.
- Наявність 6-бітового `code`, поля `who`/`where` або збігу «64 модулі ↔ 64 коди» не є доказом семантичної відповідності стану; потрібен `Evidence` і рішення власника.
- Заборонено: автоматичне `Mxx → code6`, `Mxx → SUBIT-STATE`, `name → state`; інваріант `M37 ≠ SUBIT-STATE-37` зберігається.
- **Джерело:** doc01 §14 п. 6 (1432); doc03 §2.3 (121–143); doc02 174, 260; v6.14.5 1085; ALT-12 (v6.14.4 27, 522, 830; ERRATA_v6.14.4 50). **Статус:** `CONFIRMED` як заборона; семантична відповідність — `UNKNOWN`.

### Правило 7. Зміни канонічної ідентичності мають provenance та версію
- Будь-яка зміна `Canonical Name`, `Definition`, `CoordinateBinding`, `Relations` або `Stable ID` потребує: `DecisionRecord` власника, `ChangeRequest` за doc03 §14.1, нової `Version`, `Provenance` і запису `compatibility_impact`.
- Канонічна ідентичність без provenance/версії не вважається чинною; попередні версії не видаляються.
- **Джерело:** doc03 §14.1 (1171–1183); §15 (1229–1231); doc06 (версіонування/сумісність). **Статус:** `CONFIRMED` як вимога; рішень/версій ще немає.

### Додаткові правила
- **Правило 8 (авторитет):** лише `DecisionRecord` власника створює/змінює канонічний шар; документи, реєстри й валідатори є джерелами доказів, а не рішеннями.
- **Правило 9 (заборона тихого аліаса):** `alias` без `Evidence` і рішення заборонений; `Historical Name` не є аліасом.
- **Правило 10 (подвійне зберігання вимірів):** назва, визначення, версія, координата, контекст, стан, реалізація мають окремі типи записів і не перезаписують один одного.
- **Правило 11 (референційна цілісність):** контракт/залежність має посилатися на `ModuleIdentity`/версію або на явно позначений `SourceSlot` зі статусом; «нерозпізнана назва» не приховується.
- **Правило 12 (аудит):** кожна валідація й зміна залишає незмінний слід (хто, коли, на підставі чого).

## 6. Приклади записів (концептуальні, не рішення)

### 6.1. M37 / SUBIT-CPU (25 ID зі збігом назв)
- `SourceSlot`: doc01:M37 `SUBIT-CPU`; doc02:M37; doc03:M37; yaml:M37 — назви збігаються (`CONFIRMED` назва; семантика — `UNKNOWN`).
- `Historical Names`: `SUBIT-CPU` (у всіх перевірених джерелах; v6.14.5 §19.3).
- `Canonical Name`: `NOT_APPROVED` (попередній кандидат — `SUBIT-CPU`; статус doc03/yaml — `PROVISIONAL`).
- `Definition`: doc01 936–948; doc02 §11.5 515–529; `C-CPU-001` provider; статус `CONFIRMED` як текст, `CONFLICTED` щодо меж з CPU-ISA/ENGINE.
- `CoordinateBinding` (не затверджено): doc01 `code=011110` (who=YOU, where=SOUTH; поле `when` у yaml відсутнє; біти WHEN у doc01 — «10» = SPRING за таблицею doc01 §3.3, але це не перевірено семантично); статус `UNKNOWN`, не є ідентичністю.
- `Implementation Status`: `SPEC_ONLY` (`spec/subit_cpu/…md`; коду/тестів немає); `CONFORMANCE_VERIFIED` — ні.
- `Evidence`: реконструкція M37; `C-CPU-001`; архітектурна карта.

### 6.2. M43 / SUBIT-ATLAS ↔ SUBIT-ENGINE (конфлікт)
- `SourceSlot`: doc01:M43 `SUBIT-ATLAS` (рядок 1034); doc02:M43 `SUBIT-ENGINE` (рядок 232); doc03:M43 `SUBIT-ENGINE` (рядок 216); yaml:M43 `SUBIT-ATLAS` (рядок 301).
- `ModuleIdentity`: НЕ ВИРІШЕНО. Два варіанти: (а) дві різні versioned-ідентичності `ATLAS` і `ENGINE` (рекомендовано моделлю C); (б) одна identity лише за доказом тотожності (доказу немає).
- `ConflictRecord`: `CONFLICT-M43`, клас `IDENTITY_COLLISION` + `ROLE_CONFLICT` + `DEPENDENCY_CONFLICT`, статус `OPEN`.
- `Relations`: ENGINE — споживач `C-CPU-001`; CHESS → ENGINE (§13.1); ATLAS — жодного контрактного зв'язку.
- `Implementation Status`: `CONCEPT_ONLY` (коду/тестів немає).
- `Canonical Name`: відсутня (`NOT_APPROVED`).

### 6.3. M49 і M64 / SUBIT-∞ (подвійний конфлікт + назва системи)
- M49: doc01 `SUBIT-CAT`; doc02 `SUBIT-∞`; doc03 `SUBIT-INFINITY`; yaml `SUBIT-CAT`. Класи: `IDENTITY_COLLISION` + `NAME_VARIANT` (doc02↔03) + неоднозначність із системною назвою `SUBIT-∞`.
- M64: doc01 `SUBIT-∞`; doc02 `SUBIT-VERIFICATION-∞`; doc03 `SUBIT-VERIFICATION-INFINITY`; yaml `SUBIT-∞`. Класи: `IDENTITY_COLLISION` + `NAME_VARIANT` (doc02↔03).
- `ModuleIdentity` для системи `SUBIT-∞` (README, v6.13.39, v6.14.x) — окрема сутність; ототожнення системи з M49 або M64 не доведено (`UNKNOWN`).

### 6.4. M41 / SUBIT-CHESS (збіг назв + частковий прототип)
- Назва однакова: doc01 998, doc02 230, doc03 214, yaml 287; `Canonical Name` — `NOT_APPROVED` (кандидат `SUBIT-CHESS`).
- `Implementation Status`: `PARTIAL_PROTOTYPE` — лише пілот голономії HOPF (`spec/subit_hopf/src/chess_holonomy_pilot.py`, тест; README HOPF 18, 21, 36; v6.14.5 482); це не повна реалізація M41 і не `CONFORMANCE_VERIFIED`; зв'язок з ID — лише за назвою.
- `ConflictRecord`: `DEPENDENCY_CONFLICT` (CHESS → ENGINE/REASONING у doc03 §13.1; у doc01 цих назв немає; `C-CHESS-001` відсутній у `contracts.yaml`).

## 7. Концептуальні правила валідації (не код)

| ID | Правило | Наслідок порушення |
| :-- | :-- | :-- |
| V-01 | `stable_id` унікальний і незмінний у межах identity | Помилка цілісності; заборона публікації канонічного шару |
| V-02 | `Canonical Name` має `DecisionRecord` власника і `valid_from_version` | Назва не є канонічною; статус `NOT_APPROVED` |
| V-03 | Кожна `Historical Name` має provenance (джерело, версія, рядок) | Запис не доказовий; `UNKNOWN` |
| V-04 | `alias` має `Evidence` тотожності й рішення | Заборона аліаса; лишається `ConflictRecord` |
| V-05 | Відкритий `ConflictRecord` не дозволяє автоматично призначити канонічну назву/координату/роль спірному ID | Статус `OPEN` блокує канонізацію |
| V-06 | `CoordinateBinding` має `CoordinateScheme` + версію + `Evidence` + статус; не виводиться з `Mxx` | `UNKNOWN`; заборона `Mxx ↔ state` |
| V-07 | `Implementation Status` має `EvidenceRecord`; `VERIFIED`/`CONFORMANCE_VERIFIED` — лише з відтворюваним доказом | Зниження до `SPECIFIED`/`UNKNOWN` |
| V-08 | Кожне посилання реєстру/контракту вказує на `ModuleIdentity`, `SourceSlot` або `Historical Name` зі статусом | «Нерозпізнане посилання» не приховується |
| V-09 | Зміна `Canonical Name`/`Definition`/`Relations`/`CoordinateBinding` має `ChangeRequest`, версію, provenance | Зміна нечинна |
| V-10 | `ConflictRecord` не видаляється; рішення додає `DECIDED` + `decision_ref` | Втрата історії; заборона |
| V-11 | `Context`/`StateReference` не змінюють `Stable ID` і не дорівнюють йому | Помилка типізації |
| V-12 | Статус назви (`PROVISIONAL`/`CANONICAL-CANDIDATE`/`CONFIRMED`) і статус реалізації — окремі поля | Заборона змішування |

## 8. Governance і життєвий цикл (концептуально)

1. **Спостереження:** новий факт/назва/визначення з джерела → `Evidence` + `Historical Name`/`Definition` + provenance.
2. **Конфлікт:** якщо джерела суперечать → `ConflictRecord` (`OPEN`); жодного злиття.
3. **Рішення власника:** `DecisionRecord` (окремо для моделі, каталогу, назви, координати, ролі; не об'єднувати незалежні рішення) → `ChangeRequest` → нова `Version`.
4. **Канонічний шар:** `Canonical Name`, `CoordinateBinding`, `Relations` отримують статус лише з рішенням і provenance.
5. **Реалізація:** окремий `ImplementationStatus`; перевірка конформності — лише за наявності відтворюваного доказу.
6. **Аудит:** періодична перевірка V-01…V-12; відкриті конфлікти видимі; історія незмінна.

**Зв'язок із doc03 §14.1:** ChangeRequest має містити `affected_modules`, `reason`, `compatibility_impact`; заборонені перейменування ID, втрата історії контракту, зміна семантики без підвищення версії. **Зв'язок із doc06:** версіонування й сумісність CORE-контрактів; ця модель не змінює doc06.

## 9. Відкриті питання й обмеження моделі

- Чи `Mxx` стає `Stable ID` для канонічного шару — вирішує власник (D-05/D-07); модель не призначає нових ID.
- Чи дозволені кілька `CoordinateBinding`/`StateReference` на identity і чи обов'язкова канонічна координата — вирішує власник (D-10).
- Чи тотожні doc01- і doc02/03-семантики для 39 ID — `UNKNOWN`; модель лише зберігає конфлікти.
- Конкретна схема зберігання (YAML/JSON/БД) не визначена (Q-004 OPEN); поточна специфікація не є реалізацією.
- Поточний стан реалізації моделі: відсутній; жодних змін у реєстрі/валідаторі/CI не внесено.

## 10. Висновок

Концептуальна специфікація versioned identity model готова як проєкт: 11 обов'язкових сутностей, 7 базових і 5 додаткових правил, приклади M37/M43/M49/M64/M41, 12 правил концептуальної валідації, governance і життєвий цикл. Вона не затверджує жодної назви, ID, координати чи ролі; не змінює репозиторій; не закриває Q-001/Q-002/Q-003.

`IDENTITY_MODEL: SPECIFICATION_READY` · `CANONICAL_CATALOG: NOT_APPROVED` · `OWNER_DECISIONS: PENDING` · `REPOSITORY: UNCHANGED`
