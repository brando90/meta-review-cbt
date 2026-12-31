# Mechanisms and component evidence: literature slice notes

**Doc link:** <https://github.com/brando90/meta-review-cbt/blob/main/deep-research/sources/mechanisms.md>

**TLDR:** On 12-31-2026 we checked the published component estimates for panic disorder. The uncertainty around each estimate includes no incremental effect on remission.

- pompoli2018dismantling | [10.1017/S0033291717003919](https://doi.org/10.1017/S0033291717003919) | VERIFIED full text, Table 3, [experiment 15](../../experiments/15_duplicate_source_appraisal_start_31Dec2026/sources.tsv) lines 144–157, 191–196, 248–252 | 72 studies overall. Incremental odds ratios for remission and 95% credible intervals were 1.49 [0.94, 2.36] for interoceptive exposure and 1.11 [0.73, 1.73] for cognitive restructuring. Sparse interaction data. These separate estimates do not provide a direct comparison.

Scope: dismantling/component studies, mediation, exposure and inhibitory learning, third-wave alternatives, 2020-2026 work.
Companion file: `/var/lib/agent/scratch/at735/lit/mechanisms.bib` (93 entries, every DOI resolved in Crossref via bibfetch.py and title/authors/year compared with expectation).
Line format: `bibkey | DOI | design | headline numbers (quoted from abstract) | bearing on thesis | status`.
Status: VERIFIED = abstract read (Europe PMC, PubMed or OpenAlex) and quoted figures taken from it. PARTIAL = paper exists and metadata confirmed, but abstract only seen in part or via a secondary summary; no verbatim claims should be built on the flagged parts.

## Synthesis (read this first)

1. Evidence on adding cognitive restructuring (CR) for anxiety is limited. Norton and Price found no differential efficacy across components in 108 trials. Pompoli's analysis yielded uncertain estimates for interoceptive exposure and CR. In a factorial trial of 464 participants with social anxiety, psychoeducation and exposure improved outcomes at post-test. The trial detected no superiority for CR or attention training.
2. It is not clean evidence *against* cognitive methods. Ougrin (2011) found CT favoured over exposure in social phobia (though a 2012 correction re-analysed it and the data were partly mis-entered); Hofmann (2004) found continued gains to 6-month follow-up only after CBT, not exposure alone; Bryant (2008) found adding CR to exposure gave the best PTSD outcome; Resick (2008) found cognitive-only CPT beat written accounts. The thesis should say "no consistent added value", not "no value".
3. The dichotomy is blurry. Hofmann (2008) argues exposure is itself a cognitive intervention (change in expectancy of harm); Johnco (2025, n=249) found threat-expectancy change predicted anxiety reduction and that CR-before-exposure worked about as well as behavioural experiments (small, non-significant edge for experiments); Krause (2022) found order of CR and exposure did not matter. Clark-Wells CT, the top-ranked social anxiety protocol (Sun 2025), runs on behavioural experiments.
4. Mediation evidence is correlational and weak on temporal precedence. Kazdin (2007) and Cuijpers (2019) say no mechanism meets causal criteria; Burns & Spangler and Vittengl/Jarrett found little support for cognitive mediation of symptom change (median r = .06). But Lorenzo-Luaces (2015) and Cristea (2015) conclude cognitive change tracks symptom change however it is achieved, i.e. cognitive change is real but does not show that *restructuring* causes it. Anxiety-specific mediation reviews (PTSD, child anxiety) find negative cognitions are the most consistent mediator, with temporal precedence tested in a minority of studies.
5. Exposure has the strongest direct support for specific phobia (Wolitzky-Taylor), panic (interoceptive exposure), OCD (ERP, with CR alone similar on 3 comparisons) and PTSD (PE equal to CPT, small advantage in a 916-patient trial). The inhibitory-learning programme (Craske 2008, 2014, 2022) gives a mechanism that does not rely on persuasion, but its clinical superiority over standard exposure is not established by the papers read here (Craske papers are reviews or conceptual; Deacon 2013 is a single-session analogue trial).
6. Efficacy magnitude is moderate once controls are fair: Cuijpers 2016: g = 0.75 to 0.88 overall but only 17.4% of trials high quality and over 80% of anxiety trials used waiting lists; Carpenter 2018 placebo-controlled g = 0.56; Hofmann & Smits OR 4.06 vs placebo. Fits "real but moderate".
7. Third-wave and mindfulness approaches match CBT rather than beat it: ACT vs CBT n.s. (A-Tjak p = .140; Oest d = 0.16 n.s., and "not yet well-established for any disorder"); MBT vs CBT g = -0.07 (Khoury); MBSR non-inferior to escitalopram (Hoge 2023). Metacognitive therapy looks better than CBT in small, allegiance-laden trials (Nordahl 2018 recovery 65% vs 38%). None of this proves restructuring is unnecessary, but it shows a range of non-persuasion methods reach similar outcomes.
8. Execution-demand premise has support from basic work, not from treatment trials: anxiety reduces working-memory capacity (Moran 2016, g = -.334, 177 samples), acute stress abolished benefit of a trained reappraisal strategy (Raio 2013), and in one small pilot older GAD patients with persistently low executive function did not respond to CBT (Mohlman 2005). No trial read here tests whether executive function moderates CR vs exposure specifically. This is the thesis's weakest empirical link and should be framed as a hypothesis. ADHD-specific evidence is outside this slice.
9. Most dismantling designs are underpowered: Cuijpers 2019 (16 component studies, pooled full-vs-reduced g = 0.21) says they lack "the statistical power nor the quality to draw any meaningful conclusion". Absence of evidence for CR's added value is therefore weak evidence of absence.
10. Depression studies (Jacobson, Dimidjian, COBRA, Cuijpers 2007) are the best-known "cognitive component adds nothing" results but are indirect for anxiety; use them as supporting analogy only.

---

## A. Dismantling, component and mediation studies

jacobson1996component | 10.1037/0022-006x.64.2.295 | RCT, N = 150 outpatients with major depression; BA only vs BA+automatic-thought skills vs full CT | "there was no evidence that the complete treatment produced better outcomes, at either the termination of acute treatment or the 6-month follow-up, than either component treatment"; BA and AT were "just as effective as CT at altering negative thinking" | supports (depression analogy; the foundational dismantling) | VERIFIED

dimidjian2006behavioral | 10.1037/0022-006x.74.4.658 | RCT, N = 241 MDD; BA vs CT vs paroxetine vs placebo | "Among more severely depressed patients, behavioral activation was comparable to antidepressant medication, and both significantly outperformed cognitive therapy" | supports (depression, severe subgroup only) | VERIFIED

dobson2008relapse | 10.1037/0022-006x.76.3.468 | Follow-up of the above trial (relapse/recurrence) | "Differences between behavioral activation and cognitive therapy were small in magnitude and not significantly different across the full 2-year follow-up"; CT-exposed patients "significantly less likely to relapse" than medication-withdrawn | complicates (CT has durable effects, BA nearly as durable) | VERIFIED

cuijpers2007behavioral | 10.1016/j.cpr.2006.11.001 | Meta-analysis, 16 studies, 780 subjects, activity scheduling for depression | pooled g = 0.87 (95% CI 0.60-1.15) vs control; vs cognitive therapy (10 studies) g = 0.02; also non-significant at follow-up | supports (depression) | VERIFIED

richards2016cobra | 10.1016/s0140-6736(16)31140-0 | Non-inferiority RCT, 221 BA vs 219 CBT, depression, UK | "BA was non-inferior to CBT (mITT: CBT 8.4 PHQ-9 points [SD 7.5], BA 8.4 [7.0], mean difference 0.1 [95% CI -1.3 to 1.5])"; BA deliverable by junior workers | supports (simpler behavioural therapy does as well; depression) | VERIFIED

longmore2007challenge | 10.1016/j.cpr.2006.08.001 | Narrative critical review of component studies and mediation | "A comprehensive review of component studies finds little evidence that specific cognitive interventions significantly increase the effectiveness of the therapy"; "little empirical support for the role of cognitive change as causal" | supports (core citation; narrative, 2007, not meta-analytic) | VERIFIED

lorenzoluaces2015complicated | 10.1016/j.cpr.2014.12.003 | Conceptual/critical review of cognitive procedure -> cognitive change -> symptom change links (depression) | "cognitive procedures are effective in alleviating symptoms of depression and that cognitive change, regardless of how it is achieved, contributes to symptom change" | complicates/against (the best rebuttal to Longmore and Worrell; authors stress methodological limits of mediation work) | VERIFIED

cristea2015dysfunctional | 10.1016/j.cpr.2015.08.003 | Meta-analysis, 26 studies, 2002 patients, CBT for depression effect on dysfunctional thinking | CBT vs control g = 0.50 (0.38-0.62); CBT vs other psychotherapies g = 0.17 (p = .31); vs pharmacotherapy g = 0.04 (4 studies); "thought content... simply another symptom that changes subsequent to treatment" | complicates (cognitive change is robust but not specific to CBT) | VERIFIED

burns2001attitudes | 10.1016/s0005-7894(01)80008-3 | SEM on about 521 CBT outpatients (depression and anxiety) | Abstract (seen only in snippet): changes in dysfunctional attitudes correlated with changes in mood, but results "inconsistent with" cognitive-mediation, mood-activation and circular-causality hypotheses; suggests a third variable | supports (cognitive change as correlate, not cause) | PARTIAL (sample size and wording from a ScienceDirect snippet; abstract not seen in full)

vittengl2014mediators | 10.1521/ijct.2014.7.3.251 | N = 523 recurrent MDD, acute-phase CT (Jarrett cohort); cross-lagged tests | cognitive content improved (median d = 0.96) but "Evidence for cognitive mediation of symptom reduction was limited (median r = .06)"; symptom-to-cognition r = .07 | supports (cognitive change is a correlate; depression) | VERIFIED

strunk2007skills | 10.1037/0022-006x.75.4.523 | N = 35 CT responders, relapse prediction | CT coping skills and in-session independent use "predicted lower risk for relapse in the year following treatment", not explained by end-of-treatment severity | against (cognitive skills may protect from relapse; very small sample, depression) | VERIFIED

kazdin2007mediators | 10.1146/annurev.clinpsy.3.022806.091432 | Methodological review | "we cannot provide an evidence-based explanation for how or why even our most well studied interventions produce change"; highlights cognitive change in CT for depression as an illustration | supports (caution on mechanism claims, on both sides) | VERIFIED

cuijpers2017components | 10.1080/10503307.2017.1395922 | Systematic review/meta-analysis, 16 component studies, 22 comparisons (adult depression); published online 2017, issue 2019 | pooled full-minus-reduced g = 0.21 (95% CI 0.03-0.39); one adequately powered study found emotion-regulation skills added to CBT; "None of the other studies had enough power to detect an effect size smaller than g = 0.55"; "do not have the statistical power nor the quality to draw any meaningful conclusion" | complicates (null component results are uninformative; slight pooled advantage for full packages) | VERIFIED

cuijpers2019commonfactors | 10.1146/annurev-clinpsy-050718-095424 | Narrative review | "Currently, no common or specific factor meets these criteria and can be considered an empirically validated working mechanism" | complicates (applies equally to exposure and CR; keeps thesis modest) | VERIFIED

kazantzis2010homework | 10.1111/j.1468-2850.2010.01204.x | Meta-analysis, 46 studies, N = 1,072 (abstract text from OpenAlex) | pre-post d = 1.08 for therapy with homework vs 0.63 for control; "pooled ES of d = 0.48 favoring homework" in controlled same-therapy contrasts; no outlier or publication-bias evidence | supports (behavioural practice between sessions helps; homework is not restricted to cognitive tasks) | VERIFIED

kazantzis2016quality | 10.1016/j.beth.2016.05.002 | Meta-analysis, 17 studies, N = 2,312 CBT clients | post-treatment homework compliance-outcome: quantity g = 0.79 (95% CI 0.57-1.02, k = 15), quality g = 0.78 (0.03-1.53, k = 3); at follow-up quantity 0.51, quality 1.07 | supports/complicates (correlational compliance-outcome; confounded by early improvement; does not say which homework type) | VERIFIED

kazantzis2018processes | 10.1007/s10608-018-9920-y | Review of meta-analyses, 558 CBT meta-analyses screened, 30 included | Strongest process support for cognitive strategies (n = 8 meta-analyses) and behavioural strategies (n = 3) in anxiety and depression; alliance (8) and homework (6) in-session; "evidence base for process-outcome relations in CBT is just emerging" | complicates/against (authors of the pro-CBT camp rate cognitive strategies as best-supported process; counts of meta-analyses, not component effects) | PARTIAL (abstract content from two independent web extractions that agree; not verbatim, counts should be rechecked against the PDF)

---

## B. Exposure, inhibitory learning, and exposure vs cognitive work in anxiety-related disorders

### B1. Meta-analyses of CBT and its components

norton2007metaanalytic | 10.1097/01.nmd.0000253843.70149.9a | Meta-analysis, 108 CBT trials, anxiety disorders | "Cognitive therapy and exposure therapy alone, in combination, or combined with relaxation training, were efficacious across the anxiety disorders, with no differential efficacy for any treatment components for any specific diagnoses"; GAD and PTSD outcomes superior to social anxiety | supports (components equivalent) but also means CR is not inferior | VERIFIED

deacon2004review | 10.1002/jclp.10255 | Narrative review of meta-analyses | "Pure behavioral therapies also are effective and appear to work as well as combined treatment for some disorders. Due to the small number of outcome studies involving pure cognitive treatments, reliable conclusions about the effectiveness of this approach cannot be offered" | supports (pure CT under-tested in 2004) | VERIFIED

olatunji2010review | 10.1016/j.psc.2010.04.002 | Narrative review of meta-analyses | "CBT procedures (particularly exposure-based approaches) are highly efficacious"; CBT beats waitlist and placebo | supports (as framed by CBT researchers) | VERIFIED

ougrin2011exposure | 10.1186/1471-244x-11-200 | Meta-analysis, 20 RCTs, n = 1,308 directly comparing CT vs exposure | "No statistically significant difference" in PTSD, OCD, panic; "statistically significant difference favouring CT versus E in Social Phobia both in the short-term (Z = 3.72, p = 0.0002) and the long-term (Z = 3.28, p = 0.001)" | complicates/against (cognitive therapy beat exposure in social anxiety) | VERIFIED

ebrahim2012correcting | 10.1186/1471-244x-12-202 | Re-analysis of Ougrin | Original meta-analysis "incorrectly meta-analysed"; corrected social-phobia SMD -0.66 (-1.19 to -0.14) short term; "correcting the errors did not change the interpretation of the findings considerably" | complicates (the social-anxiety CT advantage survives but with correction and few trials) | VERIFIED

wolitzkytaylor2008phobia | 10.1016/j.cpr.2008.02.007 | Meta-analysis, 33 randomized studies, specific phobia | "exposure-based treatment produced large effects sizes relative to no treatment. They also outperformed placebo conditions and alternative active psychotherapeutic approaches"; in vivo beat other exposure modes at post-treatment but not follow-up | supports (specific phobia; note this is not a CR dismantling) | VERIFIED

rosaalcazar2008ocd | 10.1016/j.cpr.2008.07.001 | Meta-analysis, 19 studies, 24 comparisons, OCD | ERP alone d+ = 1.127, CR alone d+ = 1.090 (only 3 comparisons), ERP+CR d+ = 0.998; therapist-guided exposure better than self-exposure | complicates (CR alone as good as ERP in a thin evidence base) | VERIFIED

pompoli2018dismantling | 10.1017/s0033291717003919 | Component network meta-analysis, 72 studies, 4,064 participants, panic disorder | "Interoceptive exposure and face-to-face setting were associated with better treatment efficacy and acceptability. Muscle relaxation and virtual-reality exposure were associated with significantly lower efficacy"; breathing retraining and in vivo exposure improved acceptability with small efficacy effects; abstract does not identify CR as a significant efficacy driver; best vs worst CBT package OR for remission 7.69 (1.75 to 33.33) | supports (the key component NMA; CR neither singled out as helping nor hurting in abstract) | VERIFIED

carpenter2018placebo | 10.1002/da.22728 | Meta-analysis, 41 placebo-controlled RCTs, N = 2,843, anxiety-related disorders | placebo-controlled g = 0.56 on target symptoms; OR 2.97 for response; "Interventions primarily using exposure strategies had larger effect sizes than those using cognitive or cognitive and behavioral techniques, though this difference did not reach significance" | supports (moderate effect; exposure-first numerically larger) | VERIFIED

hofmann2008placebo | 10.4088/jcp.v69n0415 | Meta-analysis, 27 placebo-controlled trials | completer pooled g = 0.73 (abstract prints "95% CI = 0.88 to 1.65", which does not contain 0.73, so the abstract has a typo); response OR = 4.06 (2.78 to 5.92); weakest in panic | supports (CBT real vs placebo; do not quote the CI) | VERIFIED (CI typo flagged)

hofmann2012efficacy | 10.1007/s10608-012-9476-1 | Review of 106 meta-analyses (269 identified) | "The strongest support exists for CBT of anxiety disorders, somatoform disorders, bulimia, anger control problems, and general stress"; "In general, the evidence-base of CBT is very strong" | against (CBT efficacy is real; fairness citation) | VERIFIED

cuijpers2016effective | 10.1002/wps.20346 | Meta-analysis, 144 trials (184 comparisons), MDD/GAD/panic/SAD | g = 0.75 (MDD), 0.80 (GAD), 0.81 (panic), 0.88 (SAD); publication bias adjusted GAD g = 0.59; "Only 17.4% of the included trials were considered to be high-quality"; "More than 80% of trials in anxiety disorders used waiting list control groups"; effects "small to moderate" vs care-as-usual or pill placebo | supports (real but moderate, overstated by weak controls) | VERIFIED

cuijpers2016relative | 10.1016/j.janxdis.2016.09.003 | Meta-analysis, 42 studies, GAD/SAD/panic, generic anxiety measures | Effect on BAI larger for panic (13.33 points) than GAD (6.06) and SAD (5.92); "high risk of bias in most studies" | complicates (disorder differences; no component contrast) | VERIFIED

tolin2010cbt | 10.1016/j.cpr.2010.05.003 | Meta-analysis, 26 studies, N = 1,981, bona fide treatments only | "CBT was superior to psychodynamic therapy, although not interpersonal or supportive therapies"; advantage evident "only among patients with anxiety or depressive disorders"; allegiance correlated with CBT superiority | against (CBT beats some alternatives in anxiety) | VERIFIED

mayowilson2014social | 10.1016/s2215-0366(14)70329-3 | Network meta-analysis, 101 trials, 13,164 participants, social anxiety disorder | individual CBT SMD -1.19 (95% CrI -1.56 to -0.81) vs waitlist; vs psychological placebo -0.56 (-1.00 to -0.11); exposure and social skills -0.86; individual CBT better than psychodynamic and than mindfulness/IPT/supportive | against (a cognitive protocol, Clark-Wells type, is top-ranked; those protocols use behavioural experiments) | VERIFIED

sun2025socialnma | 10.1016/j.jad.2025.02.092 | Bayesian NMA, 92 studies (90 RCTs), social anxiety; six psychotherapies including CR and exposure therapy | "CBT was generally the most effective psychotherapy. The Clark and Wells CBT protocol showed the highest efficacy (SMD: 1.42, 95 % CrI: [1.14, 1.70])"; abstract does not report CR-vs-exposure ranks | against/complicates (cognitive-led protocol ranks first; no component contrast reported in abstract) | VERIFIED

### B2. Inhibitory learning and exposure mechanisms

craske2008optimizing | 10.1016/j.brat.2007.10.003 | Theoretical review | "neither the degree by which fear reduces nor the ending fear level predict therapeutic outcome"; inhibitory learning central to extinction | supports (exposure works through learning, not habituation or persuasion) | VERIFIED

craske2014maximizing | 10.1016/j.brat.2014.04.006 | Clinical/theoretical paper with case studies | exposure "effective" but "a substantial number of individuals fail to benefit or experience a return of fear"; eight optimisation strategies (expectancy violation, deepened extinction, variability, etc.), explicitly distinguished from 'belief disconfirmation' within standard CBT | supports (mechanism is behavioural; no efficacy trial in this paper) | VERIFIED

craske2022optex | 10.1016/j.brat.2022.104069 | Update/clinical tool paper | exposure "emphasizes inhibitory learning and retrieval as its primary mechanism for long-term reduction in fear, anxiety, and avoidance"; fundamental strategies include expectancy violation and mental rehearsal after exposure | supports/complicates (expectancy is cognitive in content; CR before exposure discouraged) | VERIFIED

hofmann2008extinction | 10.1016/j.cpr.2007.04.009 | Review | "exposure therapy is a form of cognitive intervention that specifically changes the expectancy of harm" | complicates (top-down/bottom-up split is not clean) | VERIFIED

jacoby2016inhibitory | 10.1016/j.cpr.2016.07.001 | Critical review of human experimental studies, OCD | ILT "consistent with empirical evidence that raises questions about the more traditional (i.e., habituation) explanation"; common theme of "desirable difficulties" | supports (lab evidence; clinical benefit not shown in abstract) | VERIFIED

deacon2013interoceptive | 10.1016/j.brat.2013.06.006 | RCT, N = 120 with elevated anxiety sensitivity, single session, 4 arms | intensive interoceptive exposure gave greater reductions in anxiety sensitivity than low-dose IE; "Maintenance of gains during the follow-up period did not differ between conditions"; fear toleration and negative expectancies "fully mediated" the advantage | supports/complicates (analogue sample; short follow-up; expectancy is the mediator) | VERIFIED

johnco2025restructuring | 10.1037/ccp0000953 | RCT, N = 249 adults with public-speaking anxiety, single intensive session | "The BE and CR + EXP groups showed superior anxiety reduction... compared to exposure without explicit processing"; "nonsignificant small effect size difference... favoring BE over CR + EXP"; "Greater threat expectancy change during exposure tasks was associated with greater anxiety reduction" | complicates (CR before exposure did not hurt; explicit cognitive processing helped relative to bare exposure; analogue sample) | VERIFIED

krause2022claustrophobia | 10.1177/01454455221075754 | RCT, N = 93 claustrophobia, CR before vs after exposure | "both groups experienced similar overall expectancy reduction"; "the order of these interventions does not impact outcome"; large improvements in both | complicates (tests Craske's order advice; no support for a penalty from CR) | VERIFIED

demooij2023social | 10.1007/s10826-023-02536-w | Cluster-randomised microtrial, 191 children aged 8-13 with elevated social anxiety | "both of these intervention components were effective, with more favorable effects for exposure. Combining exposure and cognitive restructuring techniques did not yield greater benefit than either component alone" | supports (children, indicated prevention, self-report; CR not additive) | VERIFIED

sipka2025factorial | 10.1159/000542425 | Full factorial RCT (2^4, 16 conditions), N = 464 adults with SAD, internet CBT | "Conditions including psychoeducation and exposure were significantly more effective... Conditions including cognitive restructuring and attention training did not show superiority over conditions without them at post"; all conditions beat no-component; at follow-up exposure/psychoeducation advantage "not significant anymore" | supports (best direct component test in SAD; CR not harmful, just not additive; advantage is about speed) | VERIFIED

lopes2025mediation | 10.1016/j.brat.2025.104816 | Mediation analysis of the factorial trial above (N = 464) | exposure effect "mediated by reduced use of safety behaviors and reduced negative social cognitions"; "Self-focused attention was consistently identified as an inert mechanism of change" | complicates (cognitive change appears as a consequence of exposure) | VERIFIED

### B3. PTSD and OCD

foa2005pecr | 10.1037/0022-006x.73.5.953 | RCT, N = 171 female assault survivors; PE vs PE+CR vs waitlist | "The addition of CR did not enhance treatment outcome" | supports | VERIFIED

bryant2008cr | 10.1037/a0012616 | RCT, 118 civilian trauma survivors; IE, IVE, IE/IVE, IE/IVE+CR, 8 sessions | PTSD at 6 months: 31% (IE/IVE/CR) vs 75% (IE), 69% (IVE), 63% (IE/IVE); "optimal treatment outcome may be achieved by combining CR with exposure" | against (CR added value) | VERIFIED

resick2008dismantle | 10.1037/0022-006x.76.2.243 | Dismantling RCT, N = 150 women with PTSD; full CPT vs cognitive-only (CPT-C) vs written accounts | all three improved substantially; "CPT-C condition reported greater improvement in PTSD than the WA condition" | against (cognitive-only worked; note written accounts are a weak exposure) | VERIFIED

powers2010pe | 10.1016/j.cpr.2010.04.007 | Meta-analysis, 13 studies, N = 675, prolonged exposure | g = 1.08 (primary) vs controls; "no significant difference between PE and other active treatments (CPT, EMDR, CT, and SIT)" | complicates (exposure works but is not better than cognitive alternatives) | VERIFIED

schnurr2022pevscpt | 10.1001/jamanetworkopen.2021.36921 | RCT, N = 916 veterans, PE vs CPT | PE SMD 0.99 vs CPT 0.71 improvement; difference 2.42 CAPS-5 points (0.53-4.31), "not clinically significant (SMD, 0.17)" | complicates (small edge for exposure over a cognitive therapy) | VERIFIED

### B4. Mediation and mechanisms in anxiety disorders

smits2004fear | 10.1037/0022-006x.72.4.646 | Mediation, 90 CBT patients and 40 waitlist, panic | treatment accounted for 31% of symptom-reduction variance; fear of fear fully mediated global disability, partly mediated agoraphobia, anxiety, panic frequency | complicates (pre-post mediation, no temporal ordering) | VERIFIED

hofmann2004mediation | 10.1037/0022-006x.72.3.392 | RCT, N = 90 social phobia; CBT group vs exposure group without explicit cognitive interventions vs waitlist | both beat waitlist, no difference at post; estimated social cost mediated both; "only participants who received cognitive-behavioral therapy showed continued improvement from posttest to 6-month follow-up" | against (cognitive component may aid maintenance; one trial) | VERIFIED

goldin2012reappraisal | 10.1037/a0028555 | RCT, N = 75 generalised SAD, I-CBT vs waitlist | increases in cognitive reappraisal self-efficacy "mediated the effect of I-CBT on social anxiety", maintained to 1 year | against/complicates (self-efficacy for reappraisal, not reappraisal frequency; no exposure-only comparator) | VERIFIED

hedman2013mediators | 10.1016/j.brat.2013.07.006 | N = 94 SAD from two RCTs; individual CT vs group CBT | improvement in ICT "mainly mediated by reductions in avoidance and self-focused attention"; CBGT mediated by self-focused attention and anticipatory and post-event processing | complicates (even a cognitive therapy works partly via avoidance reduction) | VERIFIED

draheim2021threat | 10.1016/j.jbct.2020.12.004 | Meta-analysis, 19 RCTs, 1,594 participants, anxiety disorders | CBT improves threat reappraisal vs controls, g = 0.76 (95% CI 0.51-1.01) (seen in abstract via Semantic Scholar); subgroup values (waitlist 1.08, non-CBT 0.37, active controls 0.29) came from a search-tool summary | complicates (cognitive change occurs; versus non-cognitive treatments the difference is small) | PARTIAL (headline verified, subgroup numbers not)

luo2021childmediators | 10.1002/da.23116 | Meta-analysis of mediators, 17 studies, child anxiety CBT | five mediators examined; "externalizing difficulties, negative self-talk, coping, and depression mediated anxiety following treatment. Fear did not mediate the relationship" | complicates (negative self-talk mediates; children, few studies) | VERIFIED

alpert2023ptsdmediators | 10.1016/j.cpr.2023.102300 | Systematic review, 62 studies, mediators in PTSD treatments | "most consistent mediator/mechanism was reduction in negative posttraumatic cognitions, followed by between-session extinction and decreased depression"; only 47% measured mediator before outcome with at least 3 time points; 32% used growth curve modelling | complicates (cognition is the leading mediator, but design quality is weak) | VERIFIED

### B5. Executive-function link (basic and small clinical evidence)

moran2016working | 10.1037/bul0000051 | Meta-analysis, 177 samples, N = 22,061 | anxiety related to poorer working-memory capacity, g = -.334 (p < 10^-29); consistent across span types | supports (premise: anxiety taxes the capacity top-down strategies need) | VERIFIED

raio2013stress | 10.1073/pnas.1305706110 | Lab experiment, fear conditioning with cognitive regulation training, then acute stress vs control | "nonstressed participants demonstrated robust fear reduction following regulation training, whereas stressed participants showed no such reduction" | supports (small lab study in healthy adults) | VERIFIED

mohlman2005executive | 10.1016/j.brat.2004.03.007 | Pilot, older adults with GAD, CBT, executive-deficit vs intact groups | those whose EF stayed low "did not respond to CBT, while those whose scores improved responded quite well"; "some, but not all" with executive dysfunction show decreased benefit | supports (pilot; older adults; sample size not in abstract) | VERIFIED

sheppes2011choice | 10.1177/0956797611418350 | Three lab experiments on strategy choice | in low-intensity situations people choose reappraisal, in high-intensity situations they prefer distraction | supports (people avoid reappraisal when arousal is high; healthy participants) | VERIFIED

---

## C. Third-wave alternatives

### C1. ACT

hayes2006act | 10.1016/j.brat.2005.06.006 | Narrative review of ACT model and evidence | evidence "broadly supportive, but the literature is not mature"; ACT "works through different processes than active treatment comparisons, including traditional Cognitive-Behavior Therapy" (authors' own claim); "not enough well-controlled studies to conclude that ACT is generally more effective" | complicates (developer's review; mechanism claim contested by Arch & Craske) | VERIFIED

arch2008act | 10.1111/j.1468-2850.2008.00137.x | Conceptual review (text from OpenAlex) | "The general conclusion is that the treatments are more similar than distinct"; mediation issues examined | complicates (CBT and ACT share mechanisms, so ACT does not isolate a non-cognitive path) | VERIFIED

arch2012actcbt | 10.1037/a0028310 | RCT, N = 128, mixed anxiety disorders, CBT vs ACT, both with behavioural exposure | "CBT and ACT improved similarly across all outcomes from pre- to post-treatment"; ACT steeper linear CSR improvement during follow-up | supports (both contain exposure; no cognitive-free arm) | VERIFIED

atjak2015act | 10.1159/000365764 | Meta-analysis, 39 RCTs, 1,821 patients | ACT vs controls g = 0.57; vs waitlist 0.82; vs psychological placebo 0.51; vs TAU 0.64; ACT vs CBT "did not reveal any significant differences (p = 0.140)" | complicates (equal to CBT; moderate effect) | VERIFIED

ost2014act | 10.1016/j.brat.2014.07.018 | Meta-analysis, 60 RCTs, 4,234 participants | mean effect size "small (0.42)"; ACT vs cognitive or behavioural treatments "small and non-significant effect size of 0.16"; "ACT is not yet well-established for any disorder" | complicates (more sceptical of ACT than A-Tjak) | VERIFIED

bluett2014act | 10.1016/j.janxdis.2014.06.008 | Review and meta-analysis, anxiety and OCD-spectrum | psychological flexibility (AAQ) correlated with anxiety; "ACT is equally effective as manualized treatments such as cognitive behavioral therapy" (preliminary) | complicates | VERIFIED

gloster2020act | 10.1016/j.jcbs.2020.09.009 | Review of 20 meta-analyses, 100 controlled effect sizes, n = 12,477 | ACT "efficacious for all conditions examined, including anxiety"; superior to inactive controls, TAU and most active comparisons "(excluding CBT)" | complicates (journal published by ACT community; equal to CBT) | VERIFIED

### C2. Mindfulness-based approaches

khoury2013mindfulness | 10.1016/j.cpr.2013.05.005 | Meta-analysis, 209 studies, n = 12,145 | pre-post g = .55; vs waitlist .53; vs other active treatments .33; vs other psychological treatments .22; "MBT did not differ from traditional CBT or behavioral therapies (n=9; Hedge's g=-.07)" | complicates (equal to CBT; only 9 comparisons) | VERIFIED

hofmann2010mindfulness | 10.1037/a0018555 | Meta-analysis, 39 studies, 1,140 participants, mostly uncontrolled pre-post | anxiety g = 0.63; in patients with anxiety and mood disorders g = 0.97 for anxiety | supports (pre-post and uncontrolled, effect sizes inflated relative to controlled data) | VERIFIED

goldberg2018mindfulness | 10.1016/j.cpr.2017.10.011 | Meta-analysis, 142 samples, 12,005 participants, psychiatric disorders | vs no treatment d = 0.55; vs non-specific active control 0.35; vs specific active control 0.23; vs evidence-based treatments "d=-0.004"; strongest for depression, pain, smoking, addiction | complicates (not specific for anxiety; matches evidence-based treatment) | VERIFIED

strauss2014mindfulness | 10.1371/journal.pone.0096110 | Meta-analysis, 12 RCTs, n = 578, current anxiety or depressive episode | primary symptom g = -0.59 (CI -0.12 to -1.06); anxiety symptom severity g = -0.55 (CI crosses zero, "not for anxiety symptom severity"); active control g = 0.03 (0.54 to -0.48); MBCT effective, MBSR not | against (for mindfulness as an anxiety treatment: no advantage over active controls, weak anxiety-specific evidence) | VERIFIED

goyal2014meditation | 10.1001/jamainternmed.2013.13018 | Systematic review/meta-analysis, 47 RCTs, 3,515 participants, active controls | anxiety effect size 0.38 (0.12-0.64) at 8 weeks, 0.22 (0.02-0.43) at 3-6 months; "no evidence that meditation programs were better than any active treatment" | complicates (small to moderate; no advantage over active treatments) | VERIFIED

hoge2013gad | 10.4088/jcp.12m08083 | RCT, N = 93 GAD; MBSR vs stress-management education | "both interventions led to significant" improvement (rest of abstract truncated in the source I read); MBSR improved stress reactivity on the Trier test | complicates (active control improved too; numbers not captured) | VERIFIED (design and N only)

hoge2023mbsr | 10.1001/jamapsychiatry.2022.3679 | Non-inferiority RCT (TAME), 276 randomised, 208 in primary sample, anxiety disorders; MBSR vs escitalopram, 8 weeks | CGI-S reduction 1.35 (MBSR) vs 1.43 (escitalopram); difference -0.07 (95% CI -0.38 to 0.23), "noninferiority of MBSR compared with escitalopram"; adverse events 15.4% vs 78.6% | supports (a non-restructuring treatment matches a drug; no CBT arm, no pill placebo, so says nothing on CBT components) | VERIFIED

### C3. Brewer lab and related mechanism papers

brewer2011dmn | 10.1073/pnas.1112029108 | fMRI, experienced meditators vs controls | default-mode nodes "relatively deactivated in experienced meditators across all meditation types"; stronger coupling between posterior cingulate, dorsal ACC and dorsolateral PFC | complicates (neural correlate in experts, cross-sectional; not an anxiety trial) | VERIFIED

brewer2011smoking | 10.1016/j.drugalcdep.2011.05.027 | RCT, N = 88 smokers; mindfulness vs FFS, 8 sessions over 4 weeks | abstinence at 17-week follow-up 31% vs 6% (p = .012); end-of-treatment 36% vs 15% (p = .063) | supports (mindfulness aimed at the craving-habit loop, not at belief change; smoking not anxiety) | VERIFIED

elwafi2013smoking | 10.1016/j.drugalcdep.2012.11.015 | Secondary analysis, 33 adults in MT arm | craving-smoking correlation fell from r = 0.582 at baseline to r = 0.126 at end of treatment; informal practice predicted lower cigarette use | complicates (decoupling habit from craving; small, uncontrolled) | VERIFIED

brewer2013craving | 10.1037/a0028490 | Narrative review | links mindfulness to operant conditioning and craving; "preliminary efficacy in treating addictions" | complicates (theory paper) | VERIFIED

roy2021unwinding | 10.2196/26987 | RCT, N = 65 GAD; TAU (n = 33) vs TAU + app MT (Unwinding Anxiety, n = 32), 2 months | 46% (13/28) completed the program; GAD-7 median change -8.5 vs -1.0; number needed to treat 1.6; mechanism framed as reinforcement learning | supports/complicates (bottom-up target; TAU control, no active comparator, small, self-report, authors include the app's developer) | VERIFIED (abstract truncated at the p-values)

gao2022sleep | 10.1097/psy.0000000000001083 | RCT, 80 randomised (TAU vs TAU + app MT), worry-related sleep disturbance | worry-related sleep disturbance fell 27% vs 6% at 2 months; effect "mediated by decreased worry, particularly improved nonreactivity" | complicates (mechanism = nonreactivity not reappraisal; sleep outcome; same group) | VERIFIED

### C4. Metacognitive therapy and decentering

normann2014metacognitive | 10.1002/da.22273 | Meta-analysis, 16 studies (9 controlled), 384 participants | MCT vs waitlist g = 1.81, vs CBT g = 0.97, "although the latter finding should be interpreted with caution"; "small sample sizes and few active control conditions" | complicates (MCT targets thinking about thinking; not an EF-free route; small trials) | VERIFIED

normann2018metacognitive | 10.3389/fpsyg.2018.02211 | Meta-analysis, 25 studies (15 RCTs) | vs cognitive and behavioural interventions g = 0.69 post (k = 8), 0.37 follow-up (k = 7); "more trials with larger number of participants are needed" | complicates (see above; effect shrinks at follow-up) | VERIFIED

wells2010metacognitive | 10.1016/j.brat.2009.11.013 | Pilot RCT, N = 20 GAD, MCT vs applied relaxation | MCT recovery 80% vs 10% at post-treatment | complicates (tiny, developer-led, relaxation as comparator) | VERIFIED

nordahl2018metacognitive | 10.1192/bjo.2018.54 | RCT, 81 randomised GAD (CBT 28, MCT 32, waitlist 21), 2-year follow-up | MCT more effective (mean difference 9.762, 95% CI 2.679-16.845) with recovery 65% vs 38%; protocol authors declared royalties | complicates (a cognitive-metacognitive therapy outperforming a standard CBT; small, allegiance) | VERIFIED

hayesskelton2015decentering | 10.1037/a0038305 | Mechanism study, N = 64 GAD, acceptance-based behavioural therapy vs applied relaxation | decentering rose over therapy in both; "decentering was a leading indicator of change in symptoms"; rate did not differ across treatments | supports (decentering as a common mechanism, not restructuring; modest N, relaxation arm included) | VERIFIED

bernstein2015decentering | 10.1177/1745691615594577 | Conceptual review | decentering = "meta-awareness, disidentification from internal experience, and reduced reactivity to thought content" | complicates (conceptual; offers an alternative to content change) | VERIFIED

hofmann2019process | 10.1177/2167702618772296 | Position paper | proposes "a decline of named therapies defined by set technologies" and rise of mediation/moderation studies | supports (programmatic; frames the thesis's process view) | VERIFIED

chorpita2005common | 10.1007/s11020-005-1962-6 | Methods paper (youth treatments) | proposes distillation and matching of "common elements" of evidence-based interventions | complicates (youth; methods paper only, contains no data on which elements are most common; frequency claims from later Chorpita work were not read) | VERIFIED (abstract only, no frequency data quoted)

### C5. Recent comparative and mechanistic work, 2023-2026

papola2024gad | 10.1001/jamapsychiatry.2023.3971 | NMA, 65 RCTs, 5,048 participants, GAD | third-wave CBT SMD -0.76, CBT -0.74, relaxation -0.59 vs treatment as usual; at 3-12 months only CBT remained significant (SMD -0.60; -0.99 to -0.21); "CBT may represent the first-line therapy" | against (CBT has the best long-term support in GAD; third-wave similar short term) | PARTIAL (abstract read, but a correction notice exists, see below; numbers may differ slightly in the corrected paper)

papola2024correction | 10.1001/jamapsychiatry.2023.5480 | Correction notice | per a search summary: duplicated cohort and an SE/SD mix-up; all analyses rerun; "corrections do not affect the clinical interpretations or conclusions" | n/a | PARTIAL (notice not opened, summary only)

lai2026healthanxiety | 10.1192/bjp.2026.10647 | NMA + component NMA, 35 trials, 3,263 participants, health anxiety | "exposure and response prevention, cognitive restructuring and mindfulness were linked to improved treatment outcomes" | against (CR identified as a useful component here) | VERIFIED

stein2023ptsd | 10.2196/48689 | RCT, 365 Arabic-speaking participants with PTSD; internet exposure vs internet CR vs waitlist | "In both treatment conditions, PTSD... symptom severity... decreased... significantly"; both "applicable and efficacious" | complicates (CR alone worked, comparable to exposure) | VERIFIED

berwian2025computational | 10.1038/s44271-025-00251-4 | Theory/review | maps exposure and cognitive restructuring onto reinforcement-learning and representation-learning algorithms to study mechanisms | complicates (frames both as learning; no outcome data) | VERIFIED

---

## Items dropped or unverified (not in the .bib)

- clark2022reappraisal (D. A. Clark, "Cognitive Reappraisal", Cognitive and Behavioral Practice 2022, DOI 10.1016/j.cbpra.2022.02.018): metadata exists in Crossref and Semantic Scholar, but the abstract was blocked (403) and a search summary claimed it says empirical support for the "necessity or sufficiency" of CR is "scant". UNVERIFIED content; fetch from the publisher before use. Not in .bib.
- Jarrett (requested): no separate verified Jarrett paper chosen; the Jarrett cohort analysis is represented by vittengl2014mediators.
- Kazantzis 2000 (10.1093/clipsy.7.2.189): found in Crossref but abstract not read; not in .bib.
- "Brewer 2013 Mindfulness training for smoking cessation": no such paper found; the DOI-confirmed items are the 2011 RCT (brewer2011smoking), a 2013 secondary analysis (elwafi2013smoking) and a 2013 review (brewer2013craving). "Brewer 2018+ anxiety trials": only Roy 2021 and Gao 2022 verified.
- Hayes & Hofmann 2017 (10.1002/wps.20442): no abstract available; not in .bib. Chorpita & Daleiden 2009 and the 2007 JAACAP common-elements paper: DOIs found but abstracts not read; not in .bib.
- Some requested items not located as stated: Hofmann 2013 "science of cognitive therapy" not searched in detail; Roy 2020 pilot and a 2023 3-study MCT vs CBT meta-analysis (Cureus) found but excluded as weak.

## Counts

93 entries in `mechanisms.bib`: 88 VERIFIED (abstract read) and 5 PARTIAL (burns2001attitudes, kazantzis2018processes, draheim2021threat, papola2024gad, papola2024correction). UNVERIFIED items are excluded from the .bib (see above).
