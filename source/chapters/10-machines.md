# Machines {#ch:ma}

A growing cell returns to itself enlarged. A machine returns to itself unchanged, and what it leaves behind is work done. Chapter \ref{ch:cy} followed one cycle of one machine. This one asks what a molecule can do with several cycles: join one flow to another, choose, hold and let go. It then asks how firmly such a molecule should be built. **A machine is held together, and holds other things, only as firmly as the times it has to keep allow.** Free energies are in units of $kT$, and $w$ is the free energy given to the load.

## What cancels {#sec:ma:1}

A machine takes part in a process and is not used up by it. After each turn it is back in the state it started from. Its own free energy has then returned to its first value, and

\begin{equation}\label{eq:ma:1}
\ln\frac{\text{forward turns}}{\text{backward turns}} = A - w
\end{equation}

where $A$ is the free energy that the fuel gives up in a turn and $w$ is the free energy that the load gains. Nothing in \eqref{eq:ma:1} belongs to the machine. Its shape, the strength of its fold and the firmness of its grip have all cancelled.

**A machine can’t pay for anything with itself.** It is no source of free energy, only a path for it. What its own energies do decide is where it spends its time. The whole art of building machines lies in that, and so does the rest of this chapter.

## Two flows {#sec:ma:2}

The Second Law allows fuel to be burned beside a load without lifting it. For a load to rise, the two must be made to happen together.

Consider a machine that can bind both. Among its states there are three kinds of cycle. In the first, one unit of fuel is burned and one unit of load is raised. In the second, fuel is burned and nothing is raised. In the third, load runs down and nothing is made. Let $C$, $F$ and $S$ be the net rates of these turns, with $S$ counted downhill. The flows of fuel and load are

\begin{equation}\label{eq:ma:2}
J_f = C + F, \qquad J_l = C - S
\end{equation}

and the free energy dissipated is what the fuel gives less what the load gains:

\begin{equation}\label{eq:ma:3}
D = J_f\,A - J_l\,w = C\,(A - w) + F\,A + S\,w \;\ge\; 0
\end{equation}

Only the first cycle is wanted. The other two are downhill for any load between 0 and $A$, so they will run if they can, and no free energy needs to be spent to make them. **Coupling is a matter of what a machine refuses to do.** It consists in steps that are absent, or too slow to count.

The refusal is never complete, since every barrier is finite. Load the machine until $J_{l} = 0$. If $S$ isn’t zero, $C$ must equal it, and the machine goes on burning fuel to hold still. This is stall. It comes at a load below $A$, and it is not equilibrium. In a small example with $A = 10$, a slip whose barrier is $3\,kT$ above the others brings stall down to 7.9. At $6\,kT$ above it is 9.7, and at $9\,kT$ it is 9.98. Each $kT$ of refusal is worth a factor of $e$.

When $F = S = 0$ the coupling is tight. Stall is then an equilibrium, at $w = A$. Loaded beyond it, the machine runs backwards and makes fuel.

## Load and speed {#sec:ma:3}

How heavy a load should a tight machine carry? If it is too light, the free energy is wasted. If it is too heavy, nothing moves.

Let one step limit the rate, and let it be the step on which the load is moved. Raising the load slows the forward rate and hastens the backward one. How the two share it depends on how far the load has been moved when the barrier is reached. Call this fraction $\theta$:

\begin{equation}\label{eq:ma:4}
J = k\,\big[e^{-\theta w} - e^{-A + (1-\theta)w}\big]
\end{equation}

The ratio of the two terms is $e^{A - w}$ for every $\theta$, as \eqref{eq:ma:1} requires. Thermodynamics is indifferent to $\theta$, but the power $Jw$ is not. If $\theta = 0$ the load is met only after the barrier has been passed, and the forward rate doesn’t feel it. Power is then greatest where

\begin{equation}\label{eq:ma:5}
A - w = \ln(1 + w)
\end{equation}

**A machine working at its greatest power need waste only a logarithm.** For $A = 20$ the best load is 17.1, and 2.9 is lost.

For larger $\theta$, when $\theta A$ is large, the best load is

\begin{equation}\label{eq:ma:6}
w \simeq \frac{1}{\theta}
\end{equation}

however large $A$ is. A machine that must climb the whole load to reach its barrier delivers most power when it carries $1\,kT$. The other 19 are lost. To carry a heavy load quickly, a machine must move first and take up the load afterwards. Thermal motion does the moving, and the fuel sees to it that the motion isn’t undone.

Near equilibrium none of this matters. The best load is then $A/2$ for every $\theta$.

## The change of grip {#sec:ma:4}

A pump binds its load on one side of a membrane, where the concentration is $c_{o}$, and releases it on the other, where it is $c_{i}$. Raising one particle costs $w = \ln(c_{i}/c_{o})$. Let the machine have two shapes. In the first its site faces out and binds with dissociation constant $K_{1}$. In the second it faces in and binds with $K_{2}$. The **change of grip** is

\begin{equation}\label{eq:ma:7}
\Delta\varepsilon = \ln\frac{K_2}{K_1}
\end{equation}

A turn has two binding steps, one on each side, and two changes of shape, one with the load and one without. Add up what each pair gives:

\begin{equation}\label{eq:ma:8}
\text{both binding steps:}\;\; \ln\frac{c_o}{K_1} + \ln\frac{K_2}{c_i} = \Delta\varepsilon - w, \qquad \text{both changes of shape:}\;\; A - \Delta\varepsilon
\end{equation}

The sum is $A - w$, as it must be. The grip has cancelled from the total but not from its parts. If neither pair is to run uphill,

\begin{equation}\label{eq:ma:9}
w \;<\; \Delta\varepsilon \;<\; A
\end{equation}

**The change of grip lies between the load and the fuel.** The load is never pushed. It is held tightly where it is scarce and loosely where it is plentiful, and it comes and goes by itself. The fuel is spent on changing the hand. Outside the range \eqref{eq:ma:9} a pump may still turn, but it has to wait for chance to carry it over the uphill part.

## Holding and letting go {#sec:ma:5}

Many machines can’t afford a change of grip, and hold with the same strength throughout. Let something arrive and bind at the rate $a$, be worked on at the rate $k$, and be released at the rate $r$. A grip of $\varepsilon$ slows release:

\begin{equation}\label{eq:ma:10}
r = r_0\,e^{-\varepsilon}
\end{equation}

Release is wanted after the work and unwanted before it, but the grip can’t tell which is which. The mean time for a completed turn is

\begin{equation}\label{eq:ma:11}
\frac1J = \frac1a + \frac1k + \frac{r}{a k} + \frac1r
\end{equation}

The third term is time lost to letting go too soon, the fourth to letting go too late. Together they are least when

\begin{equation}\label{eq:ma:12}
r = \sqrt{a\,k}, \qquad \frac{1}{J} = \Big(\frac{1}{\sqrt a} + \frac{1}{\sqrt k}\Big)^2
\end{equation}

**The best grip lets go at the geometric mean of the rate of arrival and the rate of work.** A machine that held as firmly as it could would stay stuck to its first customer.

![Left: turnover against grip. If arrival and work are equally fast, the best grip is well defined, and half the machine’s speed is lost to its compromise. If one of them is the bottleneck, the optimum is a broad plateau. Right: the amount of a machine that a growing cell holds, against the stability of its fold, for a one-hour doubling and folding at $10^{3}$ per second. The curves are labelled with the time an open chain survives.](figures/grip-and-stability.pdf){#fig:grip-and-stability}

The optimum is not sharp. Away from it, the last two terms of \eqref{eq:ma:11} grow as the hyperbolic cosine of the error. When $a$ and $k$ differ by a factor of 100, any grip within a range of $5\,kT$ gives at least half the best turnover. For a factor of $10^{4}$ the range is $9\,kT$ (Figure \ref{fig:grip-and-stability}, left). There is a window, with little to choose inside it and an exponential loss on either side.

## Choosing {#sec:ma:6}

Some machines do nothing but choose: one sequence among many, one letter out of four, one of two shapes. Picking one of $M$ equally likely states reduces the entropy of the machine by $\ln M$. The surroundings must gain at least as much, so

\begin{equation}\label{eq:ma:13}
\sigma \;\ge\; \ln M
\end{equation}

which is $\ln 2$ for each bit. How near can a real machine come, when thermal motion blurs its states?

Let the machine have $m$ independent moving parts, each with one coordinate and one momentum. Thermal motion gives them the energy $N = m$ in all. In the space of these $2m$ variables, a state is not a point but a ball, whose squared radius is proportional to $N$. If the machine is primed with an energy $P$, which it dissipates in choosing, all its states lie in a ball whose squared radius is proportional to $P + N$. The number of small balls that fit into the large one is at most the ratio of their volumes, and its logarithm is

\begin{equation}\label{eq:ma:14}
\ln M \;\le\; m\,\ln\Big(1 + \frac PN\Big)
\end{equation}

This is Schneider’s **machine capacity**. It is Shannon’s formula for a noisy channel, with molecular parts in place of independent signals. In units of the bound \eqref{eq:ma:13}, the efficiency of the choice is at most

\begin{equation}\label{eq:ma:15}
\eta = \frac{\ln(1+\rho)}{\rho}, \qquad \rho = \frac PN
\end{equation}

It approaches one only when $\rho$ is small. But then the balls overlap: the state before the choice and the state after can’t be told apart. For the two to be distinct the energy must exceed the noise, $\rho > 1$. **A machine that can tell its own two states apart chooses with an efficiency of at most $\ln 2$, or 69%.** Schneider found values near this for proteins that bind DNA and for the pigment of the eye.

Choosing and letting go are opposed. What a machine dissipates on binding must be found again on release, or waited for. A machine that chooses 12 bits can’t hold more loosely than $8.3\,kT$, and by \eqref{eq:ma:15} it holds with 12.

## The life of a machine {#sec:ma:7}

A protein is made as an open chain and works only when folded. What the fold does for the work is little: it holds a few parts in the right places. The same function can be carried by many folds, and by an enormous number of sequences in each. What a sequence must specify is the subject of Chapters \ref{ch:se} and \ref{ch:mu}. Here the question is how strong a fold should be.

By Section \ref{sec:ma:1} the fold can’t help to drive the machine. It cancels from every turn. It belongs to a larger cycle, which the chain goes through once: it is made, it folds, it works, and it is taken apart. **The turn is the cycle of the machine’s work, and folding is part of the cycle of its life.**

Let the chain fold at the rate $k_{f}$ and open at the rate $k_{u}$. Its stability is

\begin{equation}\label{eq:ma:16}
\Delta G = \ln\frac{k_f}{k_u}
\end{equation}

**Stability is the logarithm of a ratio of two times**, that of staying folded to that of folding. It says nothing about either alone.

Let chains be made at the rate $h$, and let an open chain be destroyed at the rate $d$. A folded chain is safe. Growth dilutes both at the rate $\lambda$. In steady growth the folded amount $z$ is

\begin{equation}\label{eq:ma:17}
z = \frac{h\,k_f/Q}{\lambda + k_u\,(d+\lambda)/Q}, \qquad Q = k_f + d + \lambda
\end{equation}

When folding is much faster than either loss, and the fold is favoured, this is simply

\begin{equation}\label{eq:ma:18}
z = \frac{h}{\lambda + d\,e^{-\Delta G}}
\end{equation}

If the cell didn’t grow, $z$ would increase as $e^{\Delta G}$, and a stable enough protein would fill the cell. Growth puts an end to this. **No fold, however stable, lets a cell hold more than $h/\lambda$.** The most that stability can do is to make a chain last until it is diluted, and by then the cell has had to make another in any case.

## Three times {#sec:ma:8}

What is asked of a fold can now be written down. Every demand sets $k_{u}$ against some rate that matters, and by \eqref{eq:ma:16} every demand has the same form.

*It must last.* The amount held is half of the most possible when

\begin{equation}\label{eq:ma:19}
\Delta G_1 = \ln\frac d\lambda
\end{equation}

Below this the cell makes chains to destroy them. Above it, the fraction lost falls by a factor of $e$ for each further $kT$.

*It need not outlast the cell.* A fold opens less than once in the time $1/\lambda$ if

\begin{equation}\label{eq:ma:20}
\Delta G > \Delta G_2 = \ln\frac{k_f}\lambda
\end{equation}

From here on the fate of open chains is of no consequence, because there are none. **Beyond $\Delta G_{2}$ growth is blind to stability.** For a one-hour doubling and folding at rates between 1 and $10^{4}$ per second, $\Delta G_{2}$ lies between 8.6 and $17.8\,kT$, or 5 and 10.5 kcal/mol. The stabilities of most natural proteins are between 5 and 10.

*It may have to open.* Some machines let go of what they hold by coming apart, wholly or in part, and folding again. If this happens at every turn, and $J$ turns are needed per unit time, then

\begin{equation}\label{eq:ma:21}
\Delta G < \ln\frac{k_f}J
\end{equation}

Such a machine passes through the open state $J/\lambda$ times in its life, and each time it is destroyed with the chance $d/k_{f}$. It survives its own work only if

\begin{equation}\label{eq:ma:22}
k_f \;>\; \frac{J\,d}\lambda
\end{equation}

**A fold has to be fast, not deep.** Depth is no protection to a machine that must open, but speed is. With one turn a second, and an open chain lasting a minute, a cell that doubles in an hour needs folding at 90 per second or faster.

These are windows, as the grip was. Between $\Delta G_{1}$ and the upper limit little depends on the exact stability, and outside there is an exponential penalty.

## Undoing {#sec:ma:9}

What is made must sometimes be unmade: a protein that is no longer wanted, a copy that must leave its template, a wrong pair. If the fold is weak this happens by itself, in the time $1/k_{u}$. If it is strong, the cell must help.

Let a machine pull on the fold and supply the free energy $u$ while it opens. The opening and its reverse are now in the ratio $e^{u - \Delta G}$. The reverse is folding against the pull, which is no faster than folding freely. So opening proceeds at the rate $k_{f}\,e^{u - \Delta G}$ at best, and to have it done at the rate $r$ takes

\begin{equation}\label{eq:ma:23}
u \;\ge\; \Delta G - \ln\frac{k_f}{r}
\end{equation}

**The price of undoing is the stability in excess of what time would undo for nothing.** For removal within a generation, $r = \lambda$, it is the stability beyond $\Delta G_{2}$. The same $kT$ that no longer protects the machine is the first that has to be paid for.

The free energy gained when the chain folded is of no help here. It went to the bath as heat, long before.

A single event can’t draw on more than one unit of fuel. So a structure that has to be undone in one step must satisfy

\begin{equation}\label{eq:ma:24}
\Delta G < A + \ln\frac{k_f}{r}
\end{equation}

With $A = 20$, $k_{f} = 10^{3}$ per second and an hour to wait, this is $35\,kT$, or 21 kcal/mol. Anything deeper has to be taken apart piece by piece, each piece within the reach of one unit of fuel. **What is held by many weak bonds can always be undone, and what is held by one strong bond may not be.** Double helices are opened one pair at a time.

Proteins have been designed with stabilities of 60 kcal/mol, or $100\,kT$. Nothing in the chemistry of proteins forbids it. But to a cell such a protein is no better than one of 10 kcal/mol, by \eqref{eq:ma:18}. It never opens, by \eqref{eq:ma:16}. And no single event can remove it, by \eqref{eq:ma:24}. **Marginal stability is not a defect of natural proteins. It is what a living state asks of its parts.** A part must be easy to replace, because everything in a growing cell is replaced.

How sequences come to have such stabilities, by selection against too much, by the drift of mutations towards too little, or by both, is taken up in Chapter \ref{ch:mu}.

## What machines answer {#sec:ma:10}

| Question | Answer in this chapter |
| --- | --- |
| What grows? | Nothing in the machine. It returns to itself each turn, and the cell makes more of it |
| What dissipates? | Each turn, $A - w$. Every slip, the whole of $A$ or of $w$, \eqref{eq:ma:3} |
| What decays? | The fold, at the rate $k_{u}$, and with it the chain |
| What crosses? | The load, held tightly on one side and loosely on the other, \eqref{eq:ma:9} |
| What could kill it? | Opening more often than it can fold again in time, \eqref{eq:ma:22} |
| What is inherited? | The machines present at division, and the list from which the rest are made |

: The questions, put to machines at work. {#tbl:answers-ma}

## Magnitudes {#sec:ma:11}

ATP in a cell gives up about $20\,kT$.

| Machine | Load per turn | Remark |
| --- | --- | --- |
| Kinesin, a motor that walks | $13.6\,kT$ at a stall force of 7 pN | One step of 8 nm for each ATP |
| Calcium pump of muscle | $13.8\,kT$ | Two ions for each ATP, raised about a thousandfold. By \eqref{eq:ma:9} its grip on each must weaken at least a thousandfold and at most about $e^{10}$, or 22,000 |
| EcoRI, which finds one site of 6 letters | A choice of 12 bits, or $8.3\,kT$ | It dissipates $12\,kT$, an efficiency of 69% |

: What machines lift, out of the 20 $kT$ of ATP. {#tbl:loads}

A chain of 300 units costs some 1,200 ATP to make, or $24{,}000\,kT$. Its fold is worth 10 or 15. In the budget of the cell, the fold is nothing. It matters because it has to be paid in one place, at one time.

How far real machines are from the bound \eqref{eq:ma:23} can be seen from ClpXP, a machine that pulls proteins apart. For a stable domain of titin it burns 500 to 600 ATP on the unfolding alone. Most of its pulls fail. Each is an attempt with one unit of fuel, and it succeeds when a thermal fluctuation meets it halfway.

## Problems {.unnumbered}

1. **The myosin motor.** Myosin walks along an actin filament in steps of length $L$. Each step forward burns one ATP, and each step backward makes one. A force $F$ pulls against the walk. It slows the forward steps and hastens the backward ones, so that their rates are $\alpha = \alpha_{0}e^{-F\delta/kT}$ and $\gamma = \gamma_{0}e^{F(L-\delta)/kT}$, where $\delta$ is the distance the motor has moved when it reaches the barrier. (a) Find the force $F_{m}$ at which the motor stands still, and show that it doesn’t depend on $\delta$. (b) Find the velocity as a function of $F/F_{m}$ for $\delta = L$ and for $\delta = 0$. Which motor keeps its speed better under load?
2. **Loose coupling.** A machine that slips a little has, near equilibrium, the flows $J_{f} = \mathcal{L}(A - qw)$ of fuel and $J_{l} = \mathcal{L}(qA - w)$ of load, where $q$ lies between 0 and 1 and measures how tightly the two are coupled. At what load does the lifting stop? Write the efficiency $J_{l}\,w/(J_{f}\,A)$ in terms of $x = w/A$, and show that at its greatest it equals $x^{2}$. What is it for $q = 0.9$?
3. **How many at once.** A pump that never slips raises $n$ ions in each turn, from the concentration $c_{o}$ to $c_{i}$. What is the greatest ratio $c_{i}/c_{o}$ it can hold, and by how much must its grip on each ion change? With $A = 20$, how many ions can be raised a thousandfold in one turn?
4. **A sticky product.** In Section \ref{sec:ma:5} the machine held what arrives and what leaves with the same grip. Let it now lose its substrate at the rate $r$ and release its product at the faster rate $re^{\eta}$, with arrival at the rate $a$ and work at the rate $k$ as before. Write $1/J$ as in \eqref{eq:ma:11}, and find the best $r$. What limits $\eta$?
5. **Slow lives.** By how much do the limits $\Delta G_{1}$ and $\Delta G_{2}$ of Section \ref{sec:ma:8} change if a cell divides once a day and not once an hour? A spore doesn’t divide at all. What stability do its proteins need, if they fold at $10^{3}$ per second and are to open less than once a year?
6. **Blunt choice.** A machine with $m$ moving parts chooses one letter out of four, and spends on it the least energy $P$ that \eqref{eq:ma:14} allows. How many parts has it if $P$ is just equal to the thermal energy of the parts, so that $\rho = 1$? Show that with more parts $P$ falls towards $\ln 4$, and say what is lost.

## Notes {.unnumbered}

The machine is a single molecule in a held bath, with every step reversible. Rates of work in Section \ref{sec:ma:5} are taken as one-way for simplicity, which supposes a strong drive. In Section \ref{sec:ma:7} an open chain either folds or is destroyed. Clumping and helpers of folding are left out, and so is damage to folded chains.

- The theory of coupled cycles is T. L. Hill’s. The treatment of a motor as a biased step with a load shared between forward and backward rates follows [Qian (1997)](https://pubmed.ncbi.nlm.nih.gov/17029900), [its continuation (2000)](https://pubmed.ncbi.nlm.nih.gov/10631478/) and [his paper on muscle (2008)](https://cdn.techscience.press/files/mcb/2008/v5n2/mcb.2008.005.107.pdf), on which Problem \ref{prob:ma:1} is based. The rates, the force $F_{m}$ and the case $\delta = L$ agree with the 2008 paper, which also treats $\delta = L/2$. The case $\delta = 0$ is added here.
- That an early barrier favours both power and efficiency was shown by [Schmiedl and Seifert](https://arxiv.org/abs/0801.3743). Equations \eqref{eq:ma:5} and \eqref{eq:ma:6} are simple limits of the same model.
- That a pump works by changing its affinity is an old idea, developed for the calcium pump by Jencks and others. Its cycle is reviewed by [Inesi and Tadini-Buoninsegni](https://pmc.ncbi.nlm.nih.gov/articles/PMC3972395). The thousandfold gradient is from [Tran and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC2717298).
- An optimum between binding too weakly and too strongly is known in catalysis as Sabatier’s principle.
- Section \ref{sec:ma:6} follows Schneider’s theory of molecular machines, [parts I](https://doi.org/10.1016/s0022-5193(05)80466-7) [and II](https://doi.org/10.1016/s0022-5193(05)80467-9), and [his account of the 70% efficiency](https://pmc.ncbi.nlm.nih.gov/articles/PMC2952855), where the numbers for EcoRI and for rhodopsin (66%) are given. The derivation of \eqref{eq:ma:14} counts volumes only. That the bound can be approached is Shannon’s theorem.
- Sections \ref{sec:ma:7} to \ref{sec:ma:9} build on [Brisendine and Koder (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856154), “Fast, cheap and out of control”. That paper argued from the great stability of designed proteins that natural ones are held to marginal stability by selection as well as by drift. It gave three reasons, the amounts held, the time to open and the cost of removal. Equation \eqref{eq:ma:18} without growth is its relation for the amount of protein, and the figures of 5 to 10 and 60 kcal/mol are quoted there.
- Balances of making, folding and destroying proteins have been used by [Bershtein and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC3545112) to explain the growth of mutant bacteria, and by [Kepp and Dasmeh](https://pmc.ncbi.nlm.nih.gov/articles/PMC3938754) to derive a selection for stability from the cost of turnover. The limits \eqref{eq:ma:20} to \eqref{eq:ma:24}, with growth as the clock, were not found in this form in a short search. No claim of priority is made.
- Too much stability has been seen to do harm. In the enzyme adenylate kinase it [strengthens inhibition by the substrate and lowers fitness](https://pmc.ncbi.nlm.nih.gov/articles/PMC6561296).
- The stall force of kinesin, 7 to 8 pN, is from [Shen and Zhang](https://pmc.ncbi.nlm.nih.gov/articles/PMC9117889). The cost of unfolding titin is from [work on ClpXP](https://pmc.ncbi.nlm.nih.gov/articles/PMC547888). [Single-molecule experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3108460) suggest that most attempts fail. The energy of ATP, four ATP for each unit of chain, and the range of folding rates are the usual round figures.
- Equations \eqref{eq:ma:1}, \eqref{eq:ma:3} and \eqref{eq:ma:8} were tested on random machines, \eqref{eq:ma:11} and \eqref{eq:ma:17} on random rates, and \eqref{eq:ma:17} also by following 40,000 single chains. Figure \ref{fig:grip-and-stability} is computed.

## Solutions {.unnumbered}

**1. The myosin motor.** (a) The motor stands still when $\alpha = \gamma$, that is, when $F_{m}L = kT\,\ln(\alpha_{0}/\gamma_{0})$. Without load the ratio of forward to backward steps is fixed by the fuel, so

\begin{equation*}
F_m L = kT\,\ln\frac{\alpha_0}{\gamma_0} = \Delta\mu_0 + kT\,\ln\frac{[\text{ATP}]}{[\text{ADP}][\text{P}_i]}
\end{equation*}

with $\Delta\mu_{0}$ the value at unit concentrations. The barrier has dropped out. The force at rest is a matter of thermodynamics alone, and rises with the logarithm of the ATP. At chemical equilibrium it is zero.

(b) The velocity is $v = L(\alpha - \gamma)$. Write $f = F/F_{m}$ and $c = \gamma_{0}/\alpha_{0} = e^{-F_{m}L/kT}$, which is small when the fuel is strong. In units of the velocity without load,

\begin{equation*}
\frac{v}{v_0} = \frac{c^{f} - c}{1-c} \;\; (\delta = L), \qquad \frac{v}{v_0} = \frac{1 - c^{\,1-f}}{1-c} \;\; (\delta = 0)
\end{equation*}

The first falls off exponentially, and most of the speed is gone long before the motor stands still. The second stays near one until the load is close to $F_{m}$, and then drops sharply. The two motors have the same fuel, the same step and the same force at rest. They differ only in where the barrier lies. The one that meets its load after the barrier keeps its speed better. This is the model of Section \ref{sec:ma:3} with $\theta = \delta/L$. For $F_{m}L = 10\,kT$ the greatest power comes at a load of $7.8\,kT$ for $\delta = 0$, and of $1.0\,kT$ for $\delta = L$.

A muscle that holds a weight without moving it still burns ATP. The motor of this problem would not, since it burns only when it steps. A real one must also have the second kind of cycle of Section \ref{sec:ma:2}, in which fuel is burned and nothing is raised.

**2. Loose coupling.** Let $x = w/A$. The efficiency is

\begin{equation*}
\eta = \frac{J_l\,w}{J_f\,A} = \frac{x\,(q - x)}{1 - qx}
\end{equation*}

The lifting stops at $w = qA$, that is, at $x = q$, and there the efficiency is zero, as it is at $x = 0$. Setting the derivative to zero gives $qx^{2} - 2x + q = 0$, so $x = (1 - \sqrt{1 - q^{2}})/q$. The same condition can be written $q - x = x(1 - qx)$, and the efficiency is then $x^{2}$ itself. For $q = 0.9$ the best $x$ is 0.63 and the efficiency is 39%. A coupling that is nine tenths perfect loses more than half of the work.

**3. How many at once.** Raising $n$ ions costs $n\,\ln(c_{i}/c_{o})$, which can’t exceed $A$. The greatest ratio is $e^{A/n}$. By \eqref{eq:ma:9}, applied to all $n$ together, the grip on each ion must change by at least $\ln(c_{i}/c_{o})$ and by at most $A/n$. A thousandfold is $6.9\,kT$ for each ion, so that $A = 20$ suffices for two and falls just short of three, which need 20.7. A pump may be built for many ions or for a steep gradient, but not for both.

**4. A sticky product.** Let $r$ be the rate of losing substrate and $re^{\eta}$ that of releasing product. Then

\begin{equation*}
\frac1J = \frac1a + \frac1k + \frac{r}{ak} + \frac{e^{-\eta}}{r}
\end{equation*}

The last two terms are least when $r = \sqrt{ak e^{-\eta}}$, and then

\begin{equation*}
\frac1J = \frac1a + \frac1k + \frac{2\,e^{-\eta/2}}{\sqrt{ak}}
\end{equation*}

The time lost to the compromise falls as $e^{-\eta/2}$, and for large $\eta$ only arrival and work remain. The looser grip has to be paid for in the step that does the work. Bound substrate turns into bound product, and if the product is held more weakly by $\eta$, this step gives up less free energy by $\eta$. The step must still run forward, so $\eta$ can’t exceed the free energy that the bound reaction would have given with equal grips. A machine that spends its drive on loosening its grip is doing within one turn what the pump of Section \ref{sec:ma:4} does with its two shapes.

**5. Slow lives.** Both limits contain $-\ln \lambda$. If $\lambda$ is 24 times smaller, both rise by $\ln 24 = 3.2\,kT$, or 1.9 kcal/mol. The window moves up and keeps its width, $\ln(k_{f}/d)$. In a spore nothing is diluted and nothing is made. A protein that folds at $10^{3}$ per second opens less than once a year if

\begin{equation*}
\Delta G > \ln\big(10^3 \times 3.2\times10^7\big) = 24
\end{equation*}

in units of $kT$, or about 14 kcal/mol. The longer a cell means to stand still, the more firmly its parts must be built. By \eqref{eq:ma:23} they will also cost more to clear away when it wakes, unless there is time to wait.

**6. Blunt choice.** One letter out of four is $\ln 4$. With $\rho = 1$, \eqref{eq:ma:14} gives $m\,\ln 2 \ge \ln 4$, so $m = 2$. The machine then dissipates $P = N = m = 2\,kT$, against the bound $\ln 4 = 1.39$. With $m$ parts, $\ln 4 = m\,\ln(1 + \rho)$, and the energy is

\begin{equation*}
P = m\,\rho = m\,\big(4^{1/m} - 1\big)
\end{equation*}

which falls towards $\ln 4$ as $m$ grows. For $m = 10$ it is 1.49. But $\rho$ is then 0.15, and the energy put into the choice is lost in the noise of ten moving parts. The states before and after the choice overlap, and the machine can’t be relied on to stay chosen. Cheapness is bought with blurring.
