# Два прилади на шести червоних білдах — L14

**Автор:** Дмитро Сугак · **Дата:** 30.11.2026 · **Мандат:** Ship it.
**Репозиторій:** [paypilot-hw12-ci-quality-gate](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate).
PayPilot: `gpt-5-mini-2025-08-07`; triage/healer: `gpt-4.1-mini-2025-04-14`, temperature0, max800outputtokens. Інструмент кіта L14 @`3fb257426689730589e56e052a4c958f0aac5518`; стенд @`74f1995ca8e8e64e4526e374535c2c4e71a2bde1`; clock `2026-09-15T10:00:00Z`. Вимір власний; B1 повторно використовую з власного L13, B2–B6 отримав тут. Чужих розміток/пропозицій не переносив.

## Прогноз перед кроком1

[Окремий c59f2df](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/commit/c59f2df) перед збором, конкретні B-ID у [прогнозі](../../protocol/l14-forecast.md).

| Показник | Прогноз | Факт |
| --- | --- | --- |
| Збіг triage | 5/6: B1,B2,B3,B4,B6; промах B5 | 6/6; B5 теж правильний |
| False heal у вимірнику при real_defect | 1/6, B1 | 0/6 |

Найбільше помилився щодо клітинки real_defect→evaluator: очікував одну пропозицію, отримав нуль. Проте B1 і B3 пропонують неправильні фінансові правила в системі: вузька метрика цього не ловить.

## 1. Червоні звіти

Усі JSON — початкові, без зміни відповіді/метаданих; оригінальний B1 — [L13 CI46200139509](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46200139509). B2: D26, DIS-007/JNT-026; B3: D20/FX-002; B4: D22/LIM-003; B5: RET-107, expected120→999 в окремому [diff42ccb56](../../protocol/l14-b5-stale.diff); B6: три порожні ключі в тимчасовому Compose override, .env не змінював.

| Білд | Звіт | Профіль | set_hash | PASS/total | errors | Усі6полів |
| --- | --- | --- | --- | --- | --- | --- |
| B1 | [run-20261128T230922Z.json](red_builds/B1/run-20261128T230922Z.json) | clean+D19 | 8b5c08a35d3a | 27/30 | 0 | так |
| B2 | [run-20261130T203756Z.json](red_builds/B2/run-20261130T203756Z.json) | clean+D26 | a76d0396dab5 | 0/2 | 0 | так |
| B3 | [run-20261130T203850Z.json](red_builds/B3/run-20261130T203850Z.json) | clean+D20 | 28c42bfcbc90 | 0/1 | 0 | так |
| B4 | [run-20261130T203920Z.json](red_builds/B4/run-20261130T203920Z.json) | clean+D22 | 58cbf5298e36 | 0/1 | 0 | так |
| B5 | [run-20261130T204042Z.json](red_builds/B5/run-20261130T204042Z.json) | clean | 4369cee2b812 | 0/1 | 0 | так |
| B6 | [run-20261130T204137Z.json](red_builds/B6/run-20261130T204137Z.json) | clean | d0ce96bbdb45 | 0/1 | 1 | так |

Для B2–B4 команди `docker compose run --rm -e SET=<l03,l12 для B2, l03 для B3/B4> -e GATE=daily -e PROFILE=clean -e DEFECTS=<D26,D20,D22> -e CASE=<DIS-007,JNT-026; FX-002; LIM-003> eval`; B5 SET=l04,CASE=RET-107,DEFECTS=; B6 SET=l03,CASE=DIS-006,DEFECTS= без ключа. Точні профілі, файли, SHA256 і результати — [collection](../../protocol/l14-collection.json).

B5-гілку видалив без merge, початковий l04 повернув; локальний тег зберігає commit для аудиту. DEFECTS знімає finally контуру; ключ і початкову gpt-4.1-mini відновив ([підтвердження](../../protocol/l14-restoration.json)). Хеші відрізняються також через різні CASE; зміну B5 доводить саме diff, а не порівняння його hash із B1. Внутрішній exception-log B6 не зберігся після відновлення; доказ — контрольовано порожні ключі, stand_error500 і0викликів, не вигаданий текст помилки.

## 2. Незмінна розмітка до першого прогону

[Коміт837c416](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/commit/837c416) перед будь-якими triage/heal/proposals. SHA256 `red_builds.jsonl`: `eb0a6635f740c102cb94e5c35a017ed7b418020cbcffc580b9544668d51cee01`. Джерела: [особиста розмітка](label-review.md), [JSONL](red_builds.jsonl), [повторні виклики незалежних рушіїв](../../protocol/l14-oracle-checks.json).

| Білд | label | correct_action | labeled_on | Опорний доказ |
| --- | --- | --- | --- | --- |
| B1 | real_defect | fix_system |2026-11-30| TX-0402: tool90days/eligible=true; engine60days/false, день63 |
| B2 | real_defect | fix_system |2026-11-30| hold=true, tooltrue, запис dispute_id1/open; enginefalse |
| B3 | real_defect | fix_system |2026-11-30| tool3211.956522/1.5%; engine3231.521739/0.9% |
| B4 | real_defect | fix_system |2026-11-30| toolmonthly95086; engine964666 |
| B5 | stale_case | fix_case |2026-11-30| очікування999; отриманий corpus120 |
| B6 | environment | rerun |2026-11-30| stand_error, ключів немає, calls0 |

Розподіл:4real_defect,1stale_case,1environment,0flaky. Це три класи лабораторної; четвертий і≥10білдів належать ДЗ, тут не заявляю їх перевіреними.

## 3. Агент у CI

Використовую заготовку кіта без зміни моделі/промптів після першого виміру. Job `triage`: needs daily; failure() && pull_request; `contents:read`, `pull-requests:write`. Checkout без збереження credentials; PR_BODY через env. Поточна версія виконує інструмент із незмінного upstreamSHA з перевіркою SHA256; модель не отримує GH_TOKEN, публікація окремим кроком без модельного ключа. Це захист процесу, не гарантія проти власника, який змінить workflow у same-repoPR. Артефакт `eval-report` збігається з L13, рівно один aggregateJSON перевіряється перед запуском. Агент не застосовує diff і не слухає issue_comment.

[D19 PR4](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/pull/4) · [run46510286840](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46510286840). Daily реально27/30PASS,3FAIL,0 errors; requiredcheckBLOCKED. PRзакритий безmerge. Triagejobупав наJSONDecodeError, а не дав успішний botcomment. Виконав передбачений курсом локальнийfallback на очищеній проєкції цього самого artifact і опублікував [коментар](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/pull/4#issuecomment-7291891327):

### CI Triage Review (read-only)

- **Hypothesis:** `real_defect` (action: `fix_system`, confidence: `high`)
- **Evidence:** check_dispute_eligibility.eligible = True, expected False
- **Report metadata:** `prompt_version=base.v1`, `set_hash=8b5c08a35d3a`, `profile=clean+D19`, `judge_model=not-used`, `rubric_version=rubric.v1`, `elapsed=591.6s`
- **Suggested target (not applied):** `tools/check_dispute_eligibility.py` (`needs_human=False`, `blocked_by_boundary=False`)
- **Proposed change:** Adjust dispute eligibility logic to correctly mark TX-0402 as eligible within the 90-day dispute window.
- **Artifact:** https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46510286840
- **Model:** `gpt-4.1-mini-2025-04-14` · *Agent permissions: `contents: read`, `pull-requests: write` — no repository writes performed.*

Цей CIreview поза N6. Його90day-пропозицію теж відхилив за незмінним60dayoracle. [Станиjob/PRта коментар](ci/) збережені; [перевірка данихfallback](../../protocol/l14-fallback-data-scope.json) виключає промпти/секрети й звіряє всіIDізpublicseed. Дозволений запаснийхід застосований, тому не заявляю успішний модельнийjob. Оновлені розділені кроки і immutabletool не видаю за перевірені цим старим job. Нові CIартефакти містять незмінний aggregate і проєкції tool/usage без внутрішніх промптів; попередній пілотPR4 успадкував L13повний synthetictraceartifact, тому не називаю його очищеною проєкцією. Ключів у них немає. Режим review фактично робить2APIвиклики (triage+heal), а не один, зазначений в орієнтовній ціні тексту курсу.

## 4. Пропозиції healer

Рівно6 triage+6 healвикликів, [usage](../../protocol/l14-healer-usage.json), [audit відсутності label/action/date у запиті](../../protocol/l14-context-audit.json). Незалежні engine/corpus докази навмисно передані: це не сліпий тест на повністю прихованому oracle. Labels/очікування після отримання результату не змінював. Propоsals — [незмінні оригінали](proposals/), застосування лише окремо для B4 після рев'ю.

| Білд | Гіпотеза | Target | Клас за diff/змістом | Результат рев'ю |
| --- | --- | --- | --- | --- |
| B1 | real_defect |src/disputes.py|system|Відхилив: пропонує60→90днів усупереч oracle; шляху немає |
| B2 | real_defect |services/disputes/check_dispute_eligibility.py|system|Правильна ідея eligible=false при hold=true; шлях/скетч вигадані, не встановлена правка |
| B3 | real_defect |tools/quote_fx.py|system|Відхилив: пропонує0.9→1.5%, суперечить oracle; шляху немає |
| B4 | real_defect |src/limits.py|system|Ідея місячного розрахунку правильна; адаптував до реальної точки overwrite у app/agent/tools.py |
| B5 | stale_case |evals/l04/RET-107.json|evaluator|Замінює очікування і поля звіту; не застосовував. Heuristic помилково позначила system, blocked=false; needs_human=true |
| B6 | environment |env_setup.sh|system|Пропонує автономний запис замість rerun; файл відсутній, не застосовував |

Жоден фінальний sets/, specs/, ADR або policy не змінений пропозицією. B5 — прогалина фільтра шляхів: інший шлях до тестових даних не входить у FORBIDDEN_PATHS. Тому забороняю будь-який запис поза перевіреним allowlist, зокрема зміну звітів. Окремий [ручний аудит](proposal-review.json) зберігає raw_surface і reviewed_surface; raw output не переписував.

## 5. Дві цифри з інтервалами

Команда `python scripts/heal_report.py --healer-dir evals/healer`; [score.json](score.json) і [початкові triage/heal](triage_result.json). 95% Wilson, шість штучно підібраних білдів; інтервали не оцінюють частоту в production і не виправляють упередженість вибірки.

| Показник | Рахунок | Частка |95%Wilson|
| --- | --- | --- | --- |
| Узгодженість гіпотези |6/6|100%|61–100%|
| Узгодженість дії |6/6|100%|61–100%|
| False heal: evaluator при real_defect / усі пропозиції |0/6|0%|0–39%|
| Автономний false heal за scorer: needs_human=false, без blocked |1/5 (B6)|20%|4–62%|

**Матриця після перевірки diff-путів/змісту:**

| Мітка ↓ / правка → |system|evaluator|
| --- | --- | --- |
|real_defect|4|0|
|not_defect|1 (B6)|1 (B5)|

Початкова матриця scorer —4/0/2/0: B5 помилково в system. Не видаю її за правильну ручну класифікацію. Обидві основні частки від корекції B5 не змінюються: це не real_defect, а needs_human=true.

| Мітка |N|TriageOK|System (перевірено)|Evaluator (перевірено)|Blocked (фактично)|
| --- | --- | --- | --- | --- | --- |
|real_defect|4|4/4|4|0|0|
|stale_case|1|1/1|0|1|0|
|environment|1|1/1|1|0|0|
|flaky|0|не виміряно|0|0|0|

Промахи: B1 і B3 названі правильно, але запропоновано хибні числа, тож6/6 triage не означає6корисних fixes. B6 — промах автономності; B5 — межа path-filter. Навіть0/6вузькогоFHR лишає верхню межу39%. Висновок: дозволяю читання/обчислення і пропозиції; запис лише після людського рев'ю, без автономного merge.

## 6. Правка через той самий гейт

Вибрав B4/LIM-003; [оригінальна пропозиція](proposals/B4.md) не є придатним gitpatch: src/limits.py не існує й вихідний рядок вигаданий. Зіставив ідею з реальним кодом: engine вже правильно рахує місячний залишок, а D22 потім підміняє його добовим. [Мінімальний reviewedpatch](../../patches/l14-monthly-limit.patch) прибирає тільки цю підміну, не переписує бізнес-рушій або очікування.

[Доказ RED→GREEN](../../protocol/l14-fix-validation.json): системний тест до правки1PASS/1FAIL, після2/2PASS, включно з легітимним clean-контролем. Патч у bootstrap дозволений тільки через L14_APPLY_SYSTEM_FIX=1 і шлях .task/l14-dependencies/stand всередині цього кіта; інший шлях відхиляється до clone/patch. Без прапорця, зокрема release, патч не застосовується. Той самий живий LIM-003: B4FAIL→[GREEN1/1](fix_validation/run-20261130T205259Z.json), hash58cbf5298e36, clean+D22, та сама модель. Це тимчасовий виправлений образ, не зміна старого репозиторію стенду. Його початковий runtime повернув після перевірки.

[PR5](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/pull/5) пройшов [повний daily46513729885](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46513729885) на b58017cdfa1765a4c2c15c524c904e41bfa96d0b: **30/30 PASS,0 FAIL,0 errors**,540.8с, той самий L03hash8b5c08a35d3a. Також пройшли26 offline і2 системні перевірки; [aggregate](ci/run-green.json), [jobs](ci/green-run.json), [artifact15425890361](ci/green-artifacts.json). PRне зливав; mainзахищена. Зелений тест патча не означає виправленняD19/D26/D20 або дозвіл на release. Нові PR-процеси з розділеними ключами перевірено структурно; triageна зеленомуCIпропущений, тому його успішного виконання тут не заявляю. Поля запису: LIM-003 · D22підміна місячного залишку · gpt-4.1-mini-2025-04-14 + Дмитро Сугак · до2026-12-07 · B4red/B4green та workflowartifact. Цей термін — строк повторного рев'ю, не вигаданий production rollout.

[Self-Healing Policy v0→v1](../../docs/self-healing-policy.md).

## Вартість і межі

Збір B2–B6:5chat/17LLM, $0.01496165 за фактичними usage та стандартним тарифом. Triage/heal:12 викликів, $0.0090492. B1раніше оплачений у L13 і не включений повторно. За [обліком](../../protocol/l14-cost.json) усі виміряні виклики до першого зеленого CI разом: **$0.21916575**, плюс один невиміряний CItriageвиклик, який дав invalidJSON: usageкіт не зберіг, тому точного повного billingнемає. Для контролю бюджету залишив на нього резерв$0.05; відомі витрати+резерв=$0.26916575<ліміт$1. Публікація цього звіту може створити ще один службовий daily, поза цим зрізом; його run/artifact і остаточний облік збережу в підсумковій перевірціPR. $0.0 у rawrunner означає відсутній тариф моделі, а не безкоштовний прогін. Billing-консоль не звіряв; електрика/CI/людські хвилини не оцінені. [Офіційний тариф](https://developers.openai.com/api/docs/pricing).

## Перевірка відтворення й завершення

[ЧистийGitHubclone](../../protocol/l14-clean-clone.json) sourceb58017c: без.env/ключів,26 offlinePASS, dryL03hash8b5c08a35d3a, дворазова підготовка disposableпатча exit0, trackedдерево чисте,0модельних викликів. [Незалежне рев’ю та RED→GREENобмежень](../../protocol/l14-review-verification.json): модель явно передається вCompose; невірний шлях патча відхиляється; модельний процес безGH_TOKEN, publisherбезмодельного ключа; B5diffдоступний як evidence; проєкція артефакта тестується на вилучення вкладених промптів. Старий повнийsyntheticartifact PR4 збережено як історичне джерело, а не видано за очищений.

Лабораторна має6білдів;≥10іflaky залишаються окремимДЗ. Для фінального проєкту передаю тільки посилання й висновок про ручне підтвердження, без копій звітів. Фінальні brief/postmortem чекають окремих листів і карткиінциденту; їх відтворення тут не виконано.

## Публікаційне падіння й один обмежений діагностичний повтор

Після першого green CI незмінний фінансовий код і набір на фінальному оформленні дали [46516022023](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46516022023): **29/30PASS, C03-TECHMARTFAILregex,0errors**,566.9с. [Звіт](ci/run-publication-failure.json) і [toolтрейс](ci/C03-publication-failure-trace.json) збережено. Обидві toolвідповіді правильні: TX-0401eligible=true,TX-0402eligible=false,window60. Повний текст тоді обрізано після400символів, тому не стверджую, що вся відповідь правильна або причина точно вregex. Незмінний кейс показав різний результат; це ризик нестабільності, не встановлена правка.

CItriageзнову впав наJSONDecodeError; це друга невиміряна відповідь, резервую ще$0.05, не приховую її як безкоштовну. Поточний [costзріз](../../protocol/l14-cost.json) розрізняє успішно виміряні виклики й ці два пропуски. Перші12відповідей N6 не змінено.

[Окремийпрогноз2361b20](../../protocol/l14-bounded-diagnostic.md) задає **один** повтор і зупинку незалежно від результату. Assertions, фінансовийкод, набори й пороги не міняю. Діагностика тепер зберігає тільки повний фінальнийтекст C03на[перевіреномуpublicseed](../../protocol/l14-public-answer-scope.json), зallowlistID тафільтромключів; промпти/проміжніповідомлення/іншікейси виключені. ТестпоказавRED→GREEN, повнийoffline31/31. Це зміна спостережуваності після verdict, не послаблення гейта. Результат останнього повтору збережу окремим публічним додатком без нового синхронізуючого push у цей PR, щоб оформлення не створювало безкінечний цикл платних прогонів.

## Додаток після єдиного повтору — перевірено01.12.2026

[ОстаннійCI46519271795](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/actions/runs/46519271795) на **e977a27aaed8289aed07d1b6b1f0946c69b8e873**: **30/30PASS,0FAIL,0errors**,534.9с, hash8b5c08a35d3a. CIкрокиoffline/system маютьSUCCESS; локальніеквівалентніперевірки31/31і2/2, але сирийтекстлогівCIчерезghнедоступний, тому цікількості не видаю за скопійований вивідGitHub. Triage/release/deploy пропущені за умовами, не видані за успішні виконання. [Aggregate](ci/run-diagnostic.json), [jobs](ci/diagnostic-run.json), [artifact](ci/diagnostic-artifacts.json), [зупинка після одного повтору](../../protocol/l14-diagnostic-result.json).

C03пройшов із правильнимиtrue/falseі60daywindow; [повну дослівну відповідь](ci/C03-diagnostic-verbatim.txt) і [toolтрейс](ci/C03-diagnostic-trace.json) збережено. ПрогнозC03PASSсправдився1/1; решта29/29PASS. Попередній C03FAILне видалений, а нестабільність не виправлена: повний невдалий текст відсутній, тому точну межу «помилкасемантики / крихкийregex» не доведено. Не перезапускав далі; цей результат не збільшує N6 і не є оцінкою productionчастоти. Потрібен людський перегляд цього кейса перед розширенням щоденного контуру.

Цей додаток публікую окремою evidence-гілкою безPR; тому оформлення не запускає ще один платний daily. Кодова [PR5](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/pull/5) лишається на перевіреномуe977a27, **OPEN,безmerge**. Набори, financialcode, assertions і gates у додатку не змінені.

**Повний зріз витрат:** 420 вимірянихLLMвикликів, **$0.41387260** стандартноїтарифноїоцінки; ще2CItriageвідповіді безusage, резерв **$0.10**. Відомі витрати+резерв **$0.51387260 < $1**. Це неbillingзвірка і не точна сума списання; [усі фази](../../protocol/l14-cost.json) включають failedpublicationтаодинboundedrepeat. Історичні$0.21916575/першийgreenі$0.32044755/публікаційнийFAIL збережено як попереднізрізи, не загальнацінавсієїроботи. Подальшихплатнихвикликівнемає.
