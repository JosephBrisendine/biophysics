# The control of growth {#ch:cg}

Which step in a cell sets how fast it grows? Metabolic control theory answers for a pathway at rest and for small changes: every step has a share of the control, and the shares add up to one. This chapter derives the same rule for a growing cell, where it follows from the choice of the unit of time. **The control of a step is the number of times it occurs in the ancestry of living cells, less the number of times it would occur there by chance.** That statement leads to laws for changes of any size.

## The sum rule is a change of clock {#sec:cg:1}

Cells in a held, dilute bath act independently, so the mean number $n_{i}$ of cells in internal state $i$ obeys a linear equation, and in steady growth

\begin{equation}\label{eq:cg:1}
L\,n = \lambda\,n, \qquad v\,L = \lambda\,v, \qquad v\cdot n = 1
\end{equation}

The left vector $v$ gives the prospects of a cell: the descendants it leaves in the long run, relative to the average cell. Take $n$ to sum to one.

Let the elementary events in and around a cell be of kinds $r$, each with one rate constant $k_{r}$. An event takes away a cell in one state and yields cells in others: one after a reaction, two after a division, none after a death. So

\begin{equation}\label{eq:cg:2}
L = \sum_r k_r\,(B_r - D_r)
\end{equation}

where $B_{r}$ holds the yields and the diagonal matrix $D_{r}$ holds how readily each state undergoes the event. Now make every rate $s$ times faster. Nothing has happened except that the clock runs differently:

\begin{equation}\label{eq:cg:3}
\lambda(s\,k) = s\,\lambda(k)
\end{equation}

Define the control of step $r$ as the change in growth rate per relative change in its rate constant. Because $n$ and $v$ are eigenvectors, their own changes cancel to first order, and

\begin{equation}\label{eq:cg:4}
c_r \equiv \frac{\partial\lambda}{\partial\ln k_r} = k_r\,v\,(B_r - D_r)\,n
\end{equation}

Differentiating \eqref{eq:cg:3} with respect to $s$ gives

\begin{equation}\label{eq:cg:5}
\sum_r c_r = \lambda
\end{equation}

The shares $C_{r} = c_{r}/\lambda$ add up to one. The sum runs over everything that has a rate, decay and death included. Losses have negative shares, so the shares of the productive steps add up to more than one. No assumption was made about noise, about the kinetics inside the cell, or about which part does what.

At $\lambda = 0$ the controls add up to zero. **A cell that stands still is controlled as much by its losses as by its making.** The shares themselves diverge there, since a cell close to rest responds to a small change by a large factor. The controls $c_{r}$ stay finite and are the better quantities.

## Control is surplus in the ancestry {#sec:cg:2}

Pick a living cell and trace its line of descent far back. An ancestor is found in state $i$ with probability $a_{i} = v_{i}n_{i}$. Two rates can be read off along the line. $J_{r}$ is how often events of kind $r$ occur in it. $k_{r}T_{r}$ is how often they would occur by chance, given only the states the ancestors pass through:

\begin{equation}\label{eq:cg:6}
J_r = k_r\,v\,B_r\,n, \qquad T_r = v\,D_r\,n, \qquad c_r = J_r - k_r T_r
\end{equation}

The two differ because the ancestors of living cells are not typical cells. They are the ones whose lines survived. A step that matters to survival is overrepresented in their past, and the excess is its control.

Death is the clearest case. No ancestor of a living cell ever died, so $J = 0$, and the control of death is minus the rate at which ancestors were exposed to it.

## The classical theorems as limits {#sec:cg:3}

Let the cell be large, so that chance can be ignored. Its state is a list $z$ of amounts, volume included among the things the amounts determine. Step $r$ runs at the rate $f_{r}(z)$ and changes the contents by the column $S_{r}$. Doubling a cell doubles all its rates, so $f$ is of degree one in $z$. Steady growth and control become

\begin{equation}\label{eq:cg:7}
\lambda\,z = \sum_r S_r f_r(z), \qquad c_r = (\nabla V\cdot S_r)\,f_r, \qquad \nabla V\cdot z = 1
\end{equation}

Here $V(z)$ is the prospects of a cell with contents $z$, and its gradient $\nabla V$ is the worth of one more molecule of each kind. A step has control in proportion to the worth of what it makes, less the worth of what it uses.

Let $\varepsilon^{r}_{i} = \partial\ln f_{r}/\partial\ln z_{i}$ be the elasticity of step $r$ towards substance $i$. Since $\nabla V$ is a left eigenvector of the linearised motion,

\begin{equation}\label{eq:cg:8}
\sum_r C_r\,\varepsilon^r_i = z_i\,\frac{\partial V}{\partial z_i}
\end{equation}

**The right side is the fraction of the cell’s worth held in substance $i$.** In the classical connectivity theorem it is zero. The difference is dilution: a growing cell must keep filling its pools. These fractions add up to one over all substances, which is the sum rule again, because the elasticities of a rate of degree one add up to one.

For a pool through which the flow passes once, the fraction is of the order of the growth during the time a molecule stays in it, $\lambda\tau$. The classical theorem therefore holds for pools that turn over many times in a generation. It fails for substances that stay in the cell for a generation, such as most proteins.

The classical flux theorems are the limit of slow growth. Hold the enzymes of a pathway fixed, and let each molecule of product add a small amount $\eta$ of new cell. Then

\begin{equation}\label{eq:cg:9}
\lambda = \eta\,j + O(\eta^2)
\end{equation}

where $j$ is the flux. The shares of control of growth become those of the flux, they add up to one, and \eqref{eq:cg:8} becomes zero for every pool. This holds for a single fluctuating enzyme molecule as well as for a large pathway.

## Changes of any size {#sec:cg:4}

Equation \eqref{eq:cg:4} is a derivative. Let the change now be as large as we please, from $L$ to $L'$, and let primes mark the new steady state. Multiply $L'n' = \lambda'n'$ from the left by the old $v$. Without approximation,

\begin{equation}\label{eq:cg:10}
\lambda' - \lambda = \frac{v\,(L'-L)\,n'}{v\cdot n'}
\end{equation}

**The effect of a large change is the change in the rates, valued by the prospects of the old cell, in the population of the new one.** Control theory is the case $n' \approx n$. The contributions of the several steps still add up exactly.

The right side is an average, over states, of the gain $g_{i} = [v(L'-L)]_{i}/v_{i}$. Whatever the new population is, $\lambda'$ lies between $\lambda + \min g$ and $\lambda + \max g$, and both are known before the change.

For a large cell the same law reads

\begin{equation}\label{eq:cg:11}
\lambda' - \lambda = \sum_r \big[f'_r(z') - f_r(z')\big]\; S_r\cdot\nabla\ln V(z')
\end{equation}

Here $V$ is needed at the new composition $z'$, away from the old steady state. It can be measured there without making the change: bring an old cell to that composition and count the descendants it leaves. The law is silent if $V(z') = 0$, that is, if the old cell could not live from the new composition.

## The least effect of a large change {#sec:cg:5}

Equation \eqref{eq:cg:10} needs the new population. A bound needs only the old ancestry. Let $h_{i} = n'_{i}/n_{i}$, and let $F$ be the flow $v_{j}L_{ji}n_{i}$ of ancestors from state $i$ to state $j$. The new steady state satisfies

\begin{equation*}
\lambda' = \sum_{i\to j} F_{ji}\,\frac{k'}{k}\,\frac{h_i}{h_j} \;-\; \sum_r k'_r T_r
\end{equation*}

with the sum taken over the separate events. An arithmetic mean is never less than a geometric one. In the geometric mean the factors $h$ cancel, because ancestors enter each state as often as they leave it. With $J$ the sum of the $J_{r}$,

\begin{equation}\label{eq:cg:12}
\lambda' \;\ge\; J\,\prod_r\Big(\frac{k'_r}{k_r}\Big)^{J_r/J} \;-\; \sum_r k'_r\,T_r
\end{equation}

This holds for any change of any number of rates. It is exact when all rates change together, and when only a uniform death rate changes. For small changes it gives back \eqref{eq:cg:6}.

Figure \ref{fig:large-change} shows it for one step of a small cell with invented rates.

![The growth rate of a small cell when only its rate of dividing is changed. All three curves touch at the original cell. The control coefficient misses that dividing too readily slows growth. The bound uses only the ancestry of the original cell. This cell has about 29 events per generation.](figures/large-change.pdf){#fig:large-change}

One may go further. Let $N_{r}$ count the events of kind $r$ along an old line of descent during a time $t$, and let $A_{r}$ be the chance number of them for unit rate constant. Then

\begin{equation}\label{eq:cg:13}
\lambda' - \lambda = \lim_{t\to\infty}\frac{1}{t}\,\ln\Big\langle \prod_r \Big(\frac{k'_r}{k_r}\Big)^{N_r} e^{-(k'_r-k_r)A_r} \Big\rangle
\end{equation}

The average is over the ancestry of the unchanged cell. **The response to every large change is already written in the histories of the cell before the change.** This is the counterpart of finding a free energy difference by averaging over one of the two states, and it has the same weakness: for a large change the average is ruled by rare histories.

## Where locality returns {#sec:cg:6}

Three things may be meant by calling control theory local.

| Meaning | What becomes of it |
| --- | --- |
| Changes are small | Not needed. \eqref{eq:cg:10} to \eqref{eq:cg:13} hold for any size |
| A part acts only on its own step, in proportion to its amount | Not needed. \eqref{eq:cg:10} holds for any $L'$, and \eqref{eq:cg:12} with the ratio $L'_{ji}/L_{ji}$ for each event |
| Contents are well mixed | Not needed in \eqref{eq:cg:1} to \eqref{eq:cg:6}, if positions are counted in the state |

: Three meanings of locality. {#tbl:locality}

What can’t be escaped is information. A derivative needs the old steady state alone. A large change also needs the new steady state, as in \eqref{eq:cg:10}, or the rare histories of the old one, as in \eqref{eq:cg:13}. The bound \eqref{eq:cg:12} needs neither, and is correspondingly weak.

Its weakness can be stated. If step $r$ occurs $N$ times in the ancestry per generation and its rate changes by the small fraction $\delta$, the bound falls below the estimate from \eqref{eq:cg:4} by up to about $J_{r}\delta^{2}/2$. That is small compared with $\lambda$ only if

\begin{equation}\label{eq:cg:14}
\delta \;\ll\; \sqrt{\frac{2\ln 2}{N}}
\end{equation}

So the bound is informative for rare events, such as dividing, starting a round of copying or switching state. It is empty for a reaction that runs billions of times per generation. Such reactions must first be averaged out, which leaves an $L$ among slow states whose rates may depend on $k$ in any way. The bound then applies to those rates.

The assumption that remains throughout is that the bath is held and the cells do not affect one another. When they do, $L$ depends on $n$, and a change in one cell’s rates alters the bath of the others.

## Magnitudes {#sec:cg:7}

| Quantity, *E. coli* | Size |
| --- | --- |
| ATP used to make a cell | about $10^{10}$ |
| Change in ATP turnover for which \eqref{eq:cg:12} is useful | below about $10^{-5}$ |
| Time for the ATP pool to turn over | about 0.3 s |
| Departure from classical connectivity for ATP, $\lambda\tau$, at one division per hour | about $6 \times 10^{-5}$ |

: Magnitudes for the control of growth. {#tbl:magnitudes-cg}

For energy carriers the classical theorem is excellent. For the proteins taken together its corrections are of order one.

## Problems {.unnumbered}

1. **Two parts that make each other.** Part 1 makes part 2 at rate $a$, and part 2 makes part 1 at rate $b$, without loss. Count each event as adding the new part and taking nothing away. Show that $\lambda = \sqrt{ab}$, that each step has half the control, and that \eqref{eq:cg:12} is an equality for every change.
2. **A step to remove.** Show from \eqref{eq:cg:12} that abolishing a step that never occurs in the ancestry can’t slow growth. Why does the bound say nothing useful about abolishing one that does occur?
3. **Le Chatelier.** Write \eqref{eq:cg:12} in its simpler form $\lambda' - \lambda \ge \Sigma[J_{r}\,\ln(k'_{r}/k_{r}) - (k'_{r} - k_{r})T_{r}]$, and again with the two cells exchanged. Add them. What does the result say about how $J$ and $T$ must respond when one rate is raised?
4. **Resting cells.** A cell at $\lambda = 0$ has one productive step and one loss. Show that a 1% gain in the first is cancelled by a 1% rise in the second, whatever the cell’s inner workings.

## Notes {.unnumbered}

The chapter assumes a held, dilute bath, independent cells, and a single state of steady growth.

- The summation and connectivity theorems are due to Kacser and Burns and to Heinrich and Rapoport. [Liu](https://ar5iv.labs.arxiv.org/html/2501.12519) gives short proofs. That the sum rule expresses a change of time scale is well known.
- The spatial theory of [Peletier, Westerhoff and Kholodenko](https://arxiv.org/html/math/0211111) obtains new sum rules by scaling diffusion and size, for small changes and without growth.
- [Small and Kacser](https://scilit.com/publications/85e16420ae1f2a49b8483eab09889b57) treated large changes for pathways with linear kinetics. [Bagheri-Chaichian and co-workers](https://arxiv.org/pdf/physics/0202026) stress that the sum rule fails for finite changes of single enzymes.
- For steady states without growth, [Bao and Liang](https://arxiv.org/html/2412.19602v5) have exact identities and bounds for perturbations of any strength.
- [Sughiyama and co-workers](https://arxiv.org/pdf/1806.00213) express the small-change response of a growing population through its ancestry, together with the variational principle and the reweighting of histories from which \eqref{eq:cg:12} and \eqref{eq:cg:13} follow. Equation \eqref{eq:cg:4} is standard in the theory of populations.
- [Dourado and Lercher](https://pmc.ncbi.nlm.nih.gov/articles/PMC7060212) include the dilution of metabolites in the economics of balanced growth. They study cells whose composition is optimal, which is not assumed here.
- Equation \eqref{eq:cg:8} with its right side read as worth, and the bound \eqref{eq:cg:12} in this form, were not found in a short search. No claim of priority is made.
- The ATP figures are from [BioNumbers](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=100178) and [Deng and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC8130387). Published values for the ATP used to make a cell run from 0.6 to $5.5 \times 10^{10}$. The two sizes derived from them are estimates.
- Equations \eqref{eq:cg:4} to \eqref{eq:cg:6}, \eqref{eq:cg:10} and \eqref{eq:cg:12} were tested on a small cell with chance and division, \eqref{eq:cg:12} with 10,000 random changes of up to tenfold in every rate. Equations \eqref{eq:cg:7}, \eqref{eq:cg:8} and \eqref{eq:cg:11} were tested on a large cell with saturating kinetics, \eqref{eq:cg:9} on a single enzyme, and \eqref{eq:cg:13} on 200,000 simulated ancestries.

## Solutions {.unnumbered}

**1. Two parts that make each other.** The numbers obey $dn_{1}/dt = bn_{2}$ and $dn_{2}/dt = an_{1}$, so

\begin{equation*}
L = \begin{pmatrix} 0 & b \\ a & 0 \end{pmatrix}, \qquad \lambda = \sqrt{ab}, \qquad n \propto (\sqrt b, \sqrt a), \qquad v \propto (\sqrt a, \sqrt b)
\end{equation*}

Since $\ln \lambda = \tfrac12\,\ln a + \tfrac12\,\ln b$, each step has the share $\tfrac12$ of the control.

The part that does the making is not used up, so count each event as adding one new part and taking nothing away. Then $T = 0$ for both steps, and by \eqref{eq:cg:6} $J_{1} = J_{2} = \lambda/2$, with sum $J = \lambda$. The bound \eqref{eq:cg:12} reads

\begin{equation*}
\lambda' \;\ge\; \lambda\,\Big(\frac{a'}{a}\Big)^{1/2}\Big(\frac{b'}{b}\Big)^{1/2} = \sqrt{a'b'}
\end{equation*}

and the right side is the exact $\lambda'$. Along any line of descent the two steps alternate strictly, whatever the rates, so the ancestry of the old system is also that of the new.

One may also count the maker as taken away and returned. This adds the same amount to $J$ and to $kT$ for each step. The controls don’t change, but the bound is then weaker. It is best to count as few events as possible.

**2. A step to remove.** Let step $r$ be abolished, $k'_{r} = 0$, with the other rates unchanged. If $J_{r} = 0$, its factor in the product has the exponent zero and equals one. The product is then one, and

\begin{equation*}
\lambda' \;\ge\; J - \sum_{q\neq r} k_q T_q = \lambda + k_r T_r \;\ge\; \lambda
\end{equation*}

using $\lambda = J - \Sigma kT$. Growth can’t slow, and it speeds up by at least the exposure of the ancestors to the step. Death is the obvious example.

If $J_{r} > 0$ the product contains the factor 0 raised to a positive power, and is zero. The bound says only that $\lambda'$ is not less than a certain negative number. The reason is that every long ancestral history of the old cell contains the step. None of them could occur in the new cell, so the old ancestry holds no record of how the new cell would live. It may do well by a route the old one hardly ever used.

**3. Le Chatelier.** Since $e^{y} \ge 1 + y$, the first term of \eqref{eq:cg:12} is at least $J + \Sigma J_{r}\,\ln(k'_{r}/k_{r})$. With $\lambda = J - \Sigma k_{r}T_{r}$ this gives the simpler form. Exchange the two cells, so that $J'$ and $T'$ belong to the ancestry of the changed one:

\begin{equation*}
\lambda - \lambda' \;\ge\; \sum_r \Big[ -J'_r \ln\frac{k'_r}{k_r} + (k'_r - k_r)\,T'_r \Big]
\end{equation*}

The sum of the two inequalities is

\begin{equation*}
\sum_r \Big[ (J'_r - J_r)\ln\frac{k'_r}{k_r} - (k'_r - k_r)(T'_r - T_r) \Big] \;\ge\; 0
\end{equation*}

Let a single rate be raised, and let $\bar{k} = (k' - k)/\ln(k'/k)$, a mean that lies between $k$ and $k'$. Then

\begin{equation*}
J' - J \;\ge\; \bar k\,(T' - T)
\end{equation*}

The number of times the step occurs, less $\bar{k}$ times the exposure to it, can’t fall. If the ancestors of the new cell are more exposed to the step, it must also occur more often in their past. If it occurs less often, they must have been less exposed to it. **When a step is made faster, the surviving lines come to use it more or to avoid it.** For a rate of death, $J = J' = 0$, and the result is that ancestors avoid the states in which death has become more likely.

**4. Resting cells.** By \eqref{eq:cg:5} the two controls add up to $\lambda$, which is zero, so $c_{2} = -c_{1}$. A change of 1% in both rates changes the growth rate by $0.01(c_{1} + c_{2}) = 0$.

The result is in fact exact and holds for any equal change. If these two steps are the only ones with a rate, raising both by the factor $s$ only runs the clock faster. By \eqref{eq:cg:3} the new growth rate is $s$ times zero. Nothing was assumed about the inside of the cell.
