# AGENTS.md: meta-review-cbt

## Project goal
Write a rigorous critical meta-review of why CBT fails: all the reasons (executive-function demands and ADHD, cognitive component not the active ingredient, inflated effects and measurement, non-response/dropout/relapse/harm, patient and context factors, therapist and delivery factors, an under-tested theory of change), each graded against meta-analytic evidence. The executive-function/ADHD argument (from the owner's blog draft and a shared Google Doc) is the deepest case study, one reason among ten, not the whole scope. For submission to a psychology journal. Draft 3 widens the scope. The human owner decides what is sent to whom. Nothing is sent to a co-author, reviewer or journal without the owner's explicit yes.

## Folder map
- `latex/`: paper. `main.tex` + `sections/NN-name.tex` (17 sections; order is the `\input` list in `main.tex`). Build: `cd latex && latexmk -pdf main.tex` (or `tectonic main.tex`). Format: `elsarticle` for *Clinical Psychology Review*.
- `deep-research/`: `protocol.md` (search strategy), `sources/*.md` (per-topic notes: one line per source with key numbers and a VERIFIED/PARTIAL flag), `references.bib` (single bibliography), `VERIFICATION.md` (log).
- `experiments/`: each piece of work lives here on `main`, in `experiments/<NN>_<setup_name>/` (new work: `experiments/NN_<setup_name>_start_<DDMonYYYY>/`), never in a long-lived branch. Analyses of published data included. Each run gets a dated entry in `experiments/LOG.md` (question, data source with DOI, code path, result, caveats). Shared files (`README.md`, `AGENTS.md`, `CLAUDE.md`, the manuscript under `latex/`) stay in their existing homes.
- `review/`: `venue.md`, `claim_evidence_map.md`, `open_questions.md`, `CHANGELOG.md`.
- `evidence-screen/`: the companion audit trail from the parallel track (its own `main.tex`, `sections/`, `references.bib`, `protocol.md`, `evidence-map.md`, `sources/`, `data/`, `scripts/`, `tests/`, `Makefile`, `CHANGELOG.md`). Not a second manuscript: the paper to submit is `latex/`. Build and checks: `make screen`, `make test` from the root.

## Hard rules
1. **Never invent a reference.** Add an entry to `references.bib` only after resolving its DOI through Crossref (`https://api.crossref.org/works/<doi>`) and checking that title, authors and year match what you intend to cite. If a DOI does not exist, drop the claim or write `\citegap{what is missing}`.
2. **Numbers from sources, not memory.** Quote effect sizes, sample sizes and percentages only after reading the abstract or full text. Record them in `deep-research/sources/`.
3. **Be fair to CBT.** The review grades reasons it is said to fail, and CBT keeps a moderate average effect in almost every analysis. Many limits (dropout, relapse, comorbidity, harm under-reporting) belong to all psychological treatment: say so. Report evidence against it, and keep the "strongest objections" section honest.
4. **Public repo: no personal data.** No health details about the author or anyone else; no private emails or names beyond co-authors. The paper's author statement is the only place for personal facts, and it carries none.
5. **Do not overstate popular sources.** Books, talks and blogs (e.g. Brewer) are cited as claims, not as evidence.
6. **Commit and push directly to main**, following the owner's standing instruction; inspect changes and preserve concurrent work (`git pull --rebase` before pushing, never force-push). Commit small and often. Compile the PDF before every commit when the manuscript changes; `\citegap` marks must not be silently deleted, only replaced by a verified citation. Do not open a pull request unless branch protection blocks a direct push.
7. **Experiments live in folders on main, not in long-lived branches.** Each piece of work lives in `experiments/<name>/` on `main`, never in a long-lived branch. Commit and push directly to `main`. Use `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record of design, code, results, figures and proofs. Do not create branches (including Codex or Cursor session branches) or pull requests, and use numbered experiments in place of GitHub issues. This is the same research-repo rule as in the owner's other repositories. Existing folders `01`–`03` keep the names they already have.
8. **Log analyses.** Any number computed here is reproducible from a script in `experiments/` and an entry in `LOG.md`.

## Style
Plain, precise academic prose. First-person plural. Short paragraphs. Define terms once. No hype, no moralising, no medical advice.

## Rules carried over from the evidence-screen track (origin/main)
- Scope: a critical meta-review of why CBT can fail across conditions; ADHD and executive function are a case study, not the whole project.
- Preserve the original blog and Google Docs export in `evidence-screen/sources/` and use their questions to guide the argument. Do not manufacture evidence or omit contradictory findings.
- Brando explicitly instructed on 10-21-2026: always push verified project updates to main. This replaces the earlier init-branch-only workflow for this repository.
- Commit and push directly to main, following the owner's standing instruction; inspect changes and preserve concurrent work (git pull --rebase before pushing, never force-push). Each piece of work lives in `experiments/<name>/` on main, never in long-lived branches.
- Run `make test` and `make screen` (root), inspect the fresh PDF and exact staged diff before committing. Commit the current PDF (`latex/main.pdf` for the paper, `evidence-screen/main.pdf` for the companion) with semantic manuscript changes.
- Preserve search receipts and distinguish abstract screening, full-text review, indirect evidence, and unresolved access. Do not claim an exhaustive review prematurely.
- Two tracks share this repo, reconciled 2026-10-21 (AT-845) with no files dropped: the Draft 3 paper in `latex/`, `deep-research/`, `review/`, and the evidence-screen companion in `evidence-screen/`. Add new screening receipts, protocol versions and tests there; add manuscript text only in `latex/`. Keep `evidence-screen/` paths stable (its checks hash its sources and receipts).
