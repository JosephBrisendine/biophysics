# Flows {#ch:fl}

A growing cell is never at rest, and nothing in it is held constant except ratios. Yet its flows are as strictly constrained as those of any steady state, once one rule is added: **growth is a sink.** This chapter derives the balances that rule imposes on matter, charge and acidity. It then asks what a flow needs in order to persist, and finds that a cell which can rest needs more from the world than a cell which only grows.

## Growth is a sink {#sec:fl:1}

Let $X$ be the amount of any conserved quantity in a population of cells: atoms of one element, electric charge, mass. It can change only by crossing the boundary, so $dX/dt$ equals the net inflow $I$. In steady growth every amount rises as $e^{\lambda t}$, and therefore

\begin{equation}\label{eq:fl:1}
I_X = \lambda\,X
\end{equation}

This holds whatever happens inside, and needs no knowledge of it. **A growing thing is made of its net inflows, in proportion.** The ratio of nitrogen to carbon in a cell is the ratio of their net flows across its surface.

The rule survives chance. Division shares out contents without changing their sum, so for a population with mean inflow $\langle I\rangle$ and mean content $\langle X\rangle$ per cell, dying at a rate $\delta$ that may depend on the state of the cell,

\begin{equation}\label{eq:fl:2}
\langle I_X\rangle = \lambda\,\langle X\rangle + \langle \delta\,X\rangle
\end{equation}

A conserved quantity that cannot enter cannot be present. An ordinary steady state may keep a fixed stock of something for ever. A growing one dilutes it to nothing, whether it is an element or a catalyst that the cell does not make.

Matter that enters and never leaves has a simple history. The share of it that has been inside for a time between $a$ and $a + da$ is $\lambda e^{-\lambda a}\,da$, with mean age $1/\lambda$. Half of it entered during the last doubling. The cell keeps its form while its matter is always young.

For a substance that is made and used inside, the reactions join the balance. Let $z$ be the list of amounts, and let step $r$ run at rate $f_{r}$ and change them by the column $S_{r}$, crossings of the boundary included. Then

\begin{equation}\label{eq:fl:3}
\lambda\,z = \sum_r S_r\,f_r
\end{equation}

This is Kirchhoff’s law of currents with one extra branch at every node, a branch to ground that carries $\lambda z$.

## The expanding medium {#sec:fl:2}

Seen from within, growth is an expansion. Matter that grows alike everywhere moves with a velocity $u$ whose divergence is $\lambda$. A substance of concentration $c$ and diffusion constant $D_{c}$, made at the net rate $h$ per volume, obeys

\begin{equation}\label{eq:fl:4}
\frac{\partial c}{\partial t} + u\cdot\nabla c = D_c\nabla^2 c + h - \lambda c, \qquad \nabla\cdot u = \lambda
\end{equation}

The term $-\lambda c$ is the dilution of matter in an expanding universe, where $\lambda = 3H$ and $H$ is the Hubble rate. To hold its density constant while expanding, matter must appear everywhere at the rate $\lambda c$. The steady-state cosmology asked for creation to supply this. In a cell it is supplied through the boundary.

An expanding medium limits how far anything can travel. Two points fixed in the medium separate as $e^{Ht}$, and a molecule that diffuses between them is slowed, relative to the medium, by the stretching of the ground it has yet to cross. Its mean square displacement, referred back to the medium at the start, is

\begin{equation}\label{eq:fl:5}
\int_0^\infty 2dD_c\,e^{-2Ht}\,dt = \frac{dD_c}{H}
\end{equation}

in $d$ dimensions. It is finite. For a rod that grows along its axis, $d = 1$ and $H = \lambda$, and the typical distance reached in unlimited time is $\sqrt{D_{c}/\lambda}$. **Growing matter has a horizon, and what lies well beyond it is never mixed in.** For a protein in a bacterium the horizon is more than a hundred micrometres and the cell is well inside it. For the largest aggregates of damaged protein it is shorter than the cell. Such aggregates are indeed found to stay at the old end of the cell, although obstruction by the chromosome also helps to keep them there.

## Source and sink {#sec:fl:3}

A flow that is to persist must come from somewhere and go somewhere. Let the bath hold $N$ forms of matter that the cell exchanges, at chemical potentials $\mu_{\alpha}$. A form is a species in a place, so one substance on two sides of a wall counts as two. Let there be $C$ conserved quantities, independent of one another among these forms, and let $E$ be the table of how much of each quantity a form carries. Equation \eqref{eq:fl:1} becomes

\begin{equation}\label{eq:fl:6}
\sum_\alpha E_{e\alpha}\,I_\alpha = \lambda\,Z_e, \qquad e = 1,\dots,C
\end{equation}

where $Z$ is the content of conserved quantities. At a given growth rate, $N - C$ of the flows remain free. Call these the through-flows: matter that enters in one form and leaves in another.

Suppose now that $N = C$, so that each conserved quantity is offered in a single form. If $\lambda = 0$, equation \eqref{eq:fl:6} has only the solution $I = 0$. The dissipation at rest is $\Sigma\mu_{\alpha}I_{\alpha}$, which then vanishes, and a state that dissipates nothing is an equilibrium. If $\lambda > 0$, the flows are fixed and different from zero. Hence:

**A state at rest is out of equilibrium only if something enters in one form and leaves in another. A growing state needs no outlet, because it is its own sink.**

A crystal is of the second kind. It needs a supply and no waste, and when it stops growing it is at equilibrium. A cell has parts that decay and must be rebuilt, so it dissipates even at rest. It therefore must excrete. **Waste is the price of standing still, not of growth.**

![Dissipation of two model cells as the supply of building material is lowered until growth stops. The lower cell takes in one form of matter and gives nothing back. The upper one also turns a food into a waste. Rates and units are invented.](figures/source-and-sink.pdf){#fig:source-and-sink}

Two reservoirs at the same potential are of no use, so what drives a cell is never a substance. It is a difference between two forms in which the same conserved things can come. The forms may differ in chemistry, as sugar with oxygen differs from carbon dioxide with water. They may differ only in place, as ions on the two sides of a wall. A boundary thus turns one substance into two forms, and lets source and sink stand apart in space. That is the subject of Chapter \ref{ch:mb}.

## What the network dissipates {#sec:fl:4}

The free energy of steady growth obeys $\lambda G = \Sigma\mu_{\alpha}I_{\alpha} - D$, where $G$ is the free energy of the contents and $D$ the dissipation, in units of $kT$ per unit time. Choose $C$ of the forms, enough to build everything, and call them the basis $b$. Solve \eqref{eq:fl:6} for their flows and insert the result:

\begin{equation}\label{eq:fl:7}
D = \lambda\,A_{\mathrm{grow}} + \sum_{k=1}^{N-C} I_k\,A_k
\end{equation}

\begin{equation*}
A_{\mathrm{grow}} = \sum_b \mu_b\,(E_b^{-1}Z)_b - G, \qquad A_k = \mu_k - \sum_b \mu_b\,(E_b^{-1}E_k)_b
\end{equation*}

Here $A_{\mathrm{grow}}$ is the fall in free energy when the contents are assembled from the basis forms. Each $A_{k}$ is the fall when form $k$ is turned into basis forms by the bath’s own reaction, with no cell present. **All the dissipation of a growing cell, whatever its inner complexity, is read from the growth rate and $N - C$ flows.** Growth adds exactly one term to the theory of the resting state: the cell itself, counted as a product.

A bacterium that lives on glucose exchanges glucose, oxygen, carbon dioxide, water, ammonium and protons. That makes six forms. Carbon, hydrogen, oxygen, nitrogen and charge are five conserved quantities. Phosphorus and the other elements each add one form and one law. One through-flow is left, the burning of glucose. Two numbers, the growth rate and the rate of burning, then fix every other flow. When the cell also excretes acetate there are seven forms, and three numbers.

At fixed composition the burning is nearly linear in growth, with a part that remains at rest. For *E. coli* the measured glucose uptake is

\begin{equation}\label{eq:fl:8}
I_{\mathrm{glc}} = \frac{\lambda}{Y} + m, \qquad Y \approx 76\ \mathrm{g/mol}, \qquad m \approx 0.37\ \mathrm{mmol\ g^{-1}\,h^{-1}}
\end{equation}

The intercept $m$ is the through-flow of Section \ref{sec:fl:3}. At rest it dissipates about 0.3 W per gram of dry matter, or $2 \times 10^{7}\,kT$ per second in one cell. Upkeep and growth use equal amounts of glucose when a doubling takes about a day.

## Charge {#sec:fl:5}

Charge is conserved, so it obeys \eqref{eq:fl:1} like everything else. What sets it apart is how little of it a cell can hold. Let $q_{i}$ be the charge of an ion and $I_{i}$ its net inflow. Then

\begin{equation}\label{eq:fl:9}
\sum_i q_i\,I_i = \lambda\,Q
\end{equation}

where $Q$ is the net charge of the cell. It sits on the membrane and is limited by the capacitance. For a cell of 1 µm³ at 100 mV, $Q$ is about $3 \times 10^{4}$ elementary charges, against $10^{8}$ potassium ions. The right side of \eqref{eq:fl:9} may be set to zero with an error of a few parts in ten thousand:

\begin{equation}\label{eq:fl:10}
\sum_i q_i\,I_i = 0
\end{equation}

**No ion flows alone.** Every pump and every channel works under one common constraint, however far apart they lie and however little they have to do with each other chemically. The membrane potential enforces it. If inward positive flow exceeds outward by a small amount, the potential rises until they agree. For the flows of a growing bacterium this takes milliseconds. On all longer times the potential plays the part of a Lagrange multiplier: it takes the value that makes \eqref{eq:fl:10} true.

The constraint reaches the world outside. A cell that builds itself from ions must give back their net charge, and the only ion that water supplies without limit is the proton. Counting $\mathrm{H^{+}}$ entering less $\mathrm{OH^{-}}$ entering,

\begin{equation}\label{eq:fl:11}
I_{\mathrm{H}} = -\sum_{i\neq \mathrm{H}} q_i\,I_i
\end{equation}

For every other ion that enters and stays, $I_{i}$ is $\lambda$ times the amount held. Nitrogen is by far the most abundant element that enters as an ion. A cell fed on ammonium must therefore release close to one proton for each nitrogen atom it keeps, and a cell fed on nitrate must take up about one. **The first turns its medium acid and the second alkaline, whatever kind of cell it is and whatever the pathway.** This is the observed rule, in the sea as in a flask.

## pH {#sec:fl:6}

Acidity is often pictured as a stock of protons. A cell of 1 µm³ at pH 7.6 holds about 15 free protons, while some $10^{7}$ pass through it every second. A stock that is replaced every two microseconds is no stock. The pH is a potential, like a voltage, and what matters is the capacity behind it.

Let an unbalanced proton flow $J$ enter. It is taken up by the groups that bind protons, with buffer capacity $\beta$ per volume $V$, and its charge goes to the membrane of area $A$, capacitance $C_{m}$ per area and voltage $\Delta\varphi$:

\begin{equation}\label{eq:fl:12}
\beta V\,\frac{d\,\mathrm{pH}}{dt} = -J, \qquad C_m A\,\frac{d\,\Delta\varphi}{dt} = e\,J
\end{equation}

The two capacities are very unequal. One pH unit takes about $3 \times 10^{7}$ protons in this cell, and 100 mV takes $3 \times 10^{4}$. Protons pumped out alone would raise the voltage by 100 mV before they had changed the pH by 0.001. Therefore **a cell cannot change its pH by moving protons. It must move another ion as well.** Bacteria that have been stripped of potassium can raise their inner pH only a little until potassium is allowed to enter.

Read the other way, the pH inside is fixed by the charges that are not protons. Give the interior its potassium, its phosphate and its proteins, demand neutrality, and one pH satisfies the demand. In steady growth each of these amounts is an inflow divided by $\lambda$. The pH is then a ratio of flows, as every other property of the composition is.

The capacities sort the flows by time. For a proton flow of $10^{7}$ per second:

| Quantity | Capacity behind it | Time to change |
| --- | --- | --- |
| Membrane potential | $3 \times 10^{4}$ charges for 100 mV | 3 milliseconds |
| pH | $3 \times 10^{7}$ protons for one unit | 3 seconds |
| Contents | the whole cell | 1 hour, by growth |

: How long the flows take to change what they flow into. {#tbl:capacities}

Each is about a thousand times slower than the one before. On each scale the faster quantities have settled and the slower ones stand still. This is what justifies treating them one at a time.

## Distance {#sec:fl:7}

So far the cell has been a point. It may be treated so when its flows are not limited by distance, which is a different condition inside and outside.

**Inside.** Let a substance enter at the surface of a sphere of radius $R$, and be used and diluted at the uniform rate $c/\tau$, where $\tau$ is its mean time of stay. By \eqref{eq:fl:3}, $1/\tau$ is never less than $\lambda$. Diffusion supports this flow with a difference between surface and centre of

\begin{equation}\label{eq:fl:13}
\frac{\Delta c}{c} = \frac{R^2}{6D_c\tau}
\end{equation}

**The interior is well mixed when a substance diffuses across it many times during its stay.** The size of the cell alone decides nothing. A large cell may be uniform for its proteins, which stay for a generation, and uneven for ATP, which stays for less than a second. For *E. coli* the difference is about $10^{-3}$ for ATP and $10^{-6}$ for a protein. The equations of Chapter \ref{ch:me} without space are then safe.

**Outside.** The bath can bring matter to a sphere no faster than $4\pi D_{c}\,R c_{\infty}$. The cell needs $\lambda cV$, where $c$ is the amount that must enter per volume made. So

\begin{equation}\label{eq:fl:14}
\frac{c}{c_\infty} \;\le\; \frac{3D_c}{\lambda R^2}
\end{equation}

This is the greatest enrichment a growing sphere can achieve over its bath, and no property of its surface can improve on it. Growth is a volume and supply is a radius, so a cell has to be small, or slow, or live in a rich medium. A cell that doubles in an hour and has to collect some 4 moles of glucose per litre of itself could be no larger than about 5 µm in radius in a bath of 10 µM. Bacteria that live on micromolar food are smaller than this, and must be.

## The chapter’s answers {#sec:fl:8}

| Question | Answer from the flows |
| --- | --- |
| What grows? | Every conserved quantity, at the rate $\lambda$, by its net inflow |
| What dissipates? | Growth, and $N - C$ through-flows, equation \eqref{eq:fl:7} |
| What decays? | The parts, which is why the flow through a cell at rest cannot be zero |
| What crosses the boundary? | At least one form for each conserved quantity, and one more if the cell is to rest |
| What could kill it? | Loss of the sink, which starves a cell as surely as loss of the source. Loss of any one conserved inflow. Growth beyond \eqref{eq:fl:14} |
| What is inherited? | Contents, in proportion. A flow is not inherited; it has to be kept up |

: The questions, put to the flows. {#tbl:answers-fl}

The balances of this chapter are exact, and for that reason they explain less than they seem to. Equation \eqref{eq:fl:1} says that potassium flows in at $\lambda$ times the potassium held. It doesn’t say whether the flow sets the growth or the growth sets the flow. **An identity is not a cause.** To ask which step sets the pace, one must change a step and see what follows, in a network where all the balances continue to hold. That is the control of growth, and it is the subject of Chapter \ref{ch:cg}.

## Problems {.unnumbered}

1. **Young matter.** Derive the distribution of ages in Section \ref{sec:fl:1}. A quantity also leaks out, each unit with probability $k$ per unit time. Show that its mean age is $1/(\lambda + k)$, and that its inflow measured by a label exceeds its net inflow by the factor $1 + k/\lambda$.
2. **One food.** A bath offers carbon and nitrogen only as glycine, which has two carbon atoms and one nitrogen, and the cell gives nothing back. Which compositions can grow? Show that a cell with any other composition must excrete, even if it never rests.
3. **Mixed nitrogen.** Neglect every ion but ammonium, nitrate and the proton. What fraction of the nitrogen should be given as ammonium for a culture to keep its pH? In which direction does the uptake of phosphate shift the answer?
4. **Protons alone.** Show that protons moved without any other ion change the pH of a sphere by at most $3C_{m}\Delta\varphi/(\beta FR)$, where $F$ is the charge of a mole of protons. With $\beta = 50$ mM per unit and $\Delta\varphi = 100$ mV, find the radius at which this reaches one unit, and comment.
5. **Losing the sink.** In \eqref{eq:fl:7}, let the bath fill with waste until $A_{k} = 0$ for every through-flow. Show that growth is still possible, but rest away from equilibrium is not.

## Notes {.unnumbered}

The chapter assumes a held, dilute bath at one temperature, steps that all have a reverse, and uniform growth in Section \ref{sec:fl:2}. Equation \eqref{eq:fl:13} assumes uniform use, and \eqref{eq:fl:14} a sphere in still fluid. Light can be added to Section \ref{sec:fl:3} as a form that carries no conserved quantity.

- Equation \eqref{eq:fl:1} is the ordinary balance of steady growth. In unpublished simulations of growing vesicles it holds to about one part in ten million, and the warning that it is an identity and not a cause comes from there.
- The count $N - C$ for steady states is that of [Polettini and Esposito](https://arxiv.org/pdf/1404.1181), and equation \eqref{eq:fl:7} extends their division of the dissipation. The thermodynamics of growing networks is treated in [this paper](https://arxiv.org/pdf/2310.08336). The statement that growth needs no outlet while rest does was not found there or in a short search. No claim of priority is made.
- Diffusion in expanding media is treated by [Yuste, Abad and Escudero](https://arxiv.org/pdf/1604.03599), who mention growing tissue. The diffusion constants of aggregates, from $8 \times 10^{-4}$ µm²/s for the smallest to $1 \times 10^{-4}$ for the largest, and the role of the chromosome are from [Coquel and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC3636022). At one doubling an hour the horizon is then 2 µm for the smallest and 0.7 µm for the largest.
- The two constants in \eqref{eq:fl:8} are from [glucose-limited cultures of *E. coli*](https://pmc.ncbi.nlm.nih.gov/articles/PMC1392909). The heat at rest assumes that all the maintenance glucose is burned, at 2870 kJ/mol.
- The rule of one mole of alkalinity per mole of nitrogen, with the argument from neutrality, is in [Wolf-Gladrow and co-workers](https://www.soest.hawaii.edu/oceanography/faculty/zeebe_files/Publications/WolfGladrowMarChem07.pdf). They find that phosphate uptake raises alkalinity by one mole per mole.
- The effect of potassium on the inner pH is reported [here](https://pmc.ncbi.nlm.nih.gov/articles/PMC1152566), and its electrical origin by [Bakker and Mangerich](https://pmc.ncbi.nlm.nih.gov/articles/PMC216117).
- Buffer capacities in *E. coli* reach [470 nmol per mg of protein per pH unit](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=107129), or about 90 mM. The text uses 50 mM. The proton flow assumes $10^{10}$ ATP per one-hour generation and three protons for each. The diffusion constants of glucose (600 µm²/s), ATP (200) and proteins \eqref{eq:fl:5}, the capacitance of 1 µF/cm² and 200 mM potassium are typical values, used for estimates only.
- Equations \eqref{eq:fl:6} and \eqref{eq:fl:7} and the claims of Section \ref{sec:fl:3} were tested on the two reversible model cells of Figure \ref{fig:source-and-sink}, \eqref{eq:fl:2} on small cells with chance, division and death, and \eqref{eq:fl:5} by simulation of diffusing particles.

## Solutions {.unnumbered}

**1. Young matter.** In steady growth the inflow a time a ago was smaller than today’s by the factor $e^{-\lambda a}$. If nothing leaves, what entered between $a$ and $a + da$ ago is $Ie^{-\lambda a}\,da$, and the whole content is $I/\lambda$. The share is the ratio, $\lambda e^{-\lambda a}\,da$. Its mean is $1/\lambda$, and the part with $a < \ln 2/\lambda$ is one half.

If each unit leaks out with probability $k$ per unit time, only a fraction $e^{-ka}$ of what entered at age $a$ is still inside. The distribution becomes

\begin{equation*}
(\lambda+k)\,e^{-(\lambda+k)a}\,da
\end{equation*}

with mean $1/(\lambda + k)$. A label measures everything that enters, which must make up for both growth and leak, $(\lambda + k)X$. The net inflow is $\lambda X$ by \eqref{eq:fl:1}. The ratio is $1 + k/\lambda$. A label therefore says how fast matter is exchanged, and only the net flow says how fast the cell grows.

**2. One food.** Let $I$ be the inflow of glycine, and $C$ and $N$ the carbon and nitrogen in the cell. The balances \eqref{eq:fl:6} are $2I = \lambda C$ and $I = \lambda N$. With $\lambda > 0$ they require $C/N = 2$, and no other composition can grow.

For another composition one equation must have a further term, a form of matter that leaves. If $C/N$ is greater than 2, the glycine needed for carbon brings too much nitrogen, and nitrogen must leave at the rate

\begin{equation*}
I_{\text{out}} = \lambda\Big(\frac{C}{2} - N\Big)
\end{equation*}

for example as ammonium. If $C/N$ is less than 2, carbon must leave at the rate $\lambda(2N - C)$, for example as carbon dioxide. A cell with four carbon atoms to each nitrogen gives back one nitrogen for each one it keeps. This excretion is not the price of rest that Section \ref{sec:fl:3} speaks of. It comes from the mismatch between food and cell, is proportional to $\lambda$, and stops when growth stops.

**3. Mixed nitrogen.** Let a fraction $x$ of the nitrogen $N$ enter as ammonium, with charge +1, and the rest as nitrate, with charge $-1$. By \eqref{eq:fl:11},

\begin{equation*}
I_{\mathrm H} = -\big[x - (1-x)\big]\,\lambda N = (1-2x)\,\lambda N
\end{equation*}

The culture keeps its pH when this is zero, at $x = \tfrac12$. Phosphate enters as a negative ion and brings a proton with it, so it makes the medium alkaline. If it counts as one negative charge, as the measurements quoted in the notes suggest, and the cell holds $P$ of it, the condition is

\begin{equation*}
x = \frac12 + \frac{P}{2N}
\end{equation*}

The shift is towards ammonium. For 16 nitrogen atoms to one phosphorus, the usual figure for plankton, $x = 0.53$.

**4. Protons alone.** The charge that must cross to change the voltage by $\Delta\varphi$ is $C_{m}\,A \Delta\varphi$, which is $C_{m}\,A \Delta\varphi/F$ moles of protons. Spread over the volume $V$ with buffer capacity $\beta$, they change the pH by

\begin{equation*}
\Delta\mathrm{pH} = \frac{C_m A\,\Delta\varphi}{F\,\beta V} = \frac{3\,C_m\,\Delta\varphi}{\beta F R}
\end{equation*}

since $A/V = 3/R$. With $C_{m} = 1$ µF/cm² = 0.01 F/m² and $\beta = 50$ mol/m³ per unit, this is one unit when

\begin{equation*}
R = \frac{3 \times 0.01 \times 0.1}{50 \times 96{,}500}\ \mathrm m \approx 6\times10^{-10}\ \mathrm m
\end{equation*}

This is about half a nanometre, less than the thickness of the membrane itself. No closed membrane is small enough for protons alone to set its pH. For a radius of 0.5 µm the change is about 0.001.

**5. Losing the sink.** With every $A_{k} = 0$, \eqref{eq:fl:7} leaves $D = \lambda A_{\mathrm{grow}}$, whatever the through-flows.

If $A_{\mathrm{grow}}$ is positive, growth at $\lambda > 0$ has positive dissipation, and nothing forbids it. The cell grows as a crystal does from a solution that contains too much of it. At $\lambda = 0$, however, $D = 0$. A state that dissipates nothing is an equilibrium, so rest away from equilibrium is impossible.

More can be said if the cell must hold its parts far above their levels at equilibrium. They then fall apart at a definite rate, however slow the growth, and the cycle of falling apart and rebuilding dissipates at some least rate $D_{0} > 0$. So $\lambda A_{\mathrm{grow}}$ must be at least $D_{0}$, and

\begin{equation*}
\lambda \;\ge\; \frac{D_0}{A_{\mathrm{grow}}}
\end{equation*}

**Without a sink such a cell can’t grow slowly.** It must grow fast enough for its own growth to serve as the sink, or its parts sink towards equilibrium. The lower cell of Figure \ref{fig:source-and-sink} does grow slowly without a sink, but only because its parts are allowed to reach their equilibrium levels as growth stops.
