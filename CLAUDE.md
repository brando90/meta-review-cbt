# CLAUDE.md

Read `AGENTS.md` first; it is the source of truth for this repo (project goal, folder map, hard rules).

Quick reminders:
- Verified citations only (Crossref DOI check); unsourced claims get `\citegap{...}`.
- Numbers come from abstracts or full text, never from memory.
- Public repo: no personal health information about anyone.
- Build the paper with `cd latex && latexmk -pdf main.tex` before committing when the manuscript changes.
- Commit and push directly to main, following the owner's standing instruction; inspect changes and preserve concurrent work (git pull --rebase before pushing, never force-push).
- Each piece of work lives in `experiments/<name>/` on main, never in long-lived branches. Commit and push directly to `main`. Use `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record of design, code, results, figures and proofs. Do not create branches (including Codex or Cursor session branches) or pull requests, and use numbered experiments in place of GitHub issues. Shared files (README, AGENTS.md, CLAUDE.md, the manuscript) stay where they belong.
- Scope is ALL the reasons CBT fails (see `latex/sections/03-taxonomy.tex`), not only ADHD; executive function/ADHD is one reason.
