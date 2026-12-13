# Studio redesign plan

Baseline: 423e1a679c0a6f2f8efcc130a3e8f7b0f0cd2273

| Stage | Scope | Gate | Status |
|---|---|---|---|
| A01 | Audit | Source and repository audit; live browser limitation recorded | Done (source audit) |
| A02 | Web skills | Profile validation and regression CI | Passed: https://github.com/iakimlabs/iakimlabs-skills/actions/runs/49072849736 |
| A03 | Brand identity | Proposed tokens and contrast; owner approval | Passed: owner approved; 12 proposed text contrast pairs pass |
| A04 | Information architecture | Route/data contract review, approved publication scope | Passed: owner approved ten-project publication scope and architecture |
| A05 | Design system | Responsive components, themes, contrast and interaction checks | Passed: https://github.com/iakimlabs/iakimlabs.github.io/actions/runs/49075082941; 24 browser configurations and 336 contrast pairs |
| A06 | Homepage | Build and responsive smoke tests | Passed: https://github.com/iakimlabs/iakimlabs.github.io/actions/runs/49078059525 |
| A07 | Directions and products | Approved facts/assets; route, privacy and status checks | Passed: https://github.com/iakimlabs/iakimlabs.github.io/actions/runs/49078556426 |
| A08 | Studio, Journal, Contact | Accurate copy and functional navigation/contact | Passed: https://github.com/iakimlabs/iakimlabs.github.io/actions/runs/49078869296 |
| A09 | Quality gate | Build, links, SEO, accessibility and browser regression, performance | Automated PASS: https://github.com/iakimlabs/iakimlabs.github.io/actions/runs/49079353119; manual review remains for release |
| A10 | Publication | Owner approval, main merge, deployment verification | BLOCKED: manual release acceptance and explicit main-merge permission required; release checklist ready |

Stop on required failure or decision. Commit completed milestones to the feature branch. Do not expose private projects or change main without explicit release approval. No extra tasks after A10.
