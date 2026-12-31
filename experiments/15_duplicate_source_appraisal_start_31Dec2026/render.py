"""Generate the per-field comparisons and the topic table from sealed readings."""

from appraise import HERE, audit
from render_table import TOPICS

TABLE = HERE.parents[1] / 'latex/tables/paired_coverage.tex'
COLS = ['paired', 'missing', 'original', 'reader_A', 'reader_B', 'joint',
        'phase', 'strict', 'both', 'new']
EXPLANATIONS = (
    'The surviving review compares adult ADHD treatments. It does not directly test executive function as a moderator of skill use.',
    'Neither original review survives. Interactions, precision and inconsistent reporting limit inference about individual components.',
    'No change. The trial-level comparison by control condition remains informative even without a qualifying review.',
    'The qualifying synthesis concerns adjunctive therapy in resistant depression. General response and dropout rates require other data.',
    'No change. Relapse estimates still depend on the follow-up period and which patients first responded.',
    'No change. Missing harm reports cannot establish safety. Two primary texts are unresolved.',
    'The chronic pain review loses credit. One reading accepts a different synthesis, on intellectual disability. Prognosis and treatment moderation remain distinct.',
    'The retained review concerns primary-level workers in low- and middle-income countries. Its implications depend on the service setting.',
    'No change. Observational differences between therapists do not establish the effects of changing delivery.',
    'No change. Neither temporal mediation nor the specific causal role of cognitive change is established by the audit.',
)


def rows(summary):
    for i, topic in enumerate(TOPICS, 1):
        g = summary['by_reason'][f'R{i}']
        yield [f'R{i}', topic, *[str(len(g[c])) for c in COLS]]


def markdown(summary):
    lines = ['| Reason | Topic | Paired | Missing | Original | A | B | Joint | Phase | Search | Both | New |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for row in rows(summary):
        lines.append('| ' + ' | '.join(row) + ' |')
    lines.extend(['', '### Implications for the ten claims', ''])
    for i, text in enumerate(EXPLANATIONS, 1):
        lines.append(f'- **R{i}** {text}')
    lines.extend(['', '### Exact matches on primary reviews', '',
                  '| Field | Matched | Disagreed | Total |', '|---|---:|---:|---:|'])
    for f, d in summary['agreement'].items():
        n, m = d['pairs'], d['matches']
        lines.append(f'| {f} | {m} | {n-m} | {n} |')
    return '\n'.join(lines)


def latex(summary):
    header = r"""% Generated from experiment 15 by render.py
\begin{table}[!htbp]
\centering
\caption{How many primary syntheses qualified on repeat inspection?}
\label{tab:paired}
\begingroup\small
\setlength{\tabcolsep}{3.6pt}
\begin{tabular}{@{}llrrrrrrr@{}}
\toprule
 & Topic & Read & Missing & Initial & A & B & Joint & Search \\ \midrule"""
    body = [' & '.join(row[:8]+[row[9]]) + r' \\' for row in rows(summary)]
    footer = r"""\bottomrule
\end{tabular}
\endgroup
\par\smallskip
\begin{minipage}{\linewidth}\small
\emph{Note.} Read and Missing describe the later source set.
Initial gives the earlier count with both criteria met.
A and B are separate readings by the same model family.
Joint retains common credit and treats unresolved disagreements as uncertain.
Search also requires full search details.
Requiring affirmative answers to all three interpretation questions left the joint counts unchanged.
A synthesis can appear in more than one row.
\end{minipage}
\end{table}
"""
    return '\n'.join([header, *body, footer])


if __name__ == '__main__':
    data = audit()[0]
    TABLE.write_text(latex(data))
    results = HERE / 'results.md'
    results.write_text(results.read_text().split('<!-- Generated tables -->')[0]
                       + '<!-- Generated tables -->\n' + markdown(data) + '\n')
