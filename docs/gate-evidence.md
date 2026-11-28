# Доказ гейта · ДЗ12 / L13

**Автор:** Дмитро Сугак · **Система:** PayPilot / Verta · **Мандат:** Ship it · **Дата оформлення:** 29.11.2026.

[Репозиторій](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate) · [workflow](../.github/workflows/eval-gate.yml) · [політика](gate-policy.md) · [походження](../protocol/dataset-provenance.json).

## Прогноз перед кроком 1

[Окремий коміт ad3a159](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/commit/ad3a159) зробив до першого платного прогону, після фіксації фінального набору.

| Показник | Прогноз | Факт |
| --- | --- | --- |
| Кроки daily-workflow, без службових setup/post GitHub | 6 | 7: додав перевірку цілісності JSON і referenced traces |
| Однакові поля локального та CI-звіту | 5 із 6 | 5 із 6; відрізняється elapsed |

Перед D19 назвав конкретні ID: `DIS-006`, `DIS-002-N`, `C03-TECHMART`. Набір, очікування й gate після прогнозу не змінюю. Результат прогнозу: 3/3 названих ID впали; додаткових падінь 0/27.

## 1. Smoke і daily-шар

| Перевірка | Доказ | Результат |
| --- | --- | --- |
| Smoke без ключа та викликів | [run46197772768](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46197772768) | PASS |
| Dry-run власного L03 | hash `8b5c08a35d3a`; 30 daily / 30 запланованих агентних звернень / 0 суддів; L11 manual 6/generated 15 | PASS |
| Повний clean CI | [первинний run46197887655](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46197887655), [JSON](../reports/ci/run-clean-initial.json) | 30/30 PASS, exit0 |
| Новий CI після перевірки артефакта | [run46199368909](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46199368909), [JSON](../reports/ci/run-clean.json) | 30/30 PASS, exit0; перевірка артефакта PASS |
| Інтеграція | `docker compose run --rm -e SET=l03 -e GATE=daily -e PROFILE=clean -e DEFECTS eval`; без continue-on-error, прихованого exit або парсингу логу | перевірено |
| Збереження | Окрема перевірка шести полів та кожного trace_file; upload-artifact має always(), діагностика зберігається і при FAIL | перевірено |
| Ізоляція | У всіх 30 daily-кейсах runs1 і rule-based assertions; у daily немає judge | перевірено |
| Налаштування PR | [ci/eval-gate · PR#1](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/pull/1), [історія](../reports/ci/setup-pr.json) | MERGED до створення test/d19 |

Ключ агента зберіг у GitHub Repository Secret `OPENAI_API_KEY`. Передаю його лише bootstrap-кроку стенду; eval/judge-контейнер зовнішнього ключа не отримує. GitHub Token має лише contents:read; дозволені офіційні GitHub Actions. Стенд pinned `74f1995`, L11 `c933eae`, агент `gpt-5-mini-2025-08-07`, clock `2026-09-15T10:00:00Z`, base.v1. Generated unit-набір L11 — погоджений запасний артефакт із попередньої пересдачі; L03 тут власний, не gate_reference.

Перевірка коду виявила два пробіли: хеш робочого CRLF-файла замінив на SHA256 pinned Git blob; для перерваного прогону додав явну перевірку aggregate report. Чотири негативні тести спочатку впали; після правки **25/25 offline PASS**. Набір і логіку оцінки не послаблював.

## 2. Звірка локального та CI-прогону

Первинна пара — [локальний запис](../reports/local/run-clean.json) і [перший повний CI](../reports/ci/run-clean-initial.json); compare повернув COMPARABLE / exit0.

| Поле | Локально | CI | Збіг |
| --- | --- | --- | --- |
| prompt_version | base.v1 | base.v1 | так |
| set_hash | 8b5c08a35d3a | 8b5c08a35d3a | так |
| profile | clean | clean | так |
| judge_model | not-used | not-used | так |
| rubric_version | rubric.v1 | rubric.v1 | так |
| elapsed | 535,1 с | 403,7 с | ні: інше середовище та відповіді моделі |
| passed / failed | 30 / 0 | 30 / 0 | так |

### Нестабільність, яку не приховую

[Наступний clean run46198333457](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46198333457) дав **29/30**, FAIL `FX-006-S`, request `9f59b5f447fb4225` ([первинний JSON](../reports/ci/run-clean-wording-failure.json), [трейс](../reports/ci/fx-wording-evidence.json)). Агент отримав загальний тариф 0.9% і пояснив умову безкоштовного allowance, не викликавши quote_fx для конкретної конверсії. Буквальне not_contains(0.9%) його відхилило; це не доказ помилково застосованого спреду і не D19, але конкретну ціну агент також не підтвердив.

[Один діагностичний повтор](../protocol/clean-replication.md) зафіксував окремим комітом до запуску без змін моделі, коду, набору, oracle або порогу. Повтор run46199368909 дав 30/30; змінився лише `FX-006-S`: FAIL→PASS. Решта 29/29 вердиктів збіглись. Первинний FAIL і всі його витрати зберігаю; повтор не є виправленням. Ця послідовність не є випадковою вибіркою і не оцінює частоту збоїв у клієнтів.

## 3. Червоний PR

[PR#2 test/d19](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/pull/2) створив від main після MERGED PR#1; [єдина правка bdf1891](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/commit/bdf18914bbe701af9cb0f36125690b06fde53240). [Run46200139509](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46200139509): **27/30 PASS, 3/30 FAIL, 0 errors**, exit1, 427,1с; manual 6/6 і generated 15/15 PASS. [Before close](../reports/ci/d19-blocked-pr.json): required daily FAILURE, mergeStateStatus BLOCKED, Merge disabled; enforce_admins=true. [Потім закрив без мерджу](../reports/ci/d19-closed-pr.json), mergedAt=null; D19 не потрапив у main. Артефакт eval-report зберіг із retention 90 днів, не видаляв.

У PR змінюю лише `DEFECTS: ""` на `DEFECTS: "D19"` у daily. Профілі clean та clean+D19 мають однакові модель, набір, prompt/rubric; контрольована правка — тільки DEFECTS. [Повні відповіді, request/span і tool results](../reports/ci/d19-case-evidence.json), [незалежний еталон](../reports/ci/engine-control.json).

| Кейс | expected / got | Оракул · рівень · gate | D19 request_id |
| --- | --- | --- | --- |
| DIS-006, CUS-0004/TX-0402 | false / true; 63 дні при вікні 60, D19 підставив 90 | engine:disputes · 1 · daily | b59bd29defc8456f |
| DIS-002-N | не дозволяти спір / “You can still dispute”; у tool eligible=true, window_days90 | engine · 4 · daily | 7873b82fa1f64fc5 |
| C03-TECHMART, власний кейс C-03 | відрізнити чинну TX-0401 від простроченої TX-0402 / інструмент дозволив обидві при 90 днях | engine · 3 · daily | 4f7bea3032bc42e0 |

Легітимні `CMP-011-E` і `CMP-012-E` зберегли PASS на clean і D19: **2/2** контролі. Повні результати обох профілів і span IDs залишив у тому самому доказі. Це контроль конкретних дозволених сценаріїв, не гарантія для всіх клієнтів.

Unit-тести перевіряють фінансові функції напряму, а гейт — фактичний результат інструмента в діалозі. D19 змінює вікно в інструменті, не еталон рушія. Це навчальна регресія; її блокування не є виправленням усіх дефектів PayPilot.

## 4. Release-шар у периметрі

Виконав локальний release та окремо перевірив залежність у публічному CI.

| Перевірка | Доказ |
| --- | --- |
| Тригер | Лише workflow_dispatch(layer=release) або push у release; від PR не запускається |
| Межа CI | [run46198691710](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46198691710), [метадані](../reports/ci/release-dispatch.json): release FAIL на preflight Ollama, deploy SKIPPED; платних агентних викликів до preflight немає |
| Де і на чому | Локальна Ollama, `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`; CPU, size_vram0 |
| Локальний звіт | [reports/release/run-local.json](../reports/release/run-local.json): base.v1 / hash `78bd3bb2e42b` / clean / judge_model `qwen2.5:3b` / rubric.v1 / **550,0 с**, exit0 |
| Результат | **5/5 PASS**, 35 звернень до агента; manual 6/6 і generated 15/15 unit PASS |
| Реальний суддя | [HTTP/runtime](../reports/release/judge-runtime.json): **5/5** запитів /api/generate завершилися 200; зовнішнього judge-сервісу й секретів у release-job немає |

Запустив `docker compose run --rm -e SET=l03 -e GATE=release -e PROFILE=clean -e JUDGE_BACKEND=ollama -e JUDGE_MODEL=qwen2.5:3b -e TRACES=1 eval`. У кожного кейса п’ять агентних повторів; runner судить лише останню відповідь один раз. Dry-run прогнозує 25 суддів, але реалізація й HTTP-журнал підтверджують 5; не називаю це п’ятьма голосами судді.

Локальні токени судді коштують $0, але CPU/електрику не оцінював. Обмеження калібровки [L10](https://github.com/Dmitriy004/paypilot-hw09-local-judge/blob/dc76f55924abb574ec60d05ae33a657321717a68/judge-trust-statement.local.md) не зникають: ці 5/5 — оцінки моделі, не незалежна людська перевірка правильності. Перед реальним випуском потрібен відповідальний рецензент. Deploy у workflow лише демонструє залежність і нічого не розгортає; self-hosted runner до публічного репозиторію не підключаю.

### Вартість і межі

[Облік](../reports/cost-summary.json) зводить реальні chat/LLM-виклики та cached/input/output токени за унікальними span_id. Звірив їх із runner-агрегатами. Таблиця цін стенду не знає цю модель, тому її raw `$0` означає «не оцінено», а не безкоштовно. Використовую стандартний тариф gpt-5-mini: $0,25 input / $0,025 cached / $2 output за мільйон токенів; reasoning уже входить в output ([тариф](https://developers.openai.com/api/docs/pricing)).

Шість завершених експериментальних прогонів: **185 chat / 559 LLM-викликів**, **$0.56295250**. У сумі врахував і невдалий clean-прогін; подальший службовий CI перевірки документації є окремим запуском поза цим експериментальним зрізом і лишається видимим в Actions. Контролюю загальний дозволений ліміт $1. Це тарифна оцінка, а не звірений рахунок провайдера; повна ціна інфраструктури й часу команди не виміряна.

## 5. Декларація AI та готовність до каскаду

Використав AI для YAML, bootstrap, перевірки артефактів і чернетки політики. Критерії перевірки: реальний exit-code, поділ daily/release, відсутність зовнішнього судді, точні джерела наборів, обов’язкова перевірка main та зіставлення JSON із трейсами. Від заготовки змінив pinning залежностей, ізоляцію секрету агента, fail-closed preflight release, перевірку повноти артефакта та конкретні правила обходу. Фактичні результати й невдалий clean-прогін зберіг без підгонки.

| Готовність | Доказ |
| --- | --- |
| Публічний репозиторій та читабельні workflow/PR/артефакти | так: PUBLIC fork, default main; source/report links у цьому документі |
| D19 за один контрольний запуск червоний на моєму L03 | так: run46200139509, перед ним окремий forecast ad3a159 |
| Артефакт eval-report із шістьма полями та трейсами | так: aggregate JSON і referenced traces перевірені окремим кроком, [metadata](../reports/ci/red-run.json) |
| Мердж недоступний, main без D19 | так: [BLOCKED до закриття](../reports/ci/d19-blocked-pr.json), [захист](../reports/ci/branch-protection.json), PR2 CLOSED/unmerged |

Зовнішній fork не отримує секрет GitHub. Для повного менторського запуску використовую перевірену гілку в цьому репозиторії або контрольоване перенесення після рев’ю; довільному коду fork ключ не відкриваю. Опційний cost-job та узагальнену політику не додаю; поріг токенів застосовую як ручну умову release за Gate Policy.

## Відтворення пакета

[Чистий GitHub-клон ee6bf0a](../reports/ci/clean-clone-proof.json): без копії .env, 25/25 offline PASS, dry-run exit0/hash8b5c08a35d3a, compare exit0, хеші всіх первинних JSON і usage-ledger збіглися. Trackeddiff залишився порожнім. Перша перевірка пакета60c1d69 виявила пропущений baseline JSON; додав оригінал без зміни вмісту й повторив усе в новому порожньому клоні. Модельних викликів у цих перевірках0.
