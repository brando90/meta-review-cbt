"""Typeset the frozen coverage counts shared by both paper builds."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / 'latex/tables/review_coverage.tex'
TOPICS = ('Executive demands', 'Cognitive component', 'Effect estimates',
          'Response and dropout', 'Relapse', 'Harms', 'Patient factors',
          'Context', 'Delivery', 'Mechanism')


def render(result):
    lines = [r"""\begin{table}[!htbp]
\centering
\caption{How many primary reviews met the documentation criteria?}
\label{tab:coverage}
\begingroup
\small
\setlength{\tabcolsep}{3pt}
\renewcommand{\arraystretch}{1.12}
\begin{tabular}{@{}llrrrrrr@{}}
\toprule
 & Explanation & Read & Pending & Low & Both & Explicit & Max. \\ \midrule"""]
    for i, topic in enumerate(TOPICS, 1):
        g = result['by_reason'][f'R{i}']
        values = [g['primary'], len(g['pending']), g['robis']['lower'],
                  g['joint']['lower'], g['joint_explicit']['lower'], g['joint']['upper']]
        lines.append(f'R{i} & {topic} & ' + ' & '.join(map(str, values)) + r' \\')
    lines.append(r"""\bottomrule
\end{tabular}
\endgroup
\par\smallskip
\begin{minipage}{\linewidth}
\small
\emph{Note.} Read and pending refer to the frozen set after excluding two
overviews. Low requires low concern in all four ROBIS domains and the
preliminary overall field. Both also requires documentation of all seven
selected AMSTAR~2 items, allowing partial credit and references to supplements.
Explicit removes those allowances. Max.\ assumes every pending review meets
both criteria. Each review can address several explanations.
\end{minipage}
\end{table}
""")
    return '\n'.join(lines)


if __name__ == '__main__':
    OUT.write_text(render(json.loads((HERE / 'coverage.json').read_text())))
