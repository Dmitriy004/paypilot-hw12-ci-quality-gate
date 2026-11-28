# HW12 / L13 — план виконання

> Execution: superpowers:executing-plans; tasks tracked below.

**Goal:** Власний двошаровий CI-гейт, доведене блокування D19, локальний release та дев'ять рядків політики.
**Architecture:** Офіційний L13 runner/assertions/judge без змін; окрема перевірка цілісності CI-артефакта; власний набір L03, pinned stand/L11; GitHub-hosted PR daily та fail-closed dispatch release. Ollama залишається локально.
**Tech Stack:** Docker Compose, Bash, GitHub Actions, Ollama qwen2.5:3b.
**Spec:** GoIT 55543740/homework та training?blockId=55824308; локальний ci-quality-gate.template.md.

## Constraints
- Окремий публічний fork, main; не змінюю старі ДЗ та їхній index.
- PR ci/eval-gate перед test/d19; D19 ніколи не мерджу.
- Daily — тільки daily без judge/runs:5; ненульовий exit не приховую.
- Шість полів та traces у always-upload; звірка з локальним записом.
- Release не запускається від PR; needs:release блокує deploy; зовнішніх judge-секретів і self-hosted runner немає.
- Секрети тільки в GitHub Repository Secret; витрати лише в дозволеному ліміті.

## Tasks
- [x] 1. Freeze source mapping/dataset and separate forecast commit before first live run; offline tests and smoke.
- [x] 2. Pin bootstrap dependencies and configure secure daily/release/deploy workflow; one smoke PR run before paid run.
- [x] 3. Local clean + CI daily, download actual artifact, compare six fields, trace diagnosis of any failures; never weaken expectations for green.
- [x] 4. Protect main with required daily and admin enforcement; merge green ci/eval-gate. Branch test/d19, observe failure+BLOCKED+artifact, close unmerged.
- [x] 5. Dispatch release without Ollama: fail closed before paid calls and deploy skipped. Run actual local release with frozen local model; retain original report.
- [ ] 6. Fill gate-evidence and 9-row policy, costs/limits/provenance; final review and clean-clone verification, publish/submit when authorized. Update/stage separate aiq-final.

## Review focus
Missing secrets must fail, not switch to mock; fork PRs do not receive secrets. Checkout pinned source rather than drifting main. Existing clean failures remain visible. No judge key reaches eval container; release fails if no local judge. Required status context matches actual job. Artifacts retain failed run and six fields; report elapsed not assumed equal. Synthetic gate evidence never represents production frequency or installed fix.
