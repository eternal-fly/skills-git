---
name: aps-quantum-writing
description: Use for physics and quantum research manuscripts, scientific reports and figures, from physical mechanisms to writing, visual design, final-size review and APS submission formats. Also use for paper code release, independent numerical reproduction and Lean formal verification. Covers condensed matter, quantum simulation, information, error correction and machine learning.
metadata:
  version: "2.2.2"
---

# APS Quantum Research: Papers, Reports, and Figures

Begin with the scientific question. Ask what physical change would explain the observation and where competing accounts would differ. Give a clear description of the effect when its cause remains open. A procedure or a counterexample can itself be the main result.

**Plan the measurement or calculation before reducing the data.** Work back from the proposed explanation. Which physical information would averaging, selecting a state, taking a maximum, or integrating erase? [Preserve the relevant coordinates and alternatives](references/resolved-data.md). Recover verified records or compute the missing evolution, channels and controls within scope. Use the requested compute environment. [Cover the physical domain](references/mechanism-evidence.md#develop-the-evidence-the-argument-needs), including changes between familiar cases, and verify the result before choosing cuts.

**Decide whether each panel belongs in the main text.** Imagine replacing it with one sentence, an equation or a small table. [What physical relation would become hard to see?](references/branch-figures.md#does-this-panel-need-a-figure) If the reader only needs numbers, arithmetic, ranks or statistical limits, use prose or a table. Move supporting detail to the appendix or supplement. Keep consequential limits beside the claim. Do this even inside a strong composite.

**Make the physical distinction visible.** For a mechanism, ask what a reader would see if a competing explanation held. [Show where the predictions differ](references/branch-figures.md#make-the-deciding-observation-visible). If readers have to subtract panels by eye, bring the change and its reference together. Check the printed figure against the full calculation for hidden exceptions. Borrow the comparison from a sample and choose the form for this problem.

**Before recommending, drawing or revising a figure**, inspect a [relevant sample image](references/branch-figures.md#inspect-a-sample-figure) of your choice. Borrow a useful visual relationship. For new quantitative plots, use the local [paper profile](references/paper-composition.md), four-sided thin frames, inward ticks and consistent printed type. When comparing series, first try a [small frameless legend inside the axes](references/paper-composition.md#put-the-key-where-the-reader-compares-the-data). Show the actual line and marker beside a short label in natural empty space. Try one column first when it preserves the evidence. Respect a specified width.

**For single-column figures**, [check both edges in the typeset paper](references/paper-composition.md#fit-a-single-column). Bring the visible artwork close to both text margins. Align stacked plot frames exactly and keep them thin. Allow small shifts in y-axis titles, but keep every title clear of the tick numbers in all panels and figures printed at the same width.

**Before drafting a paper**, default to [letting the author choose by section](references/branch-planning.md#choose-figures-and-tables-by-section). Present all recommended figures and tables with their proposed locations, ask which to use in each section and wait for the answer before writing manuscript prose. Honor choices already made or delegated.

## Writing a research paper

Apply the author's [section structure](references/branch-writing.md#introduction) to full drafts, substantive rewrites and the corresponding sections, including Letters. **Introduction, at least five paragraphs.** Open with the concrete field background. Spend the first three or four paragraphs on the development from original work to the closest theory or experiment. In paragraph four or five, respectively, derive the central problem. Then give our answer, the idea behind it and a brief account of how the paper establishes it. **[Conclusions](references/branch-writing.md#conclusion), at least three paragraphs.** Use the first two to interpret the answer and the specific contributions. Close with what they change and the research questions that follow. Count real paragraphs and check their roles before delivery. Preserve the scope of translations and local edits.

Give [every abstract](references/abstract-narrative.md) a concrete scientific tension, a concise account of the work and its contribution, and a reason it matters. Allow modest overruns in early drafts. Keep length checks separate from writing. Explain the physics through the core equations. Collect numerical detail and auxiliary derivations in a linked appendix. In [supporting material](references/prose-conventions.md#citations-in-supporting-material), use numbered citations at the claim. Keep journal names, volume and issue strings and raw identifiers out of the prose. Verify the reference list.

**[Protect the abstract, Introduction and Conclusions](references/branch-writing.md#protect-the-abstract-introduction-and-conclusions).** Preserve the field context, physical contrast and overview. Check the Introduction (17%–25%) and Conclusions (8%–12%) against the final core prose. For a body overrun, move supporting detail first, tighten the technical middle next and trim only wording at the ends as a last resort. Judge the reasoning, physical clarity and flow in the English manuscript itself. Deliver a complete, separate A4 single-column literal Chinese translation for the author to read with every full English manuscript version.

**Explain the physical comparison.** Give the comparison that decides the claim. If an equation already relates two sets of estimates, retain only the set needed to interpret that comparison. When the model predicts how the observable differs between cases, keep that quantitative prediction. Explain the physical origin of the pattern or why competing mechanisms remain indistinguishable. Put repeated values, routine robustness analyses, secondary formulas and nonessential proof steps in a [specifically cited appendix or appropriate supplement](references/branch-writing.md#core-equations-and-numerical-detail). Keep consequential sensitivity beside the claim.

**PRL Letters.** Omit End Matter by default. Keep the core argument self-contained and cite the relevant section of the separate Supplemental Material for supporting detail. Use End Matter only when the author explicitly requests it or the journal or editor requires it. Preserve existing material outside the scope of a local edit.

**[Read the assembled paper across sections](references/prl-direct-prose.md#final-manuscript-pass).** Follow each major finding from its premises to the conclusion. Read paragraph endings together for a habit of qualifying every explanation, even in affirmative sentences with different wording. Carry established conditions forward. Keep a qualification where removing it in context would change the inference. Let a mechanism lead to its consequence or end the explanation there. Replace praise with the specific comparison or design choice that matters. Judge by scientific function, preserving technical terms, real uncertainty and the conditions needed by independent readers. Respect limited edits and faithful translations.

## Follow the task

- **PLANNING** — [Organize the study](references/branch-planning.md) around the supported finding. Preserve [novelty and centrality](references/conceptual-unity.md). Compare the closest work under matched assumptions. When considering whether to split a paper or remove a result, count what the reader would lose in understanding.
- **WRITING** — [Develop the argument](references/branch-writing.md). Explain what changes, why the evidence matters and what remains uncertain. Follow [author preferences](references/prose-conventions.md). Keep substantive limitations and negative results beside the finding. [Routine checks](references/physical-study.md) usually fit in supporting material.
- **FIGURES** — [Bring the physics into view](references/branch-figures.md). Follow the scientific comparison through data generation, visual selection and the final rendered proof. In machine learning work, favor explanatory comparisons of behavior, performance or training. Give routine checks a supporting role unless they carry the finding.

For an APS figure delivered on its own, the caption still follows the [journal rules for credits and disclosure](references/aps-format.md#submission-compliance-and-ai-tool-use). Identify actual AI assistance with figure generation and its role when applicable. Respect the author’s specified scope and any explicit deferral.

## Paper code release and Lean verification

For a paper's research artifacts, follow the [release and verification guide](references/paper-release.md). Before releasing numerical code, independently recompute every numerical result, data figure and table in the paper and all supporting material. Package verified work in `code/`. For Lean, separately verify every formal derivation and conclusion in those same documents and package the proofs in `lean/`. Neither check can stand in for the other. Name the parent directory after the paper. Its `README.md` gives the arXiv and journal links when available and separate instructions for each part. Ordinary drafting and figure edits do not trigger a release.

## Scope and accuracy

Preserve the author's question, requested scope and sound existing choices. Keep the order of scientific importance ahead of formatting preferences. Distinguish proof, simulation, measurement, conjecture and illustration. Preserve provenance and material uncertainty. Never invent results, priority or citations. Do authorized work within scope. For advice, fixed data or faithful translation, respect that boundary.

For complete APS papers check [current journal rules](references/aps-format.md) and the author's [Introduction and Conclusions headings](references/microtypography.md#headings-for-a-complete-manuscript). Report actual checks and limits. The [worked example](references/writing-examples.md) and [tools](USE_GUIDE.md) are optional.
