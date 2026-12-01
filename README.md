# ДЗ12 / L13 — CI Quality Gate

Дмитро Сугак · PayPilot / Verta · мандат **Ship it**.

[Доказ гейта](docs/gate-evidence.md) · [Gate Policy](docs/gate-policy.md) · [workflow](.github/workflows/eval-gate.yml) · [прогноз](protocol/forecast.md) · [походження набору](protocol/dataset-provenance.json).

## Результат

[PR#1](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/pull/1) змерджено після 30/30 clean. [PR#2 D19](https://github.com/Dmitriy004/paypilot-hw12-ci-quality-gate/pull/2) дав 27/30: впали рівно DIS-006, DIS-002-N, C03-TECHMART; мердж BLOCKED навіть для власника. PR закрив без злиття. Локальний release 5/5 з qwen2.5:3b; публічний release без Ollama блокує deploy. Проміжний clean 29/30 із FX-006-S збережений, повтор не видаю за виправлення. [Облік](reports/cost-summary.json) — тарифна оцінка, не billing.

## Що перевіряю

Використовую свій L03 golden: 35 кейсів, з них 30 daily та 5 release. До прогонів уточнив customer_id у чотирьох старих dispute-кейсах; assertions, очікування й gate зберіг. Daily hash: `8b5c08a35d3a`. Стенд pinned `74f1995`, агент `gpt-5-mini-2025-08-07`, base.v1, дата `2026-09-15T10:00:00Z`. L11 unit-тести беру з власної пересдачі `c933eae`: manual 6, generated 15; generated — погоджений запасний набір, як зафіксовано в джерелі.

На PR запускаю тільки daily, без судді та повторів. Код виходу безпосередньо визначає статус job. Звіт перевіряю на наявність шести полів і referenced traces, зберігаю артефакт навіть при FAIL. Захист main вимагає `daily` від GitHub Actions і діє на адміністраторів.

## Запуск локально

Docker Compose ≥2.24. Потрібні checkout стенду `sergeytkachenko/paypilot-stand-shared@74f1995` та [власні L11 тести](https://github.com/Dmitriy004/paypilot-hw10-ai-adoption-resit/tree/c933eaecab798152ba1c2e032fd5e8cc8094ffbc). `.env` лишаю локально:

```dotenv
STAND_DIR=../paypilot-stand-shared
L11_DIR=../paypilot-hw10-ai-adoption-resit
JUDGE_BACKEND=ollama
JUDGE_MODEL=qwen2.5:3b
OLLAMA_URL=http://host.docker.internal:11434
```

Стенд повинен бути запущений із власним OpenAI-ключем і зазначеними model/clock. Конфігурація моделі — `stand.model.yml`. Контур скидає навчальну базу перед кейсом; використовую окремий навчальний стенд.

```powershell
docker compose -f ../paypilot-stand-shared/docker-compose.yml -f stand.model.yml --project-directory ../paypilot-stand-shared up -d stand
docker compose run --rm --entrypoint pytest eval tests -q
docker compose run --rm -e SET=l03 eval --dry-run
docker compose run --rm -e SET=l03 -e GATE=daily -e PROFILE=clean eval
docker compose run --rm eval --compare reports/local/run-clean.json reports/ci/run-clean.json
```

## Release у периметрі

Суддя L10: `qwen2.5:3b`, digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`. Фіксую локальний тег і digest, а не приклад 7b із шаблону. Потрібен працюючий Ollama на 11434.

```powershell
docker compose run --rm -e SET=l03 -e GATE=release -e PROFILE=clean -e JUDGE_BACKEND=ollama -e JUDGE_MODEL=qwen2.5:3b -e TRACES=1 eval
```

Release не запускається від PR. Публічний GitHub-hosted runner не має доступу до моєї Ollama: preflight відмовляє до платних викликів, `deploy` залежить від release й пропускається. Реальний локальний запис зберігаю в `reports/release/`. Self-hosted runner до публічного репозиторію не підключаю. Deploy тут лише демонструє залежність, нічого не розгортає.

## Доступ і межі

API-ключ агента зберігаю лише в Repository Secret `OPENAI_API_KEY`; у judge-контейнері зовнішніх ключів немає. Зовнішній fork PR не отримує секрет GitHub: для повного контрольного запуску потрібна перевірена гілка в цьому репозиторії; довільному коду fork секрет не передаю. Daily не є оцінкою всіх сценаріїв або дозволом автономного продуктового запуску.


## Власна лабораторна L14

[Звіт шести червоних білдів](evals/healer/heal_report.md) · [Self-Healing Policy](docs/self-healing-policy.md) · [Прогноз до збору](protocol/l14-forecast.md) · [Розмітка до першого прогону](evals/healer/red_builds.jsonl).
Вихідні результати кіта L14 не використані; джерело інструмента3fb2574. Звіт розрізняє правильну гіпотезу, придатність diff і пропуски межі. Системний патч B4 застосовується лише до disposable daily-копії через L14_APPLY_SYSTEM_FIX=1; старий checkout стенду й release не змінюються.

ПідсумокL14на01.12.2026: кодовийPR5=e977a27, останнійrequired daily46519271795зелений30/30, offline31/31локально; документацію зрезультатомповтору збережено вevidence-гілці безновогоPR. C03попереднійFAILзалишений; його нестабільність не оголошено виправленою. [Увесьрезультат](evals/healer/heal_report.md).
