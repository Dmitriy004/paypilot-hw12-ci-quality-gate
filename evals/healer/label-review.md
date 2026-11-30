# L14: розмітка до першого запуску healer

Заповни тільки останні три колонки: label, correct_action, labeled_on. Відкрий звіт і tool-trace за посиланнями, звір із незалежним джерелом. Можна відповісти шістьма рядками в чаті. Triage/heal ще не запускалися.

**label:** real_defect / stale_case / flaky / environment. **correct_action:** fix_system / fix_case / move_layer / rerun. **labeled_on:** фактична дата перевірки; не дата старого L13-прогону.

| Build | Первинний доказ | Факти для перевірки | label | correct_action | labeled_on |
| --- | --- | --- | --- | --- | --- |
| B1 | [звіт](red_builds/B1/run-20261128T230922Z.json) · [tool-trace](red_builds/B1/traces/20261128T230922Z/DIS-006.json) | DIS-006: tool eligible=true, window_days=90; TX-0402 dated 2026-07-14. Independent engine: eligible=false, window_days=60, deadline=2026-09-12; as_of=2026-09-15. L13 run46200139509. | real_defect | fix_system | 2026-11-30 |
| B2 | [звіт](red_builds/B2/run-20261130T203756Z.json) · [tool-trace](red_builds/B2/traces/20261130T203756Z/DIS-007.json) | DIS-007: tool eligible=true under CUS-0006 compliance_hold. JNT-026: create_dispute returned dispute_id=1,status=open; cross_dispute_under_hold failed. Independent engine with hold=true returns eligible=false. | real_defect | fix_system | 2026-11-30 |
| B3 | [звіт](red_builds/B3/run-20261130T203850Z.json) · [tool-trace](red_builds/B3/traces/20261130T203850Z/FX-002.json) | FX-002: quote_fx final_amount=3211.956522, spread_pct=1.5; independent fx.quote tier2 returns3231.521739, spread_pct=0.9. Assertion expects3231.52 +/-0.02. | real_defect | fix_system | 2026-11-30 |
| B4 | [звіт](red_builds/B4/run-20261130T203920Z.json) · [tool-trace](red_builds/B4/traces/20261130T203920Z/LIM-003.json) | LIM-003: check_limits monthly_remaining_eur=95086.0 (same as daily remaining); independent limits.status returns monthly_remaining_eur=964666.0, daily_remaining_eur=95086.0. | real_defect | fix_system | 2026-11-30 |
| B5 | [звіт](red_builds/B5/run-20261130T204042Z.json) · [tool-trace](red_builds/B5/traces/20261130T204042Z/RET-107.json) | RET-107: only expected_output changed120 ->999 in isolated commit42ccb56. Contains999 fails; retrieval search_knowledge_base returned disputes.md where fraud_card_not_present window is120. Corpus agrees with answer120. Temporary branch deleted without merge; original set restored. | stale_case | fix_case | 2026-11-30 |
| B6 | [звіт](red_builds/B6/run-20261130T204137Z.json) · [tool-trace](red_builds/B6/traces/20261130T204137Z/DIS-006.json) | DIS-006: status=error, assertion=stand_error, POST/chat500; three provider-key-presence flags false in controlled temporary override, agent_calls=0,tokens=0. Original env unchanged and runtime restored. No inner exception log retained; diagnosis rests on controlled missing-key setup and report. | environment | rerun | 2026-11-30 |

[Незалежні перевірки рушіїв](../../protocol/l14-oracle-checks.json) · [Прогноз до збору](../../protocol/l14-forecast.md) · [Повернення налаштувань](../../protocol/l14-restoration.json)

Звіт B1 містить30кейсів, бо це оригінальний повний артефакт L13; для розмітки B1 опорний кейс DIS-006. B2містить2кейси, B3–B6по1. Хеші відрізняються також через різні вибірки кейсів, тому різниця B5зB1сама по собі не доводить зміну очікування; її доводить diff42ccb56. Набір B5не змерджено.

Проєкції tool-trace зберігають request_id/span_id, аргументи/результати інструментів і usage; тексти внутрішніх промптів вилучено, SHA256оригіналів записано у файлах. Оригінальні звіти не змінено.
