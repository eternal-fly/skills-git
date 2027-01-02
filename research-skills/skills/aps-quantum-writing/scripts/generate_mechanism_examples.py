"""Deterministic SYNTHETIC two-mode model, not measured data or a PRL template.
Run python scripts/generate_mechanism_examples.py --out assets/mechanism-examples
kappa_a=1, kappa_b=.08 are ENERGY decay rates (full linewidths); amplitude
rates are kappa/2. A=[[ -.5-i Delta, -i g],[-i g,-.04]]. State starts (1,0).
No fitted parameters, randomness, uncertainty, Lindblad/dephasing, or novelty claims.
"""
from pathlib import Path
import argparse,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from scipy.linalg import expm
from aps_figure_style import data_legend,style,export,COLORS


def footprint(columns,height_mm,width_mm=None):
    """Explicit final canvas; width presets are adjustable working choices."""
    widths={'single':85.,'double':178.}
    if columns not in widths: raise ValueError('columns must be single or double')
    width=widths[columns] if width_mm is None else float(width_mm)
    if width<=0 or height_mm<=0: raise ValueError('dimensions must be positive')
    return width/25.4,height_mm/25.4


def generator(g,delta=0.):
    return np.array([[-.5-1j*delta,-1j*g],[-1j*g,-.04]],dtype=complex)


def poles(g,delta=0.):
    """Amplitude-generator eigenvalues lambda; frequencies are -Im(lambda)."""
    return np.linalg.eigvals(generator(g,delta))


def response(omega,delta,g):
    b=.04-1j*np.asarray(omega)
    return b/((.5-1j*(np.asarray(omega)-np.asarray(delta)))*b+g*g)


def evolution(t,g,delta=0.):
    # Matrix exponential also works at the exceptional point.
    A=generator(g,delta)
    return np.array([expm(A*ti)@np.array([1.,0.]) for ti in t])


def label(ax,letter):
    ax.text(0,1.04,'('+letter+')',transform=ax.transAxes,weight='bold',va='bottom')


def stamp(fig):
    fig.text(.986,.024,'Synthetic linear model',ha='right',fontsize=8.25,color='#555555')


def run(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with style():
        # Dominant field map and registered cut. Absolute intensity uses common units.
        w=np.linspace(-2,2,601);d=np.linspace(-1,1,301);g=.1
        z=abs(response(w[None,:],d[:,None],g))**2
        fig=plt.figure(figsize=footprint('double',69))
        ax=fig.add_axes([.078,.207,.49,.677])
        cax=fig.add_axes([.599,.207,.013,.677])
        cut=fig.add_axes([.72,.207,.258,.677])
        im=ax.pcolormesh(w,d,z,cmap='cividis',shading='nearest',norm=LogNorm(vmin=.01,vmax=4),rasterized=True)
        ax.axhline(0,color='white',ls='--',lw=.8)
        ax.text(.025,.91,r'Cut: $\Delta=0$',transform=ax.transAxes,color='white',fontsize=8)
        ax.set(xlabel=r'Drive frequency $\omega/\kappa_a$',ylabel=r'Detuning $\Delta/\kappa_a$')
        cb=fig.colorbar(im,cax=cax,ticks=[.01,.1,1,4]);cb.ax.tick_params(labelsize=8)
        cb.ax.set_title(r'$|a|^2$',fontsize=9,pad=6)
        cb.ax.set_yticklabels(['0.01','0.1','1','4'])
        cut.plot(w,abs(response(w,0,0))**2,'--',color=COLORS[1],label=r'$g=0$')
        cut.plot(w,abs(response(w,0,g))**2,color=COLORS[0],label=r'$g=0.1$')
        cut.set(xlim=(-.7,.7),ylim=(0,4.3),xlabel=r'$\omega/\kappa_a$',ylabel=r'$|a|^2$')
        cut.set_xticks([-.5,0,.5]);label(ax,'a');label(cut,'b');stamp(fig)
        data_legend(cut, preferred=(1, 0), fontsize=8)
        export(fig,out/'response_map');plt.close(fig)

        # Eigenvalue trajectories are computed, not arbitrary arrows or cartoon poles.
        fig,ax=plt.subplots(figsize=footprint('single',82))
        fig.subplots_adjust(left=.16,right=.973,bottom=.178,top=.966)
        gg=np.linspace(0,.6,601)
        # Analytic branch follows exact characteristic equation at Delta=0.
        root=np.sqrt((.23**2-gg**2).astype(complex))
        for lam,col in zip((-.27+root,-.27-root),COLORS[:2]):
            ax.plot(-lam.imag,-lam.real,color=col,lw=1.5)
        for g,marker,col in [(0,'o','#555555'),(.1,'s',COLORS[2]),(.25,'^',COLORS[3])]:
            lam=poles(g);ax.scatter(-lam.imag,-lam.real,marker=marker,s=25,color=col,zorder=5,label=fr'$g={g:g}$')
        ax.plot(0,.27,'x',color='black',ms=6)
        ax.annotate(r'$g_{\rm EP}=0.23$',xy=(0,.27),xytext=(.09,.37),fontsize=8,arrowprops=dict(arrowstyle='-',lw=.6))
        ax.set(xlabel=r'Pole frequency $-\mathrm{Im}\lambda/\kappa_a$',ylabel=r'Amplitude decay $-\mathrm{Re}\lambda/\kappa_a$',xlim=(-.59,.59),ylim=(0,.55))
        ax.set_xticks([-.5,0,.5]);stamp(fig)
        data_legend(ax, preferred=(0, 1), fontsize=8)
        export(fig,out/'pole_trajectory');plt.close(fig)

        # Time-domain cross-check: transfer and tail, with the identical uncoupled control.
        t=np.linspace(0,80,801);v=evolution(t,.1);v0=evolution(t,0)
        fig,axs=plt.subplots(1,2,figsize=footprint('double',68))
        fig.subplots_adjust(left=.075,right=.975,bottom=.207,top=.897,wspace=.31)
        axs[0].plot(t,abs(v[:,0])**2,color=COLORS[0],label=r'$|a|^2$, $g=0.1$')
        axs[0].plot(t,abs(v[:,1])**2,color=COLORS[2],label=r'$|b|^2$, $g=0.1$')
        axs[0].plot(t,abs(v0[:,0])**2,'--',color=COLORS[1],label=r'$|a|^2$, $g=0$')
        zoom=axs[0].inset_axes([.43,.25,.52,.25])
        zoom.plot(t,abs(v[:,1])**2,color=COLORS[2]);zoom.set(xlim=(0,15),ylim=(0,.025))
        zoom.set_xticks([0,5,10,15]);zoom.set_yticks([0,.02]);zoom.tick_params(labelsize=8.25)
        zoom.set_title(r'$|b|^2$ (zoom)',fontsize=8.25,pad=3)
        axs[0].set(xlim=(0,15),ylim=(0,1.04),xlabel=r'Time $\kappa_a t$',ylabel='Mode energy (normalized)')
        axs[1].semilogy(t,np.sum(abs(v)**2,axis=1),color=COLORS[0],label=r'Total, $g=0.1$')
        axs[1].semilogy(t,np.sum(abs(v0)**2,axis=1),'--',color=COLORS[1],label=r'Total, $g=0$')
        axs[1].set(xlim=(0,80),ylim=(1e-8,1.2),xlabel=r'Time $\kappa_a t$',ylabel='Total energy (normalized)')
        for ax,l in zip(axs,'ab'):label(ax,l)
        stamp(fig)
        for ax in axs:
            data_legend(ax, fontsize=8)
        export(fig,out/'dynamics');plt.close(fig)
    captions=r'''# Synthetic two-mode mechanism examples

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
'''
    (out/'captions.md').write_bytes(captions.encode('utf-8'))
    (out/'model_provenance.json').write_text(json.dumps(dict(kind='synthetic deterministic linear model',kappa_a=1,kappa_b=.08,kappa_convention='energy decay/full linewidth; amplitude decay kappa/2',response_g=.1,dynamics_g=.1,delta_dynamics=0,initial_amplitudes=[1,0],exceptional_point=.23,amplitude_damping_g01=sorted((-poles(.1).real).tolist()),amplitude_damping_g025=(-poles(.25).real).tolist(),no_measured_data=True),indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',default='assets/mechanism-examples');run(p.parse_args().out)
