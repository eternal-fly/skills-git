# Paper code release and Lean formal verification

Use this author workflow for preparing or auditing research artifacts. It is separate from journal submission rules. Follow the requested scope. A combined package requires both checks. A code-only or Lean-only request requires the corresponding check. A limited audit can report findings but cannot certify the whole paper. Preparing files does not authorize publishing them.

## Establish coverage from the paper

Identify the exact manuscript revision, including appendices, End Matter and all Supplemental Material. Reconcile the source with the rendered documents. Inventory results from those documents, including unnumbered claims, captions, insets and supporting files. An inventory inferred solely from available scripts or theorem names can miss the work that matters most.

Use the same paper identifiers in two separate records. A statement with a formal bound and a measured value needs an entry in each, with different evidence. Keep inputs, execution, logs and acceptance decisions separate. Neither directory may rely on running the other or reading its outputs. Reconcile the inventories after a revision and rerun affected checks. Report missing documents or inputs by name.

For each record, reconcile the expected items with those checked, missing or failing. Report the counts and identify any exclusions with reasons. Require complete coverage and zero unresolved items for that part. A genuinely inapplicable category has no passing results.

## Numerical code

Before public release, independently recompute **all numerical results, data figures and tables** from the main and supporting material. Cover every panel, plotted point or grid cell, series, reference curve, fit, uncertainty and table entry, including the quantities printed in text and captions. Check externally supplied values against the identified sources. For measurements, start from the original observations and redo the analysis. Distinguish this from repeating the experiment. Identify purely illustrative elements explicitly and check any quantities they contain.

Start in a clean workspace from the stated model, parameters or raw inputs. Reconstruct the calculation independently of the production path, for example by a separate implementation or an equivalent derivation. A second run of the same routine, cached summaries, digitized plots, copied tables and visual agreement alone cannot supply this check. Reserve the reported values for comparison. Match the full domain, selection rules, exclusions, units and normalization. For stochastic results, preserve the sampling unit, generator, seeds or seed rule and uncertainty method. Distinguish reproducing the original draws from comparing independent samples.

Define the comparison before inspecting discrepancies. Check exact results exactly. Justify numerical tolerances from precision, rounding and uncertainty. Check the unrounded values where available, the displayed values, and any threshold or ordering that affects the inference. Compare the regenerated figures and tables with the rendered paper as well as the underlying numbers. Investigate discrepancies and repeat affected checks. Do not loosen tolerances to obtain agreement.

Record each paper location, input provenance, independent method, command, expected and recomputed result, difference, criterion and outcome. Large arrays can link to full machine-readable comparisons. An unresolved mismatch, missing input or unexamined result blocks numerical sign-off and code release. After verification, package sources, the independent check, pinned dependencies, permitted inputs or precise retrieval instructions, regeneration commands and the numerical record in `code/`. Replay the packaged workflow in isolation and compare its outputs before release.

## Lean proofs

Account for **every formal derivation and conclusion** in the same revision, including intermediate identities, inequalities, limiting arguments, auxiliary lemmas and consequences stated only in prose or the supplement. Map each location to the relevant Lean file, fully qualified declaration and proof steps. For an imported result identify the theorem and verify its hypotheses at the use site. Compare definitions, quantifiers, domains, assumptions, edge cases and conclusion strength with the actual statement. Check each derivation as well as the final result. Flag a stronger premise, weaker conclusion, vacuous hypothesis or finite special case as a gap.

Make modeling assumptions explicit hypotheses. Separate empirical claims and conjectures from the formal statements they motivate. Keep a formal implication conditional on its assumptions. Numeric agreement, simulation output and externally asserted certificates cannot discharge proof obligations. Where a proof uses computation, require a proof term checked by the kernel.

Pin `lean-toolchain`, the Lake configuration and dependency revisions. From a fresh project build all mapped modules, including those outside the default targets. For example, run `lake build` with the actual targets, then `lake env lean Audit.lean` if that file imports all proof modules and checks every mapped declaration with `#print axioms`. Inspect transitive dependencies. Record the accepted foundations, normally `propext`, `Classical.choice` and `Quot.sound` as needed. Reject `sorry`, `admit`, `sorryAx`, unproved project axioms, unchecked external or native evaluation axioms and omitted targets. A successful build alone establishes neither coverage nor fidelity to the paper.

Keep the statement mapping, commands, build results, axiom reports and any open obligations in the Lean record. Resolve every formal gap before signing off. Package the checked sources, `lean-toolchain`, `lakefile.lean` or `lakefile.toml`, `lake-manifest.json` when used, and the formal record in `lean/`. Repeat the build and axiom audit from the packaged sources without `code/` present.

For command and trust details see the Lean reference on [Lake](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/) and [axioms](https://lean-lang.org/doc/reference/latest/Axioms). Use the project's pinned version.

## Deliver the paper directory

```text
<paper title>/
  README.md
  code/
  lean/
```

Use the full paper title. Replace only filesystem-incompatible characters as needed and keep the exact title in the README. For a single deliverable, include only that directory and state the other part's status. Keep incomplete work separate from a verified release. Never use an empty directory as evidence.

Adapt the [root README template](../assets/paper-release/README.template.md). Match the arXiv abstract page and, once published, the journal article or DOI to this work. Identify the revision actually checked. Add the verified journal link when available, keeping the preprint link. Use a plain status for any unavailable link. A pending publication link alone does not block a verified package.

Describe each directory, its prerequisites, tested commands, expected results, verification record and limits separately. Replace an absent part's instructions with its status. Check relative paths from a clean copy. Remove template fields, private paths, secrets and inputs lacking redistribution permission. Confirm that each status matches its own evidence. Keep the repository README distinct from [journal declarations and supplemental submission files](aps-format.md#submission-compliance-and-ai-tool-use).
