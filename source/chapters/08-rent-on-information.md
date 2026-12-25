# The rent on information {#ch:ri}

Copying errors change what a line of cells knows. Selection restores it, by growth. **The information a surviving line must be given to stay as it is, per unit time, is exactly the growth rate it gives up.** This chapter calls that quantity the rent. It finds what bounds it, when a part is worth its rent, what remains to pay for a new one, and how long a sequence the rent allows.

Information is in nats and free energy in units of $kT$, as in Chapter \ref{ch:he}.

## A line that nothing selects {#sec:ri:1}

Let a cell of kind $s$ multiply at the rate $g_{s}$, counting every birth, right or wrong, less deaths. By errors of copying it yields cells of kind $t$ at the rate $k_{ts}$. Cells are independent, in a large bath. The number $n_{s}$ of kind $s$ then obeys

\begin{equation}\label{eq:ri:1}
\frac{dn_s}{dt} = g_s n_s + \sum_{t\neq s}\big(k_{st}\,n_t - k_{ts}\,n_s\big)
\end{equation}

The errors alone, with every $g$ equal, would carry a line at random from kind to kind. Call this the free line. Give each history $\gamma$, the sequence of kinds a line passes through, the probability $p_{0}[\gamma]$ it would have in the free line. Selection changes only the number of cells that share the history:

\begin{equation}\label{eq:ri:2}
N[\gamma] = N_0\,p_0[\gamma]\,\exp\!\int_0^T g\,dt
\end{equation}

Now take all the cells alive at time $T$, trace each back to its ancestor at time 0 (Figure \ref{fig:two-readings}), and let $p[\gamma]$ be the share with history $\gamma$. Dividing \eqref{eq:ri:2} by the total number $N_{T}$ gives

\begin{equation}\label{eq:ri:3}
\ln\frac{p[\gamma]}{p_0[\gamma]} = \int_0^T g\,dt \;-\; \ln\frac{N_T}{N_0}
\end{equation}

![A family of cells that divide and die at random, simulated. Every branching is a division, and a dot marks a death. Read from left to right, most lines are lost. Read from right to left, only the lines in red are met.](figures/two-readings.pdf){#fig:two-readings}

Average this over the surviving lines. The left side becomes a relative entropy, the information that separates the lines that lasted from lines that nothing selects.

## The rent {#sec:ri:2}

In steady growth each term of \eqref{eq:ri:3} is proportional to time. Let $a_{s}$ be the fraction of time that surviving lines spent as kind $s$ (the $v_{s}n_{s}$ of Chapter \ref{ch:cg}), and let $\rho$ be the relative entropy per unit time. Then

\begin{equation}\label{eq:ri:4}
\lambda = \langle g\rangle_a - \rho, \qquad \rho = \lim_{T\to\infty}\frac{1}{T}\,D\big(p\,\|\,p_0\big)\;\ge\;0
\end{equation}

The ancestors multiplied at the mean rate $\langle g\rangle_{a}$. The population grows only at $\lambda$. **The difference is the rent $\rho$, and one nat of information costs one nat of growth.** No exchange rate is needed between the two, because both count cells.

The surviving lines also make the best of the bargain. For any other way of moving among the kinds, with occupation $b$ and information rate $\rho[b]$,

\begin{equation}\label{eq:ri:5}
\lambda = \max_b\,\big(\langle g\rangle_b - \rho[b]\big)
\end{equation}

Growth is a compromise between living as the best kinds and paying to stay there.

When the errors obey detailed balance, $q_{s}k_{ts} = q_{t}k_{st}$, the rent has a closed form:

\begin{equation}\label{eq:ri:6}
\rho = \tfrac12\sum_{s\neq t}\Big(\sqrt{a_s\,k_{ts}}-\sqrt{a_t\,k_{st}}\Big)^2
\end{equation}

With $\theta = \sqrt{a}$ and errors that act as unbiased diffusion with coefficient $D_{k}$, this is $D_{k}\int(\nabla\theta)^{2}$, and \eqref{eq:ri:5} is the variational principle for the ground state of a quantum particle in the potential $-g$. **The rent is the zero-point energy of a lineage.** A particle can’t be confined without kinetic energy, and a line can’t be confined to a few kinds without rent.

## Three bounds {#sec:ri:3}

Let $u$ be the total error rate of the best kind and $g_{\mathrm{max}}$ its rate of multiplying. Three choices of $b$ in \eqref{eq:ri:5} are enough.

*Stay at the best kind.* A line that never leaves it pays $u$, so $\lambda \ge g_{\mathrm{max}} - u$. The shortfall from the best, $g_{\mathrm{max}} - \lambda$, is what population genetics calls the load. Since no ancestor does better than $g_{\mathrm{max}}$,

\begin{equation}\label{eq:ri:7}
0 \;\le\; \rho \;\le\; g_{\max}-\lambda \;\le\; u
\end{equation}

A line never pays more than its error rate. The three are equal when every error is fatal. The rent is less when a damaged copy can still leave descendants.

*Pay nothing.* A free line occupies the kinds in proportions $q$ and has no rent, so $\lambda \ge \langle g\rangle_{q}$. Hence

\begin{equation}\label{eq:ri:8}
\rho \;\le\; \langle g\rangle_a - \langle g\rangle_q
\end{equation}

**Information is never held at a loss.** What it earns in growth is at least its rent. For weak selection it earns exactly twice its rent. As errors become more frequent the margin closes, and there the information is let go (Figure \ref{fig:rent-and-excess}, left). This is Eigen’s error threshold.

*Do without one part.* Let a part be written in $n$ letters, each miscopied at the rate $\varepsilon$, and let any error destroy it. Cells that have it multiply faster by $\Delta$. Lines that keep it grow at $\Delta - n\varepsilon$ relative to lines that have lost it. The part is kept if

\begin{equation}\label{eq:ri:9}
\Delta > n\,\varepsilon
\end{equation}

This is the housekeeping information of a part. Its size is set by the length of the instructions and the accuracy of copying. The benefit doesn’t enter: a part that is worth more is not dearer to keep.

## The excess {#sec:ri:4}

Let conditions change, so that $g$ depends on time. At each moment the cell has a steady growth rate $\lambda(t)$, with the rent already deducted. Growth that falls short of its integral is the excess:

\begin{equation}\label{eq:ri:10}
X = \int_0^T \lambda(t)\,dt \;-\; \ln\frac{N_T}{N_0}
\end{equation}

The rent is paid for as long as the information is held. The excess is paid for changing it. To bound $X$, let $p_{s}$ be the shares of the living population and measure its distance from the free line by

\begin{equation}\label{eq:ri:11}
I_2 = \ln\sum_s \frac{p_s^2}{q_s}
\end{equation}

This is an information, Rényi’s of order two. It is zero when $p = q$, and it is $\ln(1/q)$ for a population of a single kind.

Suppose again that the errors obey detailed balance. In the variables $\varphi_{s} = n_{s}/\sqrt{q_{s}}$, equation \eqref{eq:ri:1} reads $d\varphi/dt = A(t)\varphi$ with $A$ symmetric, and $\lambda(t)$ is the largest eigenvalue of $A$. The length of $\varphi$ can’t grow faster than that. The square of the length is $N^{2}\,\exp(I_{2})$, so

\begin{equation}\label{eq:ri:12}
X \;\ge\; \tfrac12\,\Delta I_2
\end{equation}

**No program of selection gains information for less than half a nat of growth per nat of $I_{2}$.** This is a Clausius inequality. It holds for any course of conditions and any starting population, and it becomes an equality when the change is slow. A slow cycle therefore costs nothing beyond rent.

Haste costs more. Switch selection on suddenly in a population that nothing has selected, and $X$ is the whole of $I_{2}$, twice the least (Figure \ref{fig:rent-and-excess}, right). For one good kind present at a small share $f$, with rare errors, the sudden price is

\begin{equation}\label{eq:ri:13}
X = \ln\frac1f
\end{equation}

This is Haldane’s cost of selection. It is the price of finding a part, paid once.

![One good kind among 1,024. Left: the growth that information earns, and its rent, as errors become more frequent. The two meet where the error rate equals the advantage, and beyond it the information is lost. Right: the excess when selection is brought on gradually, with errors at 0.3 of the advantage.](figures/rent-and-excess.pdf){#fig:rent-and-excess}

## The search potential {#sec:ri:5}

Rearrange \eqref{eq:ri:10} as an account of the number of cells:

\begin{equation}\label{eq:ri:14}
\ln N_T = \Phi - X, \qquad \Phi = \ln N_0 + \int_0^T\big(\langle g\rangle_a - \rho\big)\,dt
\end{equation}

Here $\langle g\rangle_{a}$ and $\rho$ take their steady values for the conditions at each moment. $\Phi$ is the search potential: the logarithm of the cells in hand, plus all the growth left over after rent. The chance that any line survives can’t exceed the expected number of survivors, so

\begin{equation}\label{eq:ri:15}
\Pr(\text{survival}) \;\le\; e^{\,\Phi - X}
\end{equation}

**A population can’t expect to find what costs more than its search potential.** A population whose steady growth rate is zero has only $\ln N_{0}$ to spend. By \eqref{eq:ri:12}, it can’t expect to raise $I_{2}$ by more than $2\,\ln N_{0}$.

Two zeros must be kept apart. When the rent takes all the growth, $\lambda = 0$, the potential stops rising, and the line can keep what it has but save nothing. When the rent takes all that the information earns, as in \eqref{eq:ri:8}, the information itself is lost, though the cells may go on growing without it.

## What the rent is not {#sec:ri:6}

*It is not a heat.* A nat of rent is a nat of growth, and must be made good with cells. Its price in free energy is therefore set by the free energy a cell takes to build, about $10^{12}\,kT$ for *E. coli*, and not by the $kT$ that a nat of erased memory must cost.

*It is not the information passed on at a division.* That quantity, $I(s;\,t)$, sets the least dissipation of heredity. Copy many kinds without error, and $I$ is large while the rent is zero. Copy one kind with fatal errors, and $I$ is zero while the rent is $u$. Neither bounds the other.

*It is not the information that errors erase from the living population.* Erasure counts the cells of today, many of which leave no lasting line. For one good kind whose copies are sometimes ruined, erasure grows with the length of the message. The rent does not: one ruined copy costs one copy, however much was written in it.

## The generation as a clock {#sec:ri:7}

Growing matter carries its own clock. Each turn runs from birth through growth and division to birth again, and food drives it one way round. Copying errors come once a turn, so the rent is most naturally counted per turn.

A family tree can be read in two directions. To read it down, start from a founder and follow either daughter with equal chance at each division. A line with $K$ divisions then has weight $2^{-K}$. To read it up, start from any living cell with equal chance, so that every line has weight $1/N$. For one founder and no deaths,

\begin{equation}\label{eq:ri:16}
\frac{p_{\text{up}}}{p_{\text{down}}} = \frac{2^K}{N} = e^{K\ln 2-\lambda T}
\end{equation}

Read down, the lists change by errors alone. Read up, they are those of the lines that lasted. Let $\langle\tau\rangle$ be the mean time between divisions, read up. The average of the logarithm of \eqref{eq:ri:16}, per generation, is $\ln 2 - \lambda\langle\tau\rangle$. With deaths allowed, the same quantity splits without remainder into three costs, none of them negative:

\begin{equation}\label{eq:ri:17}
\ln 2 - \lambda\langle\tau\rangle = r + r_\tau + r_d
\end{equation}

The first, $r$, is the information that separates the lists read up from the lists read down. It is the rent per generation. The second is the same quantity for the timing of divisions, since lines that happened to divide early are over-represented among the living. The third is the mean of −ln(chance of living to divide).

If every kind divides on a fixed schedule and none dies, the last two vanish, and

\begin{equation}\label{eq:ri:18}
r = \ln 2 - \lambda\langle\tau\rangle, \qquad \rho = \frac{r}{\langle\tau\rangle}
\end{equation}

**The rent is then the whole difference between reading a family tree up and reading it down.** In general it is the part of the difference that is written in the lists. Cells of a single kind that divide at irregular times show a difference and pay no rent.

Since no term in \eqref{eq:ri:17} is negative, a population that isn’t shrinking obeys

\begin{equation}\label{eq:ri:19}
r \;\le\; \ln 2
\end{equation}

**A cell that divides in two can pay at most one bit of rent per generation.** When errors are fatal this says that, on average, at least one of the two daughters must be sound.

The likeness to housekeeping heat can now be stated exactly. Housekeeping heat compares a history with its reverse in time. The rent compares a tree read up with the same tree read down. Both are charged at each turn of a cycle, and both vanish if nothing drives it. At equilibrium a division is undone as often as it is done, every newborn has the same prospects whatever its list, and nothing is selected.

The rent does not measure how hard the cycle is driven. One turn of *E. coli* dissipates about $10^{12}\,kT$ and can carry a rent of at most $\ln 2$. Cells of one kind, copied without error, dissipate as much and pay none. **The cycle makes rent possible. Errors and selection set its size.**

In the lists alone the cycle can’t be seen. If errors obey detailed balance, the sequence of lists along an ancestral line looks the same run backwards. The direction of time shows in the turning of the generations.

## The rent on a sequence {#sec:ri:8}

So far a list has been no more than the name of a kind. In fact it is written in polymers, each a sequence of letters, and polymers fall apart. A sequence that isn’t copied at least once a generation is soon not there at all. This is a second level, with a clock of its own: one turn runs from a copying to the next. Selection among sequences belongs to Part Two. But the same account of rent holds there, and there it sets a hard limit.

Let no sequence outlast a turn, and let each working one leave $M$ finished copies. Let $n_{*}$ of its letters be essential, so that the function is lost if any of them is wrong, and let each letter be miscopied with chance $\varepsilon$. A copy works with chance $(1 - \varepsilon)$ to the power $n_{*}$. The rent per turn is therefore

\begin{equation}\label{eq:ri:20}
r = n_*\ln\frac{1}{1-\varepsilon} \;\approx\; n_*\,\varepsilon
\end{equation}

It is the logarithm of a ratio of two counts, copies made to copies that work, and it grows in proportion to the length. The argument of Section \ref{sec:ri:7} holds with $M$ branches in place of two. If each cell keeps the same number of the sequence and turns and generations keep step, then

\begin{equation}\label{eq:ri:21}
r \;\le\; \ln M - \lambda\langle\tau\rangle
\end{equation}

The rent on a sequence can be paid in two ways: by the cells, which then grow more slowly, or by making more copies inside each cell. For cells to double every generation, each working sequence must leave $2e^{r}$ copies. If the copier can’t tell a working sequence from a ruined one, the ruined ones take their share of its work, and $M$ falls.

At best the cells only hold their number, $\lambda = 0$, and then

\begin{equation}\label{eq:ri:22}
n_* \;\le\; \frac{\ln M}{\varepsilon}
\end{equation}

This is Eigen’s limit on the length of a message. **The one bit of Section \ref{sec:ri:7} has become a length: with two copies a turn, no more than $0.7/\varepsilon$ essential letters can be kept.** More copies help little, because they enter as a logarithm. A thousand copies a turn allow only ten times the length that two do. Better copying helps in proportion (Figure \ref{fig:sequence-limit}).

What a sequence says doesn’t matter, only how much of it must be right. The essential letters, from an alphabet of $m$, hold $n_{*}\,\ln m$ nats. The ratio of the rent to the information it keeps is

\begin{equation}\label{eq:ri:23}
\frac{r}{n_*\ln m} \;\approx\; \frac{\varepsilon}{\ln m}
\end{equation}

per turn, whatever the length. The second law is almost indifferent to accuracy. The rent on a nat depends on little else.

*Tolerance.* Letters that may be anything cost nothing, and $n_{*}$ leaves them out. More generally, let many sequences of $n$ letters work equally well and all others fail. Let $\nu$ be the share of single changes that do no harm, averaged over the working sequences alive. For rare errors the loss per copy, and so the rent, is

\begin{equation}\label{eq:ri:24}
r \;\approx\; n\,\varepsilon\,(1-\nu)
\end{equation}

so $n(1 - \nu)$ takes the place of $n_{*}$ in \eqref{eq:ri:22}. Working sequences breed best where most of their neighbours also work, and the living gather there. They pay less than a working sequence chosen at random would.

Tolerance of a number of errors is worth less than it seems. Let a sequence of 100 letters work with any one of them wrong. A copy of the perfect sequence is ruined only if two errors fall together, which for small $\varepsilon$ is very rare. Yet the rent is $0.94\,n\varepsilon$, almost what it would be with no tolerance at all. In steady growth nineteen in twenty of the living already carry their one error, and for them almost any other is fatal. **The rent is charged to the line, not to the copy.**

![The most essential letters a sequence can keep, from \eqref{eq:ri:22}, when each working sequence leaves two copies a turn and when it leaves a thousand. The points take every letter to be essential.](figures/sequence-limit.pdf){#fig:sequence-limit}

## Magnitudes {#sec:ri:9}

Three sequences span the range: a small RNA that copies RNA, the genome of the measles virus, and that of *E. coli*. Suppose, to find the most the rent could be, that every letter is essential.

| Quantity | Copying RNA | Measles virus | *E. coli* |
| --- | --- | --- | --- |
| Letters | 45 | 15,900 | 4.6 million |
| Chance of a wrong letter | 0.059 | $4.4 \times 10^{-5}$ | $2.2 \times 10^{-10}$ |
| Greatest rent per turn, in nats | 2.7 | 0.70 | 0.001 |
| Copies made for each that works | 15 | 2.0 | 1.001 |
| Most essential letters with two copies a turn | 11 | 16,000 | $3 \times 10^{9}$ |

: The rent on three sequences. {#tbl:three-sequences}

The first has to pay for its poor copying in numbers. Each working RNA must leave 15 copies to hold its own, and 31 if the cells around it double in the same time. The virus is about as long as its accuracy would allow with two copies a turn. The bacterium could keep a message hundreds of times longer than its own. **For a cell of today the rent is slight. For a sequence copied as poorly as the RNA, it decides whether a function can be kept at all.** What lies between is accuracy, and the machinery of accuracy has itself to be written in a sequence that pays rent.

The same holds for a single part. An enzyme that makes a membrane lipid is written in about 1,000 letters. If all of them are essential, *E. coli* keeps it if it adds $2 \times 10^{-7}$ nats of growth per generation. In a population of fewer than some millions, chance hides so small a gain. With one error in a thousand letters, the enzyme would have to add a whole nat, more than a doubling cell has. With the accuracy of the copying RNA it would have to add 61.

The number of cells enters the potential only as a logarithm, and so counts for little. It is 21 nats for a culture of $10^{9}$ cells and 70 for all the bacteria and archaea on Earth. One particular sequence of 45 letters costs 62 nats to find in a single sudden step.

In free energy, the greatest rent of *E. coli* comes to about $10^{9}\,kT$ per generation, one thousandth of what the cell dissipates. The least price of copying its genome is $6 \times 10^{6}\,kT$.

## Problems {.unnumbered}

1. **A box.** Kinds lie along a line and errors act as diffusion with coefficient $D_{k}$. All kinds within a stretch of length $\ell$ multiply at the same rate, and all others die at once. Show that the rent is $\pi^{2}D_{k}/\ell^{2}$. Why does it fall as more kinds will do?
2. **Weak selection.** Let $g = g_{0} + \eta h$ with $\eta$ small. Show from \eqref{eq:ri:5} that the growth gained by selection is second order in $\eta$, and that the information earns twice its rent.
3. **Seasons in reverse.** A population that nothing has selected lives through a series of seasons. Show that, if errors obey detailed balance, it would have grown by exactly the same factor had the seasons come in the opposite order.
4. **Unfinished copies.** Half of all copies are never finished. Count them first as births of a dead kind, then as births that did not happen. Show that $\lambda$ is the same and that the rent differs by the rate at which they occur. What fixes the choice?
5. **Errors that circulate.** Three kinds in a ring turn into one another in one direction only. The best kind moves slowly around the ring. Show that the excess of a cycle needn’t vanish, and that it is negative when the best kind moves with the errors.
6. **The old sequence.** Let a working sequence survive a turn with chance $S$ and leave $C$ new copies, each of which works with chance $f$. When can it be kept in cells that only hold their number, and when in cells that double every turn? Why does an old sequence that never falls apart not remove the limit on length?
7. **One error allowed.** A sequence of $n$ letters from an alphabet of $m$ works if at most one letter is wrong. For small $\varepsilon$, find the rent and the share of the living that carry an error. Check the numbers given in Section \ref{sec:ri:8} for $n = 100$ and $m = 4$.

## Notes {.unnumbered}

The chapter assumes independent cells in a large bath, no exchange of genes between lines, and numbers large enough for means, except in \eqref{eq:ri:15}, which holds for any number. Equations \eqref{eq:ri:6} and \eqref{eq:ri:12} also need errors that obey detailed balance. Equation \eqref{eq:ri:9} neglects repair of a lost part.

- **The reference.** The rent is relative to the free line, so one must say which events belong to it (Problem \ref{prob:ri:4}). Given that, $\rho$ is unique, because it is a rate per unit time in a steady state. The excess is not unique in general, as for heat, where [several splits are in use](https://arxiv.org/pdf/2206.14599). Equation \eqref{eq:ri:10} is singled out because it needs only counts of cells and steady growth rates.
- **What is known.** Equations \eqref{eq:ri:4} to \eqref{eq:ri:6} are due to [Hermisson, Redner, Wagner and Baake](https://arxiv.org/pdf/cond-mat/0202432) and to [Baake and Georgii](https://arxiv.org/pdf/q-bio/0611018), who call $\rho$ the mutational loss. The link with quantum chains is [older](https://arxiv.org/abs/cond-mat/0008123). That the load of fatal errors equals their rate is the principle of Haldane and Muller.
- **Two readings of a tree.** Equation \eqref{eq:ri:16} and its average are due to [Genthon and Lacoste](https://pmc.ncbi.nlm.nih.gov/articles/PMC7367869), who treat neither errors nor deaths. The split \eqref{eq:ri:17} is the chain rule for relative entropy. Sections \ref{sec:ri:1} to \ref{sec:ri:6} count errors per unit time and Section \ref{sec:ri:7} counts them per generation. The two rents agree exactly for cells on a fixed schedule, and otherwise when errors are rare.
- **Sequences.** The limit \eqref{eq:ri:22} is [Eigen’s](https://doi.org/10.1007/BF00623322), with $M$ in the place of the advantage of the best sequence over the rest. That the loss depends on the share of harmless changes averaged over the living, and that the living gather where this share is high, is due to [van Nimwegen, Crutchfield and Huynen](https://pmc.ncbi.nlm.nih.gov/articles/PMC22276). A single strand is copied by way of its complement, so a sound copy of the same strand takes two turns and pays the rent of both.
- **Housekeeping and excess.** The split \eqref{eq:ri:10} and the inequality \eqref{eq:ri:12} were found by [Sughiyama and Kobayashi](https://ar5iv.arxiv.org/html/1509.06448) for populations that start in a steady state, with the state function written in terms of eigenvectors. The short proof given here, and the reading as half of $I_{2}$, were not seen in a brief search. No priority is claimed.
- **Information from selection.** [Kimura](https://www.cambridge.org/core/journals/genetics-research/article/natural-selection-as-the-process-of-accumulating-genetic-information-in-adaptive-evolution/0E0FA00558C5878B18C16800F58A24E5) read Haldane’s cost as information. [Hledik, Barton and Tkačik](https://pmc.ncbi.nlm.nih.gov/articles/PMC9457054) bound the gain in finite populations by a different cost, and find no general bound for maintenance. The fluctuation theorem of [Mustonen and Lässig](https://pmc.ncbi.nlm.nih.gov/articles/PMC2840135) concerns an ensemble of finite populations with chance, one level above this one.
- **Sources of numbers.** Errors in *E. coli* are from [Lee and others](https://pmc.ncbi.nlm.nih.gov/articles/PMC3478608) and those of the RNA from [Gianni and others](https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777), for the complementary strand. The figures for the measles virus, per copying of a strand, are from [this table](https://www.uv.es/rasanve2/Viral_mutation_rates_snr.htm). The number of cells on Earth and the dissipation of *E. coli* are those of Chapter \ref{ch:he}.
- **Origin of the term.** Information rent was introduced in [Making the origin of life a solvable problem](https://josephbrisendine.com/origin-of-life-solvable.html), where it stood for the load.
- **Tests.** Equations \eqref{eq:ri:4}, \eqref{eq:ri:6}, \eqref{eq:ri:7} and \eqref{eq:ri:8} were checked on 4,000 random sets of rates, \eqref{eq:ri:12} on 400 random courses of selection, and \eqref{eq:ri:4} also by tracing ancestors in a simulated population of 20,000 cells. Equations \eqref{eq:ri:17} to \eqref{eq:ri:19} were checked on 3,000 random cells and \eqref{eq:ri:17} in one simulated tree of 4.6 million cells. Equations \eqref{eq:ri:20}, \eqref{eq:ri:21} and \eqref{eq:ri:24} and the case of one allowed error were checked against exact copying matrices and by copying 20,000 strings letter by letter.

## Solutions {.unnumbered}

**1. A box.** Let $g$ be constant for $0 < x < \ell$. Outside, every line ends at once, so $\theta = 0$ at the two ends. By \eqref{eq:ri:5} the surviving lines make $\langle g\rangle - D_{k}\int(\nabla\theta)^{2}$ as large as possible with $\int\theta^{2} = 1$. Since $g$ is constant inside, they make the rent as small as possible:

\begin{equation*}
D_k\,\theta'' = -\rho\,\theta, \qquad \theta = \sqrt{\frac{2}{\ell}}\,\sin\frac{\pi x}{\ell}, \qquad \rho = \frac{\pi^2 D_k}{\ell^2}
\end{equation*}

This is the energy of a particle in a box. Errors carry a line across the stretch in a time of order $\ell^{2}/D_{k}$. Selection has to act about once in that time to keep it inside. The more kinds will do, the longer the line can wander before it needs correction, and the less information must be supplied per unit time.

**2. Weak selection.** For $\eta = 0$ the best choice in \eqref{eq:ri:5} is the free line, $b = q$, with no rent. For small $\eta$ write $b = q + \eta\beta$, where $\beta$ adds up to zero. The rent is never negative and vanishes at $b = q$, so it begins with a term of second order, $\rho = \eta^{2}Q$, with $Q$ quadratic in $\beta$. Then

\begin{equation*}
\lambda = g_0 + \eta\,\langle h\rangle_q + \eta^2\,\max_\beta\Big(\sum_s h_s\beta_s - Q[\beta]\Big)
\end{equation*}

The first two terms are $\langle g\rangle_{q}$, the growth of the free line. The third is what selection adds, and it is of second order.

To compare earnings with rent, scale the best $\beta$ by a factor $z$. The bracket becomes $z\Sigma h\beta - z^{2}Q$, and it must be greatest at $z = 1$. Hence $\Sigma h\beta = 2Q$. The information earns $\langle g\rangle_{a} - \langle g\rangle_{q} = 2\eta^{2}Q$, and its rent is $\eta^{2}Q$. It earns twice its rent, and the gain in growth equals the rent.

**3. Seasons in reverse.** Use the variables $\varphi_{s} = n_{s}/\sqrt{q_{s}}$ of Section \ref{sec:ri:4}. In season $i$ the matrix $A_{i}$ is symmetric, and so is its effect over the season, $U_{i} = \exp(A_{i}t_{i})$. A population that nothing has selected has $n_{s} = N_{0}q_{s}$, or $\varphi = N_{0}\sqrt{q}$. The total number is $N = \Sigma\sqrt{q_{s}}\varphi_{s}$. After the seasons 1 to $m$,

\begin{equation*}
\frac{N_T}{N_0} = \sqrt q\;U_m \cdots U_2\,U_1\,\sqrt q
\end{equation*}

where $\sqrt{q}$ stands at both ends as a vector. This is a single number, so it equals its own transpose. Transposing reverses the order of symmetric matrices and changes nothing else, which proves the statement. Both conditions are needed. If errors circulate, the matrices aren’t symmetric. If the population starts with a history of selection, the vectors at the two ends differ.

**4. Unfinished copies.** Let copying be started at the rate $k$, let half the copies be finished, and let cells die at the rate $\delta$.

*As births of a dead kind.* Every start is a birth, so $g = k - \delta$. Half the births are errors that lead to a kind with no future, so the error rate is $u = k/2$. The living kind loses these, and $\lambda = k - \delta - k/2$. All ancestors are of the living kind, so $\langle g\rangle_{a} = k - \delta$ and the rent is $\rho = k/2$.

*As births that did not happen.* Only finished copies count, so $g = k/2 - \delta$. There are no errors and no rent, and $\lambda = k/2 - \delta$.

The growth rate is the same. The rent differs by $k/2$, the rate at which unfinished copies occur. Nothing in the counting of cells can decide between the two, because it sees only $\lambda$. The choice is fixed by saying what the free line does, that is, which events are counted as changes of the list. An unfinished copy has no list that could be right or wrong. It is therefore natural to put it with the deaths and the other losses in $g$, and to keep the rent for copies that are finished and say something different. Whichever is chosen must be kept throughout a comparison.

**5. Errors that circulate.** First take any slow change. Let $\hat{n}$ be the growing state of the moment, with its shares adding up to one, and $v$ its left eigenvector, with $v\cdot\hat{n} = 1$. When conditions change slowly the population stays close to $N \hat{n}$. Put this in $dn/dt = Ln$ and multiply by $v$ from the left:

\begin{equation*}
\frac{d\ln N}{dt} = \lambda - v\cdot\frac{d\hat n}{dt}, \qquad\text{so}\qquad X = \int v\cdot d\hat n
\end{equation*}

If errors obey detailed balance, $v$ is proportional to $\hat{n}/q$, and the integrand is $\tfrac12dI_{2}$. Its integral round a cycle is zero. In general $v\cdot d \hat{n}$ is not the differential of anything, and the integral depends on the path.

Now let kinds 0, 1 and 2 turn into one another in the order $0 \to 1 \to 2 \to 0$ at the rate $k$, and let selection be weak, with a best kind that moves round the ring:

\begin{equation*}
g_s = g_0 + \eta\cos\!\Big(\varphi - \frac{2\pi s}{3}\Big)
\end{equation*}

When $\varphi$ increases, the best kind moves with the errors. To first order in $\eta$, write $\hat{n} = 1/3 + \eta\delta n$ and $v = 1 + \eta\delta v$. Solving $L \hat{n} = \lambda\hat{n}$ and $vL = \lambda v$ with the wave $e^{i(\varphi - 2\pi s/3)}$ gives

\begin{equation*}
\delta n_s = \mathrm{Re}\,\frac{e^{i(\varphi-2\pi s/3)}}{3k\,(\tfrac32 - i\tfrac{\sqrt3}{2})}, \qquad \delta v_s = \mathrm{Re}\,\frac{e^{i(\varphi-2\pi s/3)}}{k\,(\tfrac32 + i\tfrac{\sqrt3}{2})}
\end{equation*}

The errors carry the population 30° past the best kind in their own direction. The prospects are greatest 30° on the other side, among the kinds whose errors lead to the best one. The constant part of $v$ contributes nothing, since the shares always add up to one. The rest gives, for one turn,

\begin{equation*}
X = \eta^2\oint \delta v\cdot d(\delta n) = \mp\,\frac{\sqrt3\,\pi}{6}\,\Big(\frac{\eta}{k}\Big)^2
\end{equation*}

The minus sign holds when the best kind moves with the errors, and the plus sign when it moves against them. The slower the turn, the more exactly this holds, and it doesn’t vanish.

The reason is plain. When the best kind moves with the errors, the stray copies made today are of the kind that will be best tomorrow. The population is ready before the change comes, and grows by more than the steady rates account for. Moving the other way, it is always on the wrong side.

**6. The old sequence.** After one turn a working sequence is represented by $S + Cf$ working ones on average. Cells that only hold their number need $S + Cf \ge 1$, and cells that double need $S + Cf \ge 2$. With $f = \exp(-n_{*}\varepsilon)$ the two conditions are

\begin{equation*}
n_*\,\varepsilon \;\le\; \ln\frac{C}{1-S}, \qquad n_*\,\varepsilon \;\le\; \ln\frac{C}{2-S}
\end{equation*}

For $S = 0$ these are \eqref{eq:ri:22} and \eqref{eq:ri:21} with $M = C$. For $S = 1$ the first condition always holds: a sequence that never falls apart is never lost, however badly it is copied. But it is then one object that lasts, and not a message that is passed on. As soon as the cells grow it is diluted. The second condition becomes $n_{*}\varepsilon \le \ln C$, and the limit on length is back.

**7. One error allowed.** Let the living consist of perfect sequences in number $n_{0}$ and of sequences with one wrong letter in number $n_{1}$. To first order in $\varepsilon$, a perfect one yields a copy with one error with chance $n\varepsilon$. A copy of one with an error is perfect with chance $\varepsilon/(m - 1)$. It carries a different wrong letter in the same place, which does no harm, with chance $\varepsilon(m - 2)/(m - 1)$. It is ruined with chance $(n - 1)\varepsilon$. In steady growth both numbers are multiplied each turn by the same factor, which is less by $r$ than if no copy were ruined. Write $r = \varepsilon(n - y)$. Then

\begin{equation*}
y\,n_0 = \frac{n_1}{m-1}, \qquad y\,n_1 = n\,n_0 + \frac{m-2}{m-1}\,n_1
\end{equation*}

and so

\begin{equation*}
y^2 - \frac{m-2}{m-1}\,y - \frac{n}{m-1} = 0, \qquad \frac{n_1}{n_0} = (m-1)\,y
\end{equation*}

For $n = 100$ and $m = 4$ this gives $y = 6.12$. The rent is $0.94\,n\varepsilon$, and 18.3 of the living carry an error for each that is perfect, or 95% of them. For long sequences $y$ grows only as $\sqrt{n}$, so the share of the rent that is saved falls as $1/\sqrt{n}$.
