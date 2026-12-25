# The membrane {#ch:mb}

A reaction has a rate and a free energy, but no direction in space. In a stirred bath, food may be far from equilibrium with its waste and still nothing will flow from one place to another. **A membrane makes two places out of one, so that a source and a sink can be kept apart.** This chapter asks what follows from that alone: what a boundary can do unaided, what it needs in order to do more, and what growth adds.

The membrane is described by its permeabilities $P$, one for each substance, and by the surface of the cell per unit volume, $s$. For a sphere of radius $R$, $s = 3/R$. What fixes $s$ is an open question (Chapter \ref{ch:oq}). Free energies are in units of $kT$, and solutions are dilute.

## A boundary at rest {#sec:mb:1}

Let the bath be held, let nothing react, and wait. Every substance that can cross moves until its free energy per particle is the same on both sides:

\begin{equation}\label{eq:mb:1}
\ln c^{\rm in}_i + q_i\psi = \ln c^{\rm out}_i, \qquad \psi = \frac{e(\varphi_{\rm in}-\varphi_{\rm out})}{kT}
\end{equation}

Here $q_{i}$ is the charge of substance $i$. The permeabilities have dropped out. They decide how long the wait is, and not where it ends.

The end state need not be uniform. Suppose the inside holds particles that can’t cross, at concentration $X$, each with charge $-q$, in a bath with a salt of single charges at concentration $c_{0}$. Neutrality of the inside then requires

\begin{equation}\label{eq:mb:2}
\sinh\psi = -\frac{qX}{2c_0}
\end{equation}

This is Donnan’s equilibrium. There is a voltage, and there are unequal concentrations of every ion. Yet no ion gains anything by crossing, so the voltage can drive nothing. **A voltage is not a battery.** What can do work is the distance from \eqref{eq:mb:1}, and at rest that distance is zero.

Water crosses too. The solutes inside outnumber those outside by

\begin{equation}\label{eq:mb:3}
X + 2c_0(\cosh\psi - 1) \;>\; 0
\end{equation}

which is positive for any $X$, charged or not. Water enters, $X$ falls, and the sum stays positive however far it falls. **A soft bag of contents in a bath whose solutes all cross has no equilibrium short of bursting.** Something must oppose the water: a stiff wall, a solute outside that can’t enter, or a process that is not at equilibrium.

## Two symmetries {#sec:mb:2}

When can a membrane move a substance from one side to the other, with the substance equally concentrated on both? Two symmetries forbid it.

*Reversal.* If nothing supplies free energy, every step is balanced by its reverse. Equal concentrations are then an equilibrium, and the flow is zero. The shape of the membrane doesn’t matter. A channel shaped like a funnel passes as much in as out.

*Reflection.* If the membrane and its supply of fuel are the same seen from either side, reflection changes the sign of the flow and changes nothing else. So $J = -J$, and the flow is zero. The size of the drive doesn’t matter. A symmetric membrane can burn fuel for ever and move nothing.

Near equilibrium the second argument is Curie’s principle. Write the flow $J$ and the rate of burning $r$ as linear in the two forces, the free energy $\Delta\mu$ gained by crossing inwards and the free energy $A$ released by the fuel:

\begin{equation}\label{eq:mb:4}
J = \mathcal L_{11}\,\Delta\mu + \mathcal L_{12}\,A, \qquad r = \mathcal L_{12}\,\Delta\mu + \mathcal L_{22}\,A
\end{equation}

Reflection reverses $J$ and $\Delta\mu$ but not $r$ and $A$. Hence $\mathcal{L}_{12} = 0$ unless the membrane has two different faces.

**To move something, a membrane must be both driven and lopsided, and either one alone gives nothing.** The lopsidedness may lie in the machinery, all pumps facing one way. It may equally lie in the fuel: a perfectly symmetric carrier moves its cargo if the fuel is on one side only. A closed surface with its reactions inside has this asymmetry for nothing. Pumps, which use it, are the subject of Chapter \ref{ch:ma}.

## Source outside, sink inside {#sec:mb:3}

Let food be present in the bath at concentration $c_{0}$, and let the inside turn food into contents. Count the contents in units of food, at concentration $m$. They leak out with permeability $P_{p}$, into a bath that has none, and food enters with permeability $P_{f}$. In steady growth at rate $\lambda$, inflow equals growth times the amount held:

\begin{equation}\label{eq:mb:5}
\lambda\,(m + c) = s\,\big[P_f\,(c_0 - c) - P_p\,m\big]
\end{equation}

The food inside, $c$, lies below $c_{0}$ by as much as the reactions can draw it down. At best $c$ is negligible, and then growth is possible if and only if

\begin{equation}\label{eq:mb:6}
\frac{P_f}{P_p} \;>\; \frac{m}{c_0}
\end{equation}

**A membrane must be at least as selective as the cell is concentrated.** Size does not enter, and neither does the speed of the reactions. A smaller cell gains food faster in proportion to its surface, and loses its contents faster in the same proportion. If the reactions can’t draw food down to nothing, $c_{0}$ in \eqref{eq:mb:6} is replaced by $c_{0} - c$.

Condition \eqref{eq:mb:6} says what the boundary is for. The food’s free energy is available everywhere in the bath. Without a membrane it could be spent anywhere, but the result would be nowhere in particular: that is the limit of large $P_{p}$. The membrane lets the source pass and keeps what the sink has made.

When \eqref{eq:mb:6} is well satisfied, size sets the pace:

\begin{equation}\label{eq:mb:7}
\lambda \;<\; \frac{s\,P_f\,c_0}{m}, \qquad\text{or for a sphere}\qquad R \;<\; \frac{3P_f\,c_0}{\lambda\, m}
\end{equation}

The permeability to food limits the speed of growth. The ratio of permeabilities decides whether there is any.

## Growth is an outflow {#sec:mb:4}

Consider a substance that crosses the membrane but is neither made nor used. Its concentration inside obeys

\begin{equation}\label{eq:mb:8}
\frac{dc}{dt} = Ps\,(c_0 - c) - \lambda c, \qquad c = \frac{c_0}{1 + \lambda/Ps}
\end{equation}

A growing cell holds it below its level in the bath. New volume appears and has to be filled, and filling takes time. **Growth acts as a pump that drives everything outwards at the rate $\lambda$, whatever it is.** A growing cell is therefore never at the equilibrium \eqref{eq:mb:1}, even for substances it ignores.

This pump opposes the water. Let the contents be uncharged, and let water cross freely, so that $X + c = c_{0}$. With \eqref{eq:mb:8},

\begin{equation}\label{eq:mb:9}
X = c_0\,\frac{\lambda}{\lambda + Ps}
\end{equation}

The concentration of the contents is now definite. No wall and no pump was needed. The cell takes in water until its contents are diluted to the level that its own growth can hold. Fast growth past a tight membrane gives a dense cell, and slow growth past a leaky one gives a dilute one (Figure \ref{fig:membrane-means}, left).

![Left: the contents of a bare growing cell, set by growth against leak. Charged contents bring other ions with them and are more dilute. Right: the mean level inside a resting cell whose bath swings by 90% about its mean. The membrane is symmetric and has no fuel. It acts only when the bath changes faster than the inside can follow.](figures/membrane-means.pdf){#fig:membrane-means}

As $\lambda$ goes to zero, so does $X$, and the volume grows without bound. **A bare cell that stops growing swells until it bursts.** The time it has is set by its spare surface. Let contents and membrane both stop increasing when the volume is $V$, and let the membrane be able to enclose at most $\xi V$. Solute now leaks in and water follows it, so that $V^{2}$ rises linearly, and the limit is reached after

\begin{equation}\label{eq:mb:10}
t = \frac{\xi^2 - 1}{2}\left(\frac{1}{\lambda} + \frac{1}{Ps}\right)
\end{equation}

where $\lambda$ is the rate at which it had been growing. A cell about to divide into two spheres has $\xi = \sqrt{2}$, and $t$ is at least $1/2\lambda$, about 0.7 of a generation. A newborn sphere has $\xi = 1$ and no time at all.

For a bare cell, then, standing still is not a resting state. To stop growing and live, it must have bought one of the three things listed in Section \ref{sec:mb:1}.

## The inside is slow {#sec:mb:5}

Equation \eqref{eq:mb:8} also gives the speed at which the inside follows the bath. A disturbance decays at the rate

\begin{equation}\label{eq:mb:11}
k = Ps + \lambda
\end{equation}

A tight membrane makes this small, but never smaller than $\lambda$. No concentration in a growing cell outlasts a generation unless something restores it.

*Shelter.* Let the bath fluctuate with correlation time $\tau$. The relative variance inside is that outside multiplied by

\begin{equation}\label{eq:mb:12}
\frac{k\tau}{1 + k\tau}
\end{equation}

The inside averages over the changes that are faster than itself. Conditions there are steadier than anywhere in the bath.

*Ratchets.* The average need not be the ordinary one. Take a membrane with no fuel and two identical faces, through which the flow is

\begin{equation}\label{eq:mb:13}
J = g(c_0) - g(c)
\end{equation}

with $g$ any increasing function. For a simple leak $g$ is proportional to $c$. For a carrier that saturates, $g$ bends down. For a substance that crosses in pairs, $g$ is proportional to $c^{2}$ and bends up. In a steady bath all of these end at $c = c_{0}$, as they must.

Now let $c_{0}$ vary quickly compared with the inside, and neglect growth. Then $c$ hardly moves, the flow must vanish on average, and

\begin{equation}\label{eq:mb:14}
g(c) = \big\langle g(c_0)\big\rangle
\end{equation}

**The inside is a mean of the outside, and the membrane decides which mean.** If $g$ bends up, the inside settles above the average of the bath. If $g$ bends down, it settles below. Only a membrane with $g$ proportional to $c$ is indifferent (Figure \ref{fig:membrane-means}, right).

This is a ratchet, and Section \ref{sec:mb:2} says where to look for its two ingredients. The drive is the changing bath, which does the work. The asymmetry is not in the membrane, which has none. **It is that the inside changes more slowly than the outside.** A small closed volume beside a large restless one is lopsided enough.

The limits of the ratchet are equally plain. By \eqref{eq:mb:14} the inside never exceeds the highest level the bath reaches. Once the bath stops changing, the store is lost at the rate $k$. An environment can lend a cell a gradient in this way, but it can’t give it one to keep.

## The potential {#sec:mb:6}

A membrane with capacitance $C$ per unit area holds the charge $C\Delta\varphi$. Charge moves when ions cross, and so does concentration, but the two settle at very different speeds. Let the ions that cross have total concentration $c$ and permeability $P$. The voltage settles in the time $CkT/(e^{2}Pc)$ and the composition in the time $1/(Ps)$. The ratio is

\begin{equation}\label{eq:mb:15}
\frac{\tau_{\rm voltage}}{\tau_{\rm composition}} = \frac{s\,C\,kT}{e^2 c}
\end{equation}

The permeability has cancelled. **Voltage is fast and composition is slow, however leaky or tight the membrane.** The ratio is, up to a factor of order one, the fraction of the ions that must cross to change the voltage by $kT/e$. For a cell of radius 0.5 µm with 0.2 M of ions it is $8 \times 10^{-5}$.

The voltage can therefore be found at each moment by holding the composition fixed and asking that no net current flow. If the field inside the membrane is uniform, the inward flow of an ion is

\begin{equation}\label{eq:mb:16}
J_i = P_i\, q_i\psi\;\frac{c^{\rm out}_i - c^{\rm in}_i\,e^{q_i\psi}}{e^{q_i\psi} - 1}
\end{equation}

For ions of single charge, with no pump that carries current, zero total current gives Goldman’s formula:

\begin{equation}\label{eq:mb:17}
\psi = \ln\frac{\sum_+ P_i\,c^{\rm out}_i + \sum_- P_i\,c^{\rm in}_i}{\sum_+ P_i\,c^{\rm in}_i + \sum_- P_i\,c^{\rm out}_i}
\end{equation}

The most permeant ion has the largest say. A cell that opens a channel to one ion moves its voltage towards that ion’s equilibrium, at almost no cost in ions.

A growing cell needs a net current after all, because it adds membrane that must be charged. In steady growth that current per unit area is

\begin{equation}\label{eq:mb:18}
i = \lambda\, C\,\Delta\varphi
\end{equation}

It is about one elementary charge per square micrometre per second, and can be neglected in \eqref{eq:mb:17}.

**The voltage is what the flows have in common.** A difference of concentration acts on one substance. A voltage acts at once on everything charged. By \eqref{eq:mb:16}, an inside at $-150$ mV takes in positive ions 5.9 times faster than an uncharged membrane would, and negative ions 59 times slower. One pump that carries charge thus resets the rates of all the other crossings, within the short time of \eqref{eq:mb:15}. In this sense the membrane sets the rates of transport twice: once through its permeabilities, and again through its voltage.

## The price of a difference {#sec:mb:7}

Let a cell keep an uncharged substance at $c$, above its level $c_{0}$ in the bath. What leaks out and what growth dilutes must both be replaced, and each particle brought in costs at least $\ln(c/c_{0})$. The least power, per unit volume, is

\begin{equation}\label{eq:mb:19}
\dot w = \big[\,Ps\,(c - c_0) + \lambda\,c\,\big]\,\ln\frac{c}{c_0}
\end{equation}

The two terms differ in kind. The first is dissipated, and is paid for as long as the difference is kept. The second is stored, and leaves as part of the next cell. Their ratio is $(Ps/\lambda)(1 - c_{0}/c)$. **Leaks are dear to a slow cell and cheap to a fast one.** At rest only the leak remains, and it alone sets the cost of staying as one is.

For a substance kept below the bath level, growth does part of the work. No pump is needed at all to keep it at the level given by \eqref{eq:mb:8}. A machine is needed to go lower, or to hold any difference at rest. Chapter \ref{ch:ma} takes up such machines and what it costs to keep them.

## What the membrane answers {#sec:mb:8}

| Question | Answer in this chapter |
| --- | --- |
| What grows? | Volume and surface together. New volume dilutes everything, \eqref{eq:mb:8} |
| What dissipates? | The leaks, in proportion to $P$, \eqref{eq:mb:19} |
| What decays? | Every difference across the membrane, at the rate $Ps + \lambda$, \eqref{eq:mb:11} |
| What crosses? | Food in, waste out, and water always. The voltage weights every charged crossing, \eqref{eq:mb:16} |
| What could kill it? | Too little selectivity, \eqref{eq:mb:6}. For a bare cell, ceasing to grow, \eqref{eq:mb:10} |
| What is inherited? | Half the membrane at each division, with its permeabilities, its voltage and the way its machines face |

: The questions, put to the membrane. {#tbl:answers-mb}

## Magnitudes {#sec:mb:9}

The natural unit of permeability is $\lambda/s$. Substances that cross faster than this are set by the bath, and those that cross more slowly are set by growth. For a sphere of radius 0.5 µm dividing once an hour, $\lambda/s = 3 \times 10^{-9}$ cm/s.

| Substance, bare lipid membrane | $P$ (cm/s) | $Ps/\lambda$ |
| --- | --- | --- |
| Water | $1.6 \times 10^{-2}$ | $5 \times 10^{6}$ |
| Glycerol | $2 \times 10^{-6}$ to $2 \times 10^{-5}$ | $7 \times 10^{2}$ to $7 \times 10^{3}$ |
| Glycine, serine, lysine | about $10^{-11}$ | $3 \times 10^{-3}$ |
| Sodium, potassium | $10^{-12}$ to $10^{-13}$ | $3 \times 10^{-4}$ or less |

: Permeability of bare lipid membranes, in absolute units and against the growth rate. {#tbl:permeabilities}

Water is always at equilibrium, and a bare membrane is, on the scale of a generation, nearly closed to ions. The leaks of real cells are mostly through their own proteins.

Suppose the contents are 200 times as concentrated as the food. By \eqref{eq:mb:7}, food must cross at $6 \times 10^{-7}$ cm/s or faster to support a division each hour. Glycerol does so unaided. Amino acids fall short by a factor of about $10^{5}$, and a cell that lives on them at this speed must provide the crossing itself.

A voltage of 100 mV takes about 6,000 charges per square micrometre. That is 20,000 for the whole sphere, which holds $6 \times 10^{7}$ ions at 0.2 M.

## Problems {.unnumbered}

1. **Waste.** Each unit of food used yields one unit of waste, which leaves with permeability $P_{w}$ into a bath that has none. Find the level of waste inside a growing cell. Show that if the reaction stops when waste reaches the level $c_{w}$, there is a largest rate of burning per unit volume, and that a smaller cell can burn faster.
2. **A brake outside.** Add to the bath of equation \eqref{eq:mb:9} a solute at concentration $b$ that can’t cross. Show that $X$ now tends to $b$ as growth stops, and that the cell survives if its membrane has room for the last swelling. Why can the same solute kill a cell with too few contents?
3. **Tide.** The bath alternates quickly between $c_{h}$ for a fraction $f$ of the time and zero for the rest. The substance crosses $n$ at a time, so that $g$ is proportional to $c^{n}$. Show that the inside settles at $c_{h}f^{1/n}$. By what factor does it exceed the mean of the bath, and what is the free energy stored per particle relative to that mean?
4. **Many small pumps.** Pumps are inserted facing in or out at random, $N$ in all. How does the net flow of a typical cell grow with $N$? What does this say about the need to control the direction of insertion?
5. **Curvature.** The two faces of a membrane of thickness $d$, wrapped on a sphere of radius $R$, are not quite alike. Estimate the size of $\mathcal{L}_{12}$ in \eqref{eq:mb:4} relative to $\mathcal{L}_{11}$ and $\mathcal{L}_{22}$ for a fuelled but otherwise symmetric membrane. For which cells might it matter?

## Notes {.unnumbered}

The bath is held and dilute, the inside is stirred, $s$ is constant, and water crosses freely. The membrane bears no tension until it is full. Diffusion up to the membrane, and the balance of charge and acid inside, belong to Chapter \ref{ch:fl}. The effect of single charges on the voltage of very small cells is treated in Chapter \ref{ch:tt}.

- Equation \eqref{eq:mb:1}, Donnan’s equilibrium and Goldman’s formula are standard. The uniform field in \eqref{eq:mb:16} is an assumption. The ratio of inward to outward flow, and the zero of the flow, do not depend on it.
- That a reaction can drive a flow only through an asymmetric structure was shown with a synthetic membrane by [Blumenthal, Caplan and Kedem](https://pmc.ncbi.nlm.nih.gov/articles/PMC1368190).
- That a cell without pumps swells without limit is the starting point of the pump and leak theory of Tosteson and Hoffman, reviewed by [Kay and Blaustein](https://pmc.ncbi.nlm.nih.gov/articles/PMC6445581). Theories of cell size usually take growth to be slow compared with the crossing of ions, as do [Rollin and co-workers](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10266764/). Equations \eqref{eq:mb:9} and \eqref{eq:mb:10} keep the term they leave out.
- [Adar](https://arxiv.org/html/2411.01536v2) treats the several time scales of ions and volume in cells with pumps.
- Transport driven by a fluctuating voltage has been seen in the [sodium pump of red cells](https://pmc.ncbi.nlm.nih.gov/articles/PMC1184448). There the machine has two different faces. In Section \ref{sec:mb:5} it need not.
- Permeabilities are from [Frallicciardi and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC8956743) for water and glycerol (their table and their figure differ tenfold for glycerol, hence the range), and from [Chakrabarti and Deamer](https://data.zhenzhi.com/details/1/999320097) for amino acids and ions. The ratio of 200 is an assumed round number.
- Conditions \eqref{eq:mb:6}, \eqref{eq:mb:9}, \eqref{eq:mb:10} and \eqref{eq:mb:14} were not found in this form in a short search. No claim of priority is made.
- The two symmetries were tested on 2,000 random six-state carriers, \eqref{eq:mb:6} on 3,000 random cells, and \eqref{eq:mb:9}, \eqref{eq:mb:10}, \eqref{eq:mb:12}, \eqref{eq:mb:14} and \eqref{eq:mb:15} by direct integration. Figure \ref{fig:membrane-means} is computed. The curves for charged contents assume a salt whose two ions cross equally fast.

## Solutions {.unnumbered}

**1. Waste.** Let food be burned at the rate $r$ per unit volume. The waste is made at the same rate, leaves through the membrane, and is diluted by growth. In steady growth its level $c$ satisfies $r = P_{w}\,s c + \lambda c$, so

\begin{equation*}
c = \frac{r}{\lambda + P_w s}
\end{equation*}

The reaction stops at $c = c_{w}$, and therefore

\begin{equation*}
r \;<\; c_w\,(\lambda + P_w s) = c_w\Big(\lambda + \frac{3P_w}{R}\Big)
\end{equation*}

with the last form for a sphere. The smaller the cell, the more surface it has for each unit of volume, and the faster it can burn. Growth helps as well, because new volume makes room for waste. At rest this help is gone, and only the membrane can remove waste.

**2. A brake outside.** Water now balances when $X + c = c_{0} + b$, and $c$ is still given by \eqref{eq:mb:8}. Hence

\begin{equation*}
X = b + c_0\,\frac{\lambda}{\lambda + Ps}
\end{equation*}

which tends to $b$ as $\lambda$ goes to zero. If the cell holds a fixed number $N$ of particles that can’t cross, its volume tends to $N/b$ and stays there, whereas without the solute it grew without limit. The cell survives if its membrane can enclose this volume. When growth stops, the volume increases by the factor

\begin{equation*}
1 + \frac{c_0}{b}\,\frac{\lambda}{\lambda+Ps}
\end{equation*}

which must be less than $\xi$. A cell with spare surface needs only enough $b$. A newborn sphere, with $\xi = 1$, has no room for even this last swelling.

The same solute sets the least concentration of contents at which a cell can hold its water. If $N$ is small, the volume $N/b$ is small. Water leaves until the contents are as concentrated as the solute outside. The cell shrinks to a fraction of its size, its membrane folds, and its parts are packed too closely to work. The brake that saves a full cell dries out an empty one.

**3. Tide.** Here $g(c_{0})$ is proportional to $c_{h}^{n}$ for a fraction $f$ of the time and is zero for the rest. Equation \eqref{eq:mb:14} gives $c^{n} = f c_{h}^{n}$, so $c = c_{h}\,f^{1/n}$. The mean of the bath is $f c_{h}$, and the inside exceeds it by the factor

\begin{equation*}
\frac{c}{f\,c_h} = f^{-(1-1/n)}
\end{equation*}

The free energy stored per particle, relative to a bath held at the mean, is the logarithm of this, $(1 - 1/n)\,\ln(1/f)$. For $n = 1$ it is zero. For pairs, $n = 2$, and a tide that is high for a tenth of the time, the factor is 3.2 and the free energy $1.15\,kT$. As $n$ grows the inside approaches $c_{h}$, the highest level the bath reaches, and never passes it.

**4. Many small pumps.** Let each pump move $j$ ions per unit time, inwards or outwards with equal chance. The net flow is the sum of $N$ terms $\pm j$. Its mean over many cells is zero, and its typical size is

\begin{equation*}
\sqrt{\langle J^2\rangle} = j\,\sqrt N
\end{equation*}

The fuel burned is proportional to $N$. So the useful share of the work falls as $1/\sqrt{N}$: with $10^{4}$ pumps it is 1%. Half the cells, moreover, pump the wrong way, and the direction is not fixed by anything that is inherited except the pumps themselves.

To obtain a flow $J$, a cell with controlled insertion needs $J/j$ pumps, and one with random insertion about $(J/j)^{2}$. For a few pumps the difference is small. The need to control direction therefore comes with size and speed, and a small early cell could have done without. The cells that happened to pump the right way would have been the ones to grow.

**5. Curvature.** When $R$ is infinite the two faces are alike, and $\mathcal{L}_{12}$ is zero by reflection. Turning the membrane inside out changes $R$ to $-R$ and changes the sign of $\mathcal{L}_{12}$. So the leading term is odd in $1/R$, and the only length to compare $R$ with is the thickness $d$. Dimensions then suggest

\begin{equation*}
\mathcal L_{12} \;\sim\; \frac{d}{R}\,\sqrt{\mathcal L_{11}\,\mathcal L_{22}}
\end{equation*}

up to a numerical factor. The square root is the natural unit, since the second law requires $\mathcal{L}_{12}^{2} \le \mathcal{L}_{11}\mathcal{L}_{22}$. With $d = 4$ nm the ratio $d/R$ is 0.8% for $R = 0.5$ µm and 20% for $R = 20$ nm. Curvature alone is of no use to a bacterium. It might matter for vesicles some tens of nanometres across, whose membrane is lopsided simply because it is closed.
