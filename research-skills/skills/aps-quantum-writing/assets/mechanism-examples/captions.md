# Synthetic two-mode mechanism examples

The two mode amplitudes $a$ and $b$ evolve under the generator $A=[[-\kappa_a/2-i\Delta,-ig],[-ig,-\kappa_b/2]]$. Here $g$ couples the modes and $\Delta$ is the frequency of mode $a$ relative to mode $b$. The energy decay rates are $\kappa_a=1$ and $\kappa_b=0.08$ in the chosen units. The amplitude decay rate of each uncoupled mode is half its energy decay rate. The figures illustrate deterministic calculations.

## response_map.pdf (178 × 69 mm working double-column canvas)

Driven response of two coupled modes in a synthetic linear model. Frequencies and coupling $g$ are given in units of the energy decay rate $\kappa_a$ of mode $a$. (a) The color scale gives the squared amplitude $|a|^2$ under unit drive at $g=0.1$, from dark blue to yellow on a logarithmic scale of 0.01 to 4. The drive frequency $\omega$ and the bare detuning $\Delta$ of mode $a$ are measured relative to mode $b$. The white dashed line selects the cut at $\Delta=0$. (b) The solid blue curve shows this cut. The dashed orange curve gives the uncoupled response at $g=0$ with both bare loss rates unchanged.

## pole_trajectory.pdf (85 × 82 mm working single-column canvas)

Poles of a synthetic pair of resonant modes as their coupling $g$ increases from 0 to 0.6. For each eigenvalue $\lambda$ of the amplitude generator, the horizontal coordinate $-\mathrm{Im}\,\lambda$ is the pole frequency and the vertical coordinate $-\mathrm{Re}\,\lambda$ is the amplitude decay rate. Both coordinates and $g$ are in units of the energy decay rate $\kappa_a$ of mode $a$. The blue and orange branches start at the slower and faster decay rates, respectively. The black cross and its label mark the exceptional point (EP) at $g_{\mathrm{EP}}=0.23$. Beyond it, the frequencies separate at equal decay rate 0.27. Gray circles, green squares and pink triangles locate both poles at $g=0$, $0.1$ and $0.25$, respectively.

## dynamics.pdf (178 × 68 mm working double-column canvas)

Free evolution of two resonant modes in a synthetic linear model. Initially their amplitudes are $a=1$ and $b=0$. Energies are normalized to the initial total energy. Time $t$ is plotted as $\kappa_a t$, where $\kappa_a$ is the energy decay rate of mode $a$ and sets the unit of coupling $g$. (a) The solid blue and green curves give the energies $|a|^2$ and $|b|^2$, respectively, at $g=0.1$. The inset magnifies $|b|^2$ over the same time interval. The dashed orange curve shows $|a|^2$ at $g=0$. (b) The logarithmic vertical axis gives the total energy $|a|^2+|b|^2$ for $g=0.1$ (solid blue) and $g=0$ (dashed orange).

## Interpretation of the examples

The cut resolves the interference feature in the driven spectrum. The time traces show where the excitation goes. With zero coupling the second mode remains empty. With finite coupling the energy redistributes while the bare loss rates remain fixed. The matrix exponential gives a monotonically decreasing total energy because $d(|a|^2+|b|^2)/dt=-\kappa_a|a|^2-\kappa_b|b|^2$. At $g=0.1$ the amplitude decay rates are approximately 0.06288 and 0.47712. At $g=0.25$ both rates are 0.27, so the distinction between slow and fast decay no longer applies. The examples contain no dephasing control, experimental sampling or stochastic trajectories.

## Reproduction and limits
Run python scripts/generate_mechanism_examples.py --out assets/mechanism-examples. Run python -m unittest discover -s tests. NumPy, SciPy and Matplotlib are required. PDF/PNG exports retain canvas dimensions; these widths are configurable working presets, not journal-specific aspect-ratio mandates. Do not infer error bars, noise resilience, nonlinear protection, phase transitions or a thermodynamic limit from this model. The footprint function explicitly chooses single/double width and height, independently of journal. The example widths here belong only to these examples. For a new manuscript aps_figure_style.size now starts at 85 mm for every supported journal.
