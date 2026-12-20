# C-03.2. Versioned Identity Model — Formal Review v1.0

**Репозиторій:** `sciganec/subit-subit`. **Baseline:** `3e5f4b7d542ac9972040fa3243a59667880bb6b8`, `decisions/C-02/`.  
**Об'єкт:** `SUBIT_VERSIONED_IDENTITY_MODEL_SPEC_v1.0.md` (30 322 байти в baseline) та пов'язані положення Q-001, Q-002, Q-003, головного Decision Package.  
**Дата перевірки:** 20.12.2026. **Тип:** концептуальний review; програмна реалізація не виконувалася, код/схеми не створювалися.  
**Обмеження:** перевірка тексту й логічної структури, не формальна верифікація (немає TLA+/Alloy/Lean-специфікації); оцінка кардинальностей і життєвого циклу — за текстом C-02.  
**Статуси:** `PASS` — вимогу виконано; `PARTIAL` — принцип є, але структура неповна; `GAP` — сутність/правило відсутні або суперечливі.

## 1. Загальний висновок

Versioned Identity Model має **правильне ядро**: вона розділяє identity, назву, визначення, версію, доказ, координату, стан, контекст і реалізацію; забороняє автоматичне `Mxx → identity`, `Historical Name → Alias`, `CoordinateBinding → identity`, `StateReference → identity`; зберігає ConflictRecord після рішення; вимагає provenance і `DecisionRecord` для канонічного шару. Це відповідає принципу **DO NOT COLLAPSE — CONTEXTUALIZE**.

Однак модель **не є логічно завершеною** в поданій редакції:
1. `ModuleIdentity` є кореневою сутністю діаграми й правил, але **відсутня** в переліку 11 обов'язкових сутностей; `Stable ID` одночасно описано як сутність і як атрибут `ModuleIdentity`.
2. `Conflict Status` (таблиця) і `ConflictRecord` (правила/діаграма) — різні назви одного об'єкта; `NameRecord`, `DefinitionRecord`, `VersionRecord` не збігаються з назвами сутностей.
3. Немає сутностей `Release`/`CanonicalSnapshot` і `SourceSlotMapping`, хоча Canonical Name визначено «на реліз», а `SourceSlot → ModuleIdentity` — ключова операція для 39 конфліктів.
4. Допоміжні `StateReference`, `CoordinateBinding`, `DecisionRecord`, `ChangeRequest` не мають повних схем/кардинальностей; `DecisionRecord` і `ChangeRequest` фактично обов'язкові для governance, але названі «допоміжними».
5. Немає явної темпоральної семантики версій (діапазони чинності, порядок, незмінність знімків).
6. Словник `Implementation Status` неузгоджений із D-12 і doc03 `C-VERIFICATION-001`.

**Відповідь на питання A (попередньо, остаточно — у фінальному звіті):** **Ні**, у редакції C-02 v1.0 модель не є логічно завершеною; після внесення мінімальних структурних змін (розділ 7) вона стає придатною до затвердження як концептуальна модель. Затвердження моделі не затверджує каталог M01–M64, жодну назву, координату чи роль.

## 2. Перевірка 17 позицій C-03.2

| № | Позиція | Де в C-02 | Оцінка | Що перевірено / зауваження |
| :-- | :-- | :-- | :-- | :-- |
| 1 | **Stable ID** | Spec §4 (таблиця), §3, Rule 1, V-01 | `PARTIAL` | Властивості незмінності правильні; але Stable ID — атрибут `ModuleIdentity`, а не самостійна сутність. Немає схеми зв'язку `legacy Mxx → stable_id` (лише принцип «не автоматично»). Потрібно визначити, чи `stable_id` = `Mxx` після рішення, чи новий ID. |
| 2 | **SourceSlot** | Spec §4 helper, §3, Rule 1, V-08 | `PARTIAL` | Принцип «слот ≠ identity» чіткий. Але немає сутності `SourceSlotMapping` з полями `from_slot`, `to_identity`, `evidence`, `cardinality`, `decision_ref`; не визначено many-to-many і заборону неявного злиття слотів. |
| 3 | **ModuleIdentity** | Spec §3 (діаграма), Rule 1, V-08 | `GAP` | Сутність використовується, але не входить до 11 обов'язкових і не має таблиці полів/кардинальності. Без неї `Stable ID` не має власника. Потрібно додати як кореневу сутність (атрибути: `module_identity_id`, `stable_id`, `identity_kind`, `status`, `created_by_decision`). |
| 4 | **Canonical Name** | Spec §4, Rule 2, V-02 | `GAP` | «0..1 на реліз» не формалізовано: сутності `Release`/`CanonicalSnapshot` немає. Не вказано, чи реліз — це версія моделі, каталогу, пакета C-xx або продукту. Потрібно додати `Release` і прив'язати `release_id`. |
| 5 | **Historical Name** | Spec §4, Rule 2, V-03 | `PASS` | Зберігається назавжди, має provenance, не є аліасом і не стає каноном автоматично. Потрібно лише узгодити назву `NameRecord` із сутністю Historical Name. |
| 6 | **Definition** | Spec §4, Rule 3, V-09 | `PASS` (з редакційним) | Кілька визначень співіснують; merge лише з доказом `CONFIRMED`/`SUPPORTED` і рішенням. Назва `DefinitionRecord` у Rule 3 має бути уніфікована з `Definition`. |
| 7 | **Version** | Spec §4, Rule 7, V-09 | `PARTIAL` | Версія є, попередні версії не видаляються, але немає `valid_from`/`valid_to`, порядку версій, правила `supersedes` для всіх типів, визначення «семантичної зміни» і знімка (snapshot) на реліз. Без цього історичні стани можна зберегти лише описово. |
| 8 | **Provenance** | Spec §4, Rule 2, 7 | `PASS` | Джерело, версія, locator, дата, хеш, `decision_ref`; без provenance запис не доказовий. Вимога достатня. |
| 9 | **Context** | Spec §4, Rule 6, V-11 | `PARTIAL` | Посилання на `Context(context_id, scope, environment, conditions, perspective, temporal_scope)` є, але не визначено тип зв'язку `ContextBinding` (обов'язковість, кратність, provenance); `Context` не має окремого правила валідації, крім V-11. |
| 10 | **Relations** | Spec §4, Rule 9, V-04, V-08 | `PARTIAL` | Типи перелічені; alias лише з `Evidence` + рішенням. Бракує: (а) окремої сутності/правила для `Alias` (зараз це лише тип Relations); (б) обмеження, що `alias` не замінює `Canonical Name`; (в) типізації `provider/consumer` окремо від `dependency` (у тексті вже сказано «залежності не тотожні контрактам»). |
| 11 | **Implementation Status** | Spec §4, Rule 5, V-07, V-12 | `PARTIAL` | Принцип «не виводити з документа/файлу/назви» правильний. Але словник статусів суперечливий (див. §5): `NOT_VERIFIED` vs `VERIFIED`, `SPEC_ONLY` vs `SPECIFIED`, `CONCEPT_ONLY`/`DEMO_APP`/`PARTIAL_PROTOTYPE` змішані зі станами реалізації. «1 поточна + історія» не має окремої сутності історії. |
| 12 | **Evidence** | Spec §4, Rule 3–7, V-03/V-07 | `PASS` | Окремий запис із `claim`, джерелом, locator, статусом, обмеженнями. Потрібно лише вказати, що `EvidenceStatus` і `RegistryStatus` — різні поля (див. C-03.1 F-03). |
| 13 | **ConflictRecord** | Spec §3/§5 Rule 4, V-05, V-10 | `PASS` за змістом, `GAP` за назвою | Семантика правильна: не видаляється, після рішення `DECIDED` + `decision_ref`, блокує канонізацію. Але в таблиці сутностей він названий **Conflict Status**; потрібно уніфікувати. Також не визначено обов'язкові поля `class`, `involved_objects`, `sources`, `opened_at`, `resolved_at`, `resolution`, `compatibility_impact`. |
| 14 | **CoordinateBinding** | Spec §4 helper, Rule 6, V-06; Q-002 §6; D-10 | `PARTIAL` | `identity + scheme_version + coordinate + evidence + status`, опційний; не змінює identity. Бракує: обов'язковості/кратності (0..*), обмеження «≤1 канонічна на release» (лише в Q-002), полів `valid_from/to`, `decision_ref`, `scope`. |
| 15 | **StateReference** | Spec §4 helper, Rule 6, V-11 | `PARTIAL` | Визначено лише одним рядком: «посилання на динамічний стан/контекст, не ідентичність». Немає полів (`state_ref`, `scheme`, `state_code`, `valid_at`, `scope`, `evidence`), кардинальності, правила заборони зворотного впливу на identity. |
| 16 | **DecisionRecord** | Spec §4 helper, Rule 7, 8, V-02, V-09 | `PARTIAL` (фактично обов'язкова) | Поля є: ID, питання, вибір, дата, обґрунтування, наслідки, підпис. Але названа «допоміжною», хоча без неї не працюють канонічний шар, V-02, V-05, V-09. Потрібно підняти до обов'язкової сутності; додати `decision_scope`, `status` (PROPOSED/APPROVED/REJECTED/DEFERRED), `depends_on`, `supersedes`. |
| 17 | **ChangeRequest** | Spec §4 helper, Rule 7, V-09; doc03 §14.1 | `PARTIAL` (фактично обов'язкова) | Поля `affected_modules`, `reason`, `compatibility_impact`, версія; але не вказано, хто створює, як пов'язаний з DecisionRecord, і чи потрібен для кожного рішення D-01…D-13. Потрібно зробити обов'язковим для будь-якої зміни канонічного шару. |

## 3. Перевірка восьми обов'язкових питань C-03.2

| Питання | Вердикт | Доказ у Spec | Чого бракує |
| :-- | :-- | :-- | :-- |
| SourceSlot не плутається з ModuleIdentity | `PASS` (принцип); `PARTIAL` (структура) | §3: «`SourceSlot` … **не є** автоматично `ModuleIdentity`»; Rule 1; V-08 | Немає `SourceSlotMapping`; не вказано кардинальність і заборону many-to-one без доказу |
| Stable ID не залежить від Mxx без окремого рішення | `PASS` | Rule 1: «Legacy `Mxx` не стає автоматично `stable_id`…»; Stable ID: «не обов'язково дорівнює legacy `Mxx`» | Немає явного поля `legacy_slot_ref` / рішення D-14 про `Mxx ↔ state`; не визначено, чи `Mxx` взагалі стає `stable_id` |
| Historical Name не стає автоматичним Alias | `PASS` | Rule 2: «не стає … аліасом автоматично»; Rule 9; V-04 | Потрібно формально заборонити одночасне `Historical Name.status = ALIAS` без DecisionRecord |
| ConflictRecord не втрачається після вирішення | `PASS` за змістом | Rule 4; V-10: «не видаляється; рішення додає `DECIDED` + `decision_ref`» | Назва «Conflict Status» у §4; немає обов'язкової схеми запису |
| CoordinateBinding не змінює ідентичність | `PASS` | Rule 6; V-06; V-11 | Бракує кратності/канонічності (F-07) |
| StateReference не перетворюється на модульну ідентичність | `PASS` | Rule 6: «окремі … сутності»; V-11 | Немає схеми `StateReference` і правила «state не може бути `stable_id`» |
| Статус реалізації не виводиться з документації | `PASS` | Rule 5: «не виводиться з наявності документа, HTML-файлу, назви або слова „ENGINE“»; V-07 | Неузгоджений словник статусів; `ArtifactKind` не виділено |
| Версійність дозволяє зберігати історичні стани без перезаписування | `PARTIAL` | Rule 2: «не видаляється, не перезаписує старий»; Rule 7: «попередні версії не видаляються»; Version | Немає часових інтервалів, порядку версій, незмінних знімків (`Snapshot`), правила `supersedes` для Name/Definition; «Version» не має `valid_from/to` |

## 4. Логічна несуперечність: знайдені структурні дефекти

1. **Два власники identity.** `Stable ID` у таблиці §4 описано як «постійний ідентифікатор identity-запису» й «1 на `ModuleIdentity`», але `ModuleIdentity` відсутній у переліку сутностей. Це порушує референційну цілісність V-08: посилання на `ModuleIdentity` веде до сутності, якої немає в моделі.
2. **Омонімія Conflict Status / ConflictRecord.** V-05, V-10 і Rule 4 посилаються на `ConflictRecord`; §4 визначає `Conflict Status`. Неможливо побудувати словник даних без вибору: `ConflictRecord` — сутність, `status` — її поле.
3. **Незамкнений життєвий цикл Canonical Name.** Властивість «0..1 на реліз» не має `Release`; незрозуміло, до чого прив'язувати `valid_from_version`. Це блокує D-05 і D-07.
4. **Неповна модель зв'язку джерел.** `SourceSlot → ModuleIdentity` зображено стрілкою з `mapping`, але немає сутності, полів, кардинальності та правил конфлікту двох слотів з одного джерела на одну identity.
5. **Версійність без часової семантики.** `Version` містить `previous_version`, але не має `valid_from`, `valid_to`, `supersedes`, `version_order`; `Definition`/`Historical Name` не мають версійного посилання в таблиці. Твердження «історичні стани зберігаються» є, але механізм відтворення стану на дату не визначений.
6. **Поля Governance-сутностей необов'язкові.** `DecisionRecord` і `ChangeRequest` фактично необхідні для `V-02`, `V-05`, `V-09`, Rule 7, але винесені в «допоміжні»; їхня відсутність робить модель нездатною відрізнити пропозицію від рішення.
7. **Неузгоджений статус реалізації.** Spec §2 дає один перелік, §4 — `NOT_VERIFIED`, doc03 §15 — інший; Rule 5 змішує стан реалізації з типом артефакту (`CONCEPT_ONLY`, `DEMO_APP`, `PARTIAL_PROTOTYPE`). Це суперечить V-12 (статус назви vs статус реалізації) і D-12.
8. **Alias не є окремою сутністю.** Це прийнятно, якщо `Alias` завжди є `Relations.type = alias-proven` із `Evidence` + `DecisionRecord`; але в переліку 17 позицій Alias відсутній, тому потрібно явно зафіксувати це рішення моделі, а не залишати непрямим.
9. **Немає правила для `StateReference`.** V-11 забороняє плутати контекст/стан з identity, але не встановлює, чи `StateReference` обов'язковий, скільки їх на identity, чи має він `state_code`/`scheme`/`valid_at`.
10. **Відсутнє поняття «канонічний знімок».** Неможливо відтворити стан каталогу на момент рішення D-xx: `Canonical Name` і `CoordinateBinding` версійовані окремо, але спільного `CanonicalSnapshot` немає.

## 5. Чи достатньо 11 обов'язкових сутностей і допоміжних структур?

**Ні.** 11 обов'язкових сутностей покривають основні виміри (ім'я, визначення, версія, provenance, контекст, зв'язки, реалізація, доказ, конфлікт), але бракує **кореневої identity-сутності, release-контексту, явного мапінгу джерел і повного governance-шару**. Мінімальний набір змін (без реалізації):

| Зміна | Тип | Мінімальний зміст |
| :-- | :-- | :-- |
| Додати `ModuleIdentity` | обов'язкова сутність | `identity_id`, `stable_id`, `identity_kind`, `status`, `created_by_decision`, `valid_from` |
| Перейменувати `Conflict Status` → `ConflictRecord` | виправлення | `conflict_id`, `class`, `involved_objects`, `sources`, `status`, `opened_at`, `resolved_at`, `resolution`, `decision_ref` |
| Додати `Release` / `CanonicalSnapshot` | обов'язкова сутність | `release_id`, `version`, `date`, `scope`, `catalog_status`, `decision_ref`, `snapshot_of` |
| Додати `SourceSlotMapping` | обов'язкова сутність | `from_slot`, `to_identity`, `mapping_type` (`SAME`/`DISTINCT`/`UNRESOLVED`), `evidence_ref`, `decision_ref`, `cardinality` (many-to-many) |
| Підняти `DecisionRecord` і `ChangeRequest` | обов'язкові | `decision_id`, `question`, `choice`, `status`, `depends_on`, `date`, `rationale`, `consequences`, `signature`; `change_id`, `affected_objects`, `reason`, `compatibility_impact`, `decision_ref`, `version` |
| Додати схему `CoordinateBinding` і `StateReference` | обов'язкова | `scheme_id`, `scheme_version`, `coordinate/state_code`, `valid_from/to`, `scope`, `evidence_ref`, `status`, `canonical` (0..1 per release — лише за D-10) |
| Додати `valid_from`/`valid_to`/`supersedes` до Version, Canonical Name, Definition, CoordinateBinding | правило | Забезпечує відтворення історичного стану без перезапису |
| Уніфікувати назви `NameRecord`/`DefinitionRecord`/`VersionRecord` | редакційне | Або визнати їх синонімами сутностей, або перейменувати в один бік |
| Явно зафіксувати `Alias` як `Relations.type = alias-proven` | рішення моделі | Без окремої сутності; заборонено без Evidence + DecisionRecord |

Після цих змін мінімальна повна модель: **18 сутностей** (17 позицій C-03 + `Release`/`CanonicalSnapshot` + `SourceSlotMapping`; з урахуванням `ModuleIdentity`) або 16 обов'язкових + 2 допоміжні, залежно від того, чи вважати `Alias` типом Relations. Це **пропозиція до D-04**, не затверджена зміна.

## 6. Трасування правил V-01…V-12 на сутності

| Правило | Сутність/поле | Статус |
| :-- | :-- | :-- |
| V-01 | Stable ID / ModuleIdentity | працює за змістом; `ModuleIdentity` не визначена в таблиці |
| V-02 | Canonical Name + DecisionRecord + `valid_from_version` | не працює без `Release` |
| V-03 | Historical Name + Provenance | працює |
| V-04 | Relations.alias + Evidence + DecisionRecord | працює; Alias не виділений |
| V-05 | ConflictRecord + status | працює за змістом; назва сутності неузгоджена |
| V-06 | CoordinateBinding + CoordinateScheme + Evidence | працює; схема неповна |
| V-07 | Implementation Status + Evidence | працює; словник статусів неузгоджений |
| V-08 | ModuleIdentity / SourceSlot / Historical Name | посилається на відсутню в таблиці ModuleIdentity |
| V-09 | ChangeRequest + Version + Provenance | працює; ChangeRequest необов'язковий |
| V-10 | ConflictRecord | працює |
| V-11 | Context / StateReference / Stable ID | працює; StateReference без полів |
| V-12 | RegistryStatus vs ImplementationStatus | принцип правильний; виконання блокується F-03 та F-06 |

## 7. Відповідь на питання C-03.2

**Чи є Versioned Identity Model логічно завершеною концептуальною моделлю?**

**Ні, не в редакції C-02 v1.0.** Це **логічно несуперечлива за задумом, але структурно незамкнена** концептуальна модель. Вона правильно забороняє передчасні ототожнення й зберігає конфлікти, але:
- не має явної кореневої сутності `ModuleIdentity`;
- має неузгоджені назви `Conflict Status`/`ConflictRecord` та `*Record`;
- не має `Release`/`CanonicalSnapshot` і `SourceSlotMapping`;
- не має часової семантики версій і повних схем `CoordinateBinding`/`StateReference`;
- виносить `DecisionRecord`/`ChangeRequest` у «допоміжні», хоча вони необхідні для канонічного шару;
- має неузгоджений словник `ImplementationStatus`.

**Умова готовності:** внести структурні зміни з §5 і узгодити F-03, F-04, F-05, F-06, F-07 з C-03.1; після цього модель можна подавати на D-04. **Затвердження D-04 не затверджує каталог M01–M64, жодну назву, координату, реалізацію чи роль.**
