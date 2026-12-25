# The cycle {#ch:cy}

Part One had a symmetry to work with. A cell grows, and growth returns it to itself, enlarged. The large molecules inside it don't grow. An enzyme takes hold of something, changes it, lets go, and is then exactly what it was. **A cell comes back to itself doubled. A machine comes back to itself single, and it is the world around it that has moved on.** This chapter shows how much follows from that return alone. The theory is that of T. L. Hill and of Hong Qian, whose treatment is followed here.

The states, events and rates are those of Chapter \ref{ch:me}. Free energies are in units of $kT$.

## What a machine returns to {#sec:cy:1}

A **machine** is a molecule that takes part in events and is not used up by them. It has a number of states, $i = 1$, …, $N$: empty, holding its substrate, holding its product, bent one way or the other. In the simplest case the states form a ring, and the machine goes round it. Once round is a **turn**. Step $i$ leads from state $i$ to the next with rate $k_{i}^{+}$, and back with rate $k_{i}^{-}$.

The bath of a machine is the inside of the cell. In steady growth every concentration there is constant, so the machine has what the cell itself was given in Part One, surroundings that are held.

After a turn the machine is as it was, but one molecule of substrate has gone from the bath and one of product has come. To describe machine and bath together, count the net turns $n$ as well as the state. The free energy of the whole is then

\begin{equation}\label{eq:cy:1}
G(i,n) = G_i - n\,A
\end{equation}

The picture is a staircase that repeats for ever (Figure \ref{fig:staircase}), each flight like the last and lower by $A$. The rates depend on $i$ and not on $n$. **The symmetry of a machine is that nothing about it changes when $n$ goes up by one.** A cell has a symmetry under a shift in time combined with a change of scale. A machine has one under a shift by a turn combined with a fall in the free energy of its bath.

![Left: the ring of states of a machine that turns $S$ into $P$. Right: the free energy of the machine and its bath together over three turns, with the barriers between states drawn in. Each flight is like the last and lower by $A$.](figures/staircase.pdf){#fig:staircase}

The ratio of each rate to its reverse is fixed by the free energy the step gives up. In the product over a whole turn, everything that belongs to the machine cancels:

\begin{equation}\label{eq:cy:2}
A = \ln\frac{\Pi_+}{\Pi_-}, \qquad \Pi_\pm = \prod_{i=1}^{N} k_i^{\pm}
\end{equation}

For a machine that turns $S$ into $P$, the drive is $A = \mu_{S} - \mu_{P}$. It vanishes when the two are at equilibrium with one another.

The depths $G_{i}$ of the states, the energy that holds the molecule in its shape and the strength with which it grips its substrate are all absent from $A$. A machine that binds its substrate more tightly gains on that step and pays the gain back, to the last $kT$, when it lets go. **Nothing a machine is made of can drive it.** The drive belongs to the bath, and the bath is kept by the cell.

## A coin and a clock {#sec:cy:2}

Watch one machine from the moment it is in some state, until it has made one net turn, forward or backward. How often is the turn forward, and how long does each kind take?

Split the history in two. At first the machine wanders out and comes back to its starting state, any number of times. Then it leaves for the last time and goes round. The wandering is the same whichever way the turn ends. The final passage forward, read backwards in time, is a final passage backward. It visits the same states and waits the same times in them, and each step is replaced by its reverse. By \eqref{eq:cy:2} the two passages differ in probability by the factor $e^{A}$, and the waiting times don't come into it. Let $f_{+}(t)$ and $f_{-}(t)$ be the probabilities, per unit time, that the turn is completed at time $t$ in one direction or the other. Then for every $t$

\begin{equation}\label{eq:cy:3}
\frac{f_+(t)}{f_-(t)} = e^{A}
\end{equation}

**A turn against the drive takes no longer than a turn with it. It is only rarer.** Both directions have the same distribution of times, down to the last detail. This is the result of Qian and Xie.

A machine is therefore two independent things. One is a **coin**, which decides the direction of each turn and falls forward or backward with probability

\begin{equation}\label{eq:cy:4}
p_\pm = \frac{e^{\pm A/2}}{2\cosh(A/2)}
\end{equation}

The other is a **clock**, which decides when the turn is complete and knows nothing of the coin. The bias of the coin depends on the drive alone and is set by the bath. The molecule has a say only in the clock.

![Left: three machines with the same mean time per turn and drives of 0, 1 and $4\,kT$. Right: how long the turns take, for a drive of $2\,kT$. Curves are exact and points are 200,000 simulated turns. The two curves differ by the factor $e^{2}$ at every time.](figures/clock-and-coin.pdf){#fig:clock-and-coin}

If a chance event of a given kind is made faster in both directions, as every catalyst must do, the clock runs faster and the coin stays as it was. That an enzyme can't choose which way a reaction goes is a statement about the coin.

## The symmetry of the count {#sec:cy:3}

Let the machine run for a time $t$, counting from a moment when it is in the starting state, and let $n$ be the number of net turns it has completed. For a given number of turns of either kind, the clock contributes the same factor to every sequence of directions. Hence, at all times and without approximation,

\begin{equation}\label{eq:cy:5}
\frac{P(n,t)}{P(-n,t)} = e^{\,nA}
\end{equation}

This is the fluctuation theorem in its most familiar form. In Part One it was not available. A gain and a loss of equal size could not be compared there, because a growing lump is no longer the same after a step (Problem \ref{prob:tt:1}). A machine is the same after a turn, so for machines the familiar form holds.

The form that growth does obey holds here as well. Weight each history by $e^{-\chi\sigma}$, where $\sigma = nA$ is what it has dissipated in its turns. Let $\Lambda(\chi)$ be the rate at which the weighted total grows. It is an eigenvalue of the rates of the ring, with the step that closes the ring weighted by $e^{\mp\chi A}$. In the determinant that fixes the eigenvalues, $\chi$ can enter only through products that go right round. There are two of these, $\Pi_{+}$ and $\Pi_{-}$, so that

\begin{equation}\label{eq:cy:6}
Q(\Lambda) = \Pi_+e^{-\chi A} + \Pi_-e^{\chi A} = 2\sqrt{\Pi_+\Pi_-}\,\cosh\!\big[A(\chi-\tfrac12)\big]
\end{equation}

where $Q$ is a polynomial of degree $N$ that doesn't contain $\chi$. The coin is on the right of this equation and the clock is on the left. The right side is unchanged when $\chi$ is replaced by $1 - \chi$. Hence so is $\Lambda$:

\begin{equation}\label{eq:cy:7}
\Lambda(\chi) = \Lambda(1-\chi), \qquad \Lambda(0) = 0
\end{equation}

The first of these is the law found for dividing cells, letter for letter. The second is the difference between the two. For a cell $\Lambda(0)$ is $\lambda$, the growth rate. A machine doesn't multiply, and its growth rate is zero.

The polynomial also says what the clock does. If a machine may be lost at any moment, at the rate $\gamma$, the chance that it completes a turn first is $Q(0)/Q(\gamma)$. For small $\gamma$ this is $1 - \gamma\tau$, where $\tau$ is the mean time of a turn.

## The rate of turning {#sec:cy:4}

The slope of $\Lambda$ at $\chi = 0$ gives the mean rate of dissipation, which is $A$ times the number of net turns per unit time, $J$. From \eqref{eq:cy:6},

\begin{equation}\label{eq:cy:8}
J = \frac{\Pi_+ - \Pi_-}{\Sigma} = \frac{\tanh(A/2)}{\tau}, \qquad \Sigma = Q'(0)
\end{equation}

$\Sigma$ is a sum of $N^{2}$ products of $N - 1$ rates. Each product is a way of leading every state into one of them without closing the ring. The numerator is the coin's. All the detail of the mechanism is in the denominator.

Now let $S$ enter the ring at one step and $P$ at another. The rate of binding is proportional to the concentration $c_{S}$ or $c_{P}$. If the other steps don't involve them, $\Sigma$ is linear in each, and if the binding of one excludes the other it has no term in their product. Then \eqref{eq:cy:8} can only take the form

\begin{equation}\label{eq:cy:9}
J = \frac{k_S\,c_S/K_S \;-\; k_P\,c_P/K_P}{1 + c_S/K_S + c_P/K_P}
\end{equation}

This is the equation of Michaelis and Menten, with the reverse reaction kept. The number of states in the ring has disappeared. It affects only the four constants, and these aren't independent. $J$ must vanish at equilibrium, where $c_{P}/c_{S}$ is the equilibrium constant $K_{\mathrm{eq}}$, so

\begin{equation}\label{eq:cy:10}
\frac{k_S\,K_P}{k_P\,K_S} = K_{\rm eq}
\end{equation}

This is Haldane's relation. The right side has nothing to do with the enzyme. Evolution may change any three of the constants, and the fourth follows.

With \eqref{eq:cy:10}, the rate separates into three factors:

\begin{equation}\label{eq:cy:11}
J = k_S \;\times\; \frac{c_S/K_S}{1 + c_S/K_S + c_P/K_P} \;\times\; \big(1-e^{-A}\big)
\end{equation}

They are the greatest speed, the extent to which substrate fills the machines, and the excess of forward turns over backward ones. The last is the factor that stood in front of the rate of building in the least cell. It is 63% for a drive of $1\,kT$, 95% for $3\,kT$ and 99.3% for $5\,kT$. **The first few $kT$ buy nearly all the speed that can be bought.** Near equilibrium $J$ is proportional to $A$, and an enzyme passes many molecules both ways for each one it gains.

## A good clock must be paid for {#sec:cy:5}

Two machines with the same $J$ may differ in how evenly they turn. Let the variance of $n$ grow as $FJt$. For events that come at random $F$ is one, and for a perfect clock with no backward turns it is zero. Let $c^{2}$ be the variance of the time of one turn, divided by the square of its mean. The coin and the clock each contribute:

\begin{equation}\label{eq:cy:12}
F = \coth\frac A2 - (1-c^2)\tanh\frac A2
\end{equation}

The drive limits the evenness. For a ring of $N$ states,

\begin{equation}\label{eq:cy:13}
F \;\ge\; \frac1N\coth\frac{A}{2N} \;\ge\; \frac2A
\end{equation}

The first bound is reached when all steps are alike. When the drive is strong it becomes $F \ge 1/N$, so that a machine more regular than $1/N$ has more than $N$ states. In this way the unevenness of its turning shows states that can't be seen. When the number of states is large only the drive is left, and $F$ can't be less than $2/A$.

The count $n$ over a long time has the relative error $\varepsilon$, with $\varepsilon^{2} = F/n$. By \eqref{eq:cy:13}, the free energy spent on a count obeys

\begin{equation}\label{eq:cy:14}
n\,A \;\ge\; \frac{2}{\varepsilon^2}
\end{equation}

**Precision has a price, and the price doesn't depend on the mechanism.** An error of one per cent costs at least $20{,}000\,kT$.

The figure looks absurd until one sees what it pays for. It is the sum over the whole count and not the cost of a turn. Events that come at random must be counted 10,000 times to reach one per cent, because the error falls only as $1/\sqrt{n}$. A machine of many steps, driven by ATP at $18\,kT$ a turn, is more even than chance and can do it in about 1,100 turns. To a cell this is cheap. A bacterium spends some $10^{10}$ ATP on each division, about ten million times as much.

Near equilibrium there is no good clock at all. From \eqref{eq:cy:12} and \eqref{eq:cy:13}, $c^{2}$ is then at least $\tfrac23$, however many states the machine has.

## Sharing out the push {#sec:cy:6}

What can a molecule do to turn faster? It can't alter $A$. It can alter where along the ring $A$ is spent. Let $x_{i}$ be the free energy dissipated at step $i$, so that the $x_{i}$ add up to $A$, and let $p_{i}$ be the share of its time that the machine spends in state $i$. Each step passes the same net flow, $J = k_{i}^{+}p_{i}(1 - e^{-x_{i}})$. The shares $p_{i}$ add up to one, so

\begin{equation}\label{eq:cy:15}
\frac1J = \sum_i \frac{1}{k_i^+\,\big(1-e^{-x_i}\big)}, \qquad \sum_i x_i = A
\end{equation}

Suppose the forward rates are already as great as they can be, limited for instance by diffusion, and only the depths of the states can still be changed. The depths move push from one step to another. The turning is fastest when

\begin{equation}\label{eq:cy:16}
\sinh\frac{x_i}{2} \;\propto\; \frac{1}{\sqrt{k_i^+}}, \qquad\text{and for small } A \qquad J = \frac{A}{\big(\sum_i 1/\sqrt{k_i^+}\big)^2}
\end{equation}

**The slowest step should be given the most push.** A deep state spoils this. It makes the step into it steep and the step out of it shallow, and the machine spends its time in the hole. To grip well and to let go are two demands on one energy, a theme of Chapter \ref{ch:ma}.

The sum of inverse square roots has been met before. The best rate of building of the least cell was $(1/\sqrt{p} + 1/\sqrt{k})^{-2}$, where matter was shared between membrane and machines. The likeness is exact for a chain of enzymes that hold their substrates. Let enzyme $i$ be present in the amount $E_{i}$ and dissipate $x_{i}$. The flux through the chain is $j = E_{i}k_{i}(1 - e^{-x_{i}})$ for each $i$, and if the total $E$ is fixed, $E/j$ is given by the right side of \eqref{eq:cy:15}. **An enzyme shares its time among its states as a cell shares its protein among its enzymes, and both solve the same equation.**

## What else a drive can buy {#sec:cy:7}

A machine need not make or move anything to be of use. Let a protein have two forms, 1 and 2. An enzyme present in the amount a takes it from 1 to 2 with rate $ak_{1}$ and back with rate $ak_{1}'$. A second enzyme, in the amount $b$, takes it from 2 to 1 with rate $bk_{2}$ and back with rate $bk_{2}'$. In cells the first commonly puts a phosphate on, taken from ATP, and the second takes it off again. The protein goes round a ring of two states, and what matters is not how often it turns but where it stands. The ratio of the two forms is

\begin{equation}\label{eq:cy:17}
R = \frac{a\,k_1 + b\,k_2'}{a\,k_1' + b\,k_2}
\end{equation}

As $a$ is raised from nothing to a great excess, $R$ goes from $k_{2}'/k_{2}$ to $k_{1}/k_{1}'$. Divide the second by the first:

\begin{equation}\label{eq:cy:18}
\frac{R_{\max}}{R_{\min}} = \frac{k_1k_2}{k_1'k_2'} = e^{A}, \qquad \frac{\partial\ln R}{\partial\ln a} \;\le\; \tanh\frac A4
\end{equation}

**The range of the switch is the exponential of the drive.** At equilibrium the range is one. The enzymes may be present in any amounts and the protein won't take notice, because catalysts don't move an equilibrium. With a drive the ratio of the forms reports the amount of an enzyme, and the cell can use it as a signal.

Nothing is accomplished in the ordinary sense. The phosphate goes on and comes off, and free energy is dissipated at the rate $JA$ for as long as the switch is kept ready. A cell that stands still was found in Part One to spend its food in the same way. The purpose of the expense is to hold matter where equilibrium would not have it.

## What a turn is worth {#sec:cy:8}

So far the return of the machine has served as well as the growth of the cell. Now to where the likeness ends.

A cell has prospects. In the equation $Ln = \lambda n$ the left eigenvector $v$ says how many descendants each state will leave, and it differs from state to state. For a machine, probability is conserved, the columns of $L$ add up to zero, and the left eigenvector with eigenvalue zero is

\begin{equation}\label{eq:cy:19}
v = (1, 1, \dots, 1)
\end{equation}

**To the machine, no state is better than another.** Nor does it matter to the machine whether it turns quickly, slowly or backwards. A cell that grows faster becomes more numerous, whereas an enzyme that turns faster doesn't. There is nothing within the molecule from which a purpose could be read. A theory of machines that looks for one there will not find it.

The worth comes from the cell. Let $V(z)$ be the prospects of a cell with contents $z$, as in Chapter \ref{ch:gs}, and let $u$ be the worth of one turn: the worth $\partial V/\partial z$ of the products, less that of the substrates. A cell with one more machine gains $J$ turns per unit time, for as long as the machine stays. It leaves by breaking, at the rate $d$, and by dilution, at the rate $\lambda$. Since $\nabla V$ is the left eigenvector of the growing state,

\begin{equation}\label{eq:cy:20}
(\lambda + d)\,\frac{\partial V}{\partial z_E} = J\,u
\end{equation}

where $E$ stands for the machine, which is assumed to act on its own step only and to take up negligible room. **A machine is worth what its turns are worth, summed over its stay.** The number of these turns is $J/(\lambda + d)$, and it must repay what the machine cost to make.

Two ledgers are kept for each turn. The bath gives up $A$, which is positive in the direction of turning whatever is made. The cell receives $u$, which may have either sign. A turn that wastes a needed substance costs the bath the same as one that builds. The first ledger is physics and can be drawn up for the molecule by itself. **The second exists only when the molecule is in a cell.**

Multiply \eqref{eq:cy:20} by the amount of the machine, $z_{E}$. The product $z_{E}\,J u$ is the control of its step over growth, in the sense of Chapter \ref{ch:cg}. If $C$ is its share of the control,

\begin{equation}\label{eq:cy:21}
C = \frac{\lambda + d}{\lambda}\;z_E\frac{\partial V}{\partial z_E}
\end{equation}

For machines that last, $d = 0$, and the share of control is equal to the share of the cell's worth that the machine holds.

This suggests how to question a large molecule. How it works has as many answers as it has atoms. What one turn does, what the turn costs the bath and what it is worth to the cell have one answer each.

## Where the return is not perfect {#sec:cy:9}

The symmetry of \eqref{eq:cy:1} is as good as the return, and it can fail in several ways.

*More than one cycle.* If the states form a network and not a ring, there are several independent ways of coming back, each with its own count and its own drive. The theorem \eqref{eq:cy:5} becomes, at long times,

\begin{equation}\label{eq:cy:22}
\frac{P(n_1, n_2, \dots)}{P(-n_1, -n_2, \dots)} \;\sim\; e^{\,n_1A_1 + n_2A_2 + \dots}
\end{equation}

Only the sum in the exponent must be positive on average. One cycle can be made to run backwards by another. Pumps and motors do this, and they are the subject of Chapter \ref{ch:ma}. Equation \eqref{eq:cy:3} still holds for each cycle by itself, if a turn is counted whenever the machine closes that cycle, and other loops closed on the way are struck out.

*Memory.* A molecule may change slowly into another form that turns at another speed, or be damaged by its own work. Then it isn't the same after a turn, unless the slow form is counted as part of the state. A state is what must be known to give the rates, here as in Part One.

*Loss.* The machine is made, stays for a time and is lost. The chance that it is lost in the middle of a turn is about $(\lambda + d)\tau$, which is of order $10^{-5}$ for a typical enzyme. Over one turn the return is almost perfect. Over a generation it isn't a return at all, since the machine has a life of its own, in which it is folded, used and broken.

*The bath.* A machine changes its bath, and only the flows through the cell restore it. The drive $A$ is held because the cell grows. **When a cell dies its drives run down to zero one after another, and its enzymes, all still perfect, turn as often one way as the other.**

## Cell and machine {#sec:cy:10}

|  | Cell | Machine |
| --- | --- | --- |
| Returns to itself | Enlarged | Single, with its bath changed |
| Symmetry | A shift in time is a change of scale | A shift by one turn is a fall $A$ in the free energy of the bath |
| Leading eigenvalue | $\lambda$ | 0 |
| Right eigenvector | The population, or the contents | The share of time in each state |
| Left eigenvector | Prospects | 1 for every state |
| Fluctuation theorem | For counts of descendants | For counts of turns, also in the form \eqref{eq:cy:5} |
| Second law, per return | Food worth at least one new cell | $A \ge 0$ in the direction of turning |
| Worth | Its own descendants | What its turns bring the cell |

: Cell and machine compared. {#tbl:cell-and-machine}

The questions of Part One can be put to a machine too:

| Question | Answer in this chapter |
| --- | --- |
| What grows? | Not the machine. The count of its turns does, at the rate \eqref{eq:cy:8} |
| What dissipates? | Each turn, by $A$ |
| What decays? | The machine as a whole, at the rate $d$ |
| What crosses the boundary? | Substrate and product, between the bath and the machine's grip |
| What could kill it? | Breaking. Loss of the drive only brings it to rest |
| What is inherited? | Nothing, by the machine itself. Its design is inherited by the cell, as a sequence |

: The questions, put to a machine. {#tbl:answers-cy}

## Magnitudes {#sec:cy:11}

| Quantity | Size |
| --- | --- |
| Turns of a typical enzyme at its greatest speed | about 10 per second |
| Turns of carbonic anhydrase | $6 \times 10^{5}$ per second |
| Mean stay of a lasting machine in a cell dividing once an hour, $1/\lambda$ | 5,200 s |
| Turns of the typical enzyme in its stay | up to $5 \times 10^{4}$ |
| Drive from ATP, *E. coli* growing without oxygen | 46.5 kJ/mol, or $18\,kT$ |
| Chance that a turn driven by it goes backward | $1.5 \times 10^{-8}$ |
| Range of a switch driven by it, $e^{A}$ | $7 \times 10^{7}$ |
| Time for a ribosome to add as many amino acids as it contains | about 8 minutes |

: Magnitudes for the cycle. {#tbl:magnitudes-cy}

At ten turns a second, an enzyme driven by ATP would go backward once in some eleven weeks. Most of metabolism isn't driven so hard. In the breakdown of glucose, over the stretch of steps from its first phosphate ester to pyruvate, the total is some $18\,kT$. In several organisms the step catalysed by phosphofructokinase takes between 5 and $10\,kT$ and that by pyruvate kinase between 1.5 and 4. The isomerase of the triose phosphates works closest to equilibrium. Such an enzyme makes many turns backward, and \eqref{eq:cy:3} could be seen in it.

## Problems {.unnumbered}

1. **Two states.** An enzyme is either empty or occupied. An empty one becomes occupied by binding $S$, at the rate $k_{1}c_{S}$, or by binding $P$, at the rate $k_{2}'c_{P}$. An occupied one becomes empty by releasing $S$, at the rate $k_{1}'$, or $P$, at the rate $k_{2}$. Find the share of its time that it is occupied, and from it the net rate $J$ at which $P$ is made. Read off the four constants of \eqref{eq:cy:9} and check \eqref{eq:cy:10}.
2. **Losing ground.** Treat a machine as the coin of \eqref{eq:cy:4}: each turn is forward with probability $p_{+}$ or backward with probability $p_{-}$, whatever came before. Show that it is ever one turn behind its starting point with probability $e^{-A}$, and ever $m$ turns behind with probability $e^{-mA}$. Find the mean of its greatest retreat, and show that the free energy given back to the bath in that retreat, $A$ for each turn, is on average less than one $kT$.
3. **Counting hidden states.** In each turn a machine passes through $N$ steps in a fixed order. No step is ever reversed, and step $i$ takes a random time with mean $1/k_{i}$ and variance $1/k_{i}^{2}$, independently of the others. Then $F = c^{2}$. Show that $F \ge 1/N$, with equality when all the rates are equal. An enzyme of this kind is found to have $F = 0.22$. At least how many steps does it have?
4. **An hourglass.** A cell measures a time by counting the turns of a machine whose drive is $A = 18$, that of ATP. The count is to have a relative error of 1%. Use \eqref{eq:cy:14} to find the least number of turns. How many are needed if the machine is a ring of three states, for which \eqref{eq:cy:13} gives a stronger bound on $F$?
5. **A machine that makes itself.** A machine is built of $m$ units. Each of its turns adds one unit to a new machine of the same kind, so a turn is worth $1/m$ of a machine. Units come from food, which has no worth of its own. Show from \eqref{eq:cy:20} that $\lambda + d = J/m$. How many copies of itself does a machine make during its mean stay, $1/(\lambda + d)$? How many does it make before it breaks, if dilution is left out and the stay is $1/d$?

## Notes {.unnumbered}

The chapter assumes that the bath of the machine is held and dilute, that machines are independent, and, except in Section \ref{sec:cy:9}, that the states form a single ring.

- The theory of cycles in the steady state is due to T. L. Hill. Its development into a thermodynamics of single molecules and open systems is largely Qian's. His [review of cycle kinetics and motors](https://scilit.com/publications/3bc4864adc3911d88ae21e23f062cfa8) proposes the driven cycle as a paradigm for the physics of living matter.
- Equation \eqref{eq:cy:3}, and \eqref{eq:cy:5} with its equality for averages, are from [Qian and Xie](https://arxiv.org/abs/cond-mat/0507659). [Ge](https://ar5iv.arxiv.org/html/0904.2255) treats the ring of $n$ steps. "Coin" and "clock" are words of this chapter for their result. The extension of \eqref{eq:cy:3} to each of several cycles is due to [Jia, Jiang and Qian](https://arxiv.org/pdf/1407.1263).
- That the ratio of forward to backward flux is $e^{A}$ is discussed by Beard and Qian. [Noor and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC3930492/) use it to find where pathways are short of drive.
- The two bounds of \eqref{eq:cy:13} were conjectured by Barato and Seifert. The second was proved by Gingrich and co-workers, and the first by [Pietzonka, Barato and Seifert](https://arxiv.org/pdf/1605.07542). They are quoted here and not derived. The special case of Problem \ref{prob:cy:3} is elementary.
- The separation \eqref{eq:cy:11}, and the sharing of protein along a pathway with this factor in it, are treated by [Noor and co-workers](https://arxiv.org/pdf/1604.00167). For a pathway of saturated enzymes, the best shares, with both limits, are in [a study of unbranched pathways](https://pmc.ncbi.nlm.nih.gov/articles/PMC10853694/). For the steps of a single machine, with other assumptions about which rates can change, the question is treated by [Brown and Sivak](https://arxiv.org/pdf/1703.05283). Control theory has been [applied to one enzyme](https://pubmed.ncbi.nlm.nih.gov/7947961/) as well. That the two problems of sharing are one equation follows at once, but it was not found stated in a short search. No claim of priority is made.
- That the drive limits the sensitivity of the switch of Section \ref{sec:cy:7} was shown by [Qian](https://arxiv.org/abs/physics/0207049). The bound $\tanh(A/4)$ is from [Owen, Gingrich and Horowitz](https://arxiv.org/pdf/1905.07449). Here the two enzymes are taken to be unsaturated.
- The result of Problem \ref{prob:cy:2} belongs to a general law for the lowest value reached by the entropy production, due to [Neri, Roldán and Jülicher](https://ar5iv.labs.arxiv.org/html/1604.04159).
- Turnover numbers: [median of all enzymes](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=111411), [carbonic anhydrase](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=105086). The [drive from ATP](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=101964) is from Tran and Unden. The free energies in the breakdown of glucose are from [Park and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC4912430). $kT$ is taken at 37 °C. A ribosome of *E. coli* has [7,459 amino acids](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=101175), and the time assumes 15 added per second, as in Chapter \ref{ch:gs}.
- Equations \eqref{eq:cy:3}, \eqref{eq:cy:6}, \eqref{eq:cy:8}, \eqref{eq:cy:12} and \eqref{eq:cy:13} were tested on 2,000 random rings of two to six states, \eqref{eq:cy:15} on 300 more, \eqref{eq:cy:16} on one ring of three states at three drives, and \eqref{eq:cy:18} on 300 random switches. Equations \eqref{eq:cy:20} and \eqref{eq:cy:21} were tested on a growing cell with five kinds of content and a reversible enzyme.

## Solutions {.unnumbered}

**1. Two states.** Let $p$ be the share of its time that the enzyme is occupied. In the steady state it is filled as often as it is emptied:

\begin{equation*}
(1-p)\,(k_1c_S + k_2'c_P) = p\,(k_1' + k_2), \qquad p = \frac{k_1c_S + k_2'c_P}{k_1c_S + k_2'c_P + k_1' + k_2}
\end{equation*}

$P$ is released at the rate $k_{2}p$ and taken up again at the rate $k_{2}'c_{P}(1 - p)$. The difference is $J$. Two of the products cancel, and

\begin{equation*}
J = \frac{k_1k_2\,c_S - k_1'k_2'\,c_P}{k_1c_S + k_2'c_P + k_1' + k_2}
\end{equation*}

This is \eqref{eq:cy:8}, with $\Pi_{+}$ and $\Pi_{-}$ above and $\Sigma$ below. Divide above and below by $k_{1}' + k_{2}$ and compare with \eqref{eq:cy:9}:

\begin{equation*}
k_S = k_2, \qquad K_S = \frac{k_1'+k_2}{k_1}, \qquad k_P = k_1', \qquad K_P = \frac{k_1'+k_2}{k_2'}
\end{equation*}

Hence $k_{S}\,K_{P}/(k_{P}\,K_{S}) = k_{1}k_{2}/(k_{1}'k_{2}')$, which is the value of $c_{P}/c_{S}$ at which $J$ vanishes, as \eqref{eq:cy:10} requires. Neither greatest speed is a property of binding. Each is the rate at which the enzyme lets go.

**2. Losing ground.** Only the coin matters. Let $r$ be the probability of ever being one turn behind. Either the first turn is backward, or it is forward and the machine must then lose two turns, one after the other:

\begin{equation*}
r = p_- + p_+\,r^2, \qquad (r-1)(p_+\,r - p_-) = 0
\end{equation*}

For $A > 0$ the root wanted is $r = p_{-}/p_{+} = e^{-A}$. To fall $m$ behind, the machine must fall one behind $m$ times in succession, with probability $e^{-mA}$. The mean of the greatest retreat $M$ is the sum of these over $m \ge 1$:

\begin{equation*}
\langle M\rangle = \frac{1}{e^{A}-1}
\end{equation*}

It is Planck's formula for the mean number of quanta in an oscillator, since both are the mean of a whole number whose probability falls by the same factor at each step. The free energy returned to the bath at the lowest point is on average $A/(e^{A} - 1)$, which is less than one for every $A > 0$ and approaches one as $A$ goes to zero. **On average no machine ever gives back more than one $kT$, however long it runs.**

The equation for $r$ is the one for the dying out of a line of cells, in Problem \ref{prob:me:1}.

**3. Counting hidden states.** All turns are forward, so \eqref{eq:cy:12} gives $F = c^{2}$. The time of a turn is a sum of $N$ independent waiting times, with means $1/k_{i}$ and variances $1/k_{i}^{2}$. Therefore

\begin{equation*}
F = \frac{\sum_i 1/k_i^2}{\big(\sum_i 1/k_i\big)^2} \;\ge\; \frac1N
\end{equation*}

since the mean of the squares of $N$ numbers is not less than the square of their mean. They are equal only when all the $k_{i}$ are. If $F = 0.22$, then $N \ge 1/0.22 = 4.5$, and the enzyme passes through at least five states in a turn. It may have more. By \eqref{eq:cy:13} it also needs a drive of at least 2/0.22, about $9\,kT$.

**4. An hourglass.** By \eqref{eq:cy:14} with $\varepsilon = 0.01$ the count costs at least $20{,}000\,kT$. At $18\,kT$ per turn this is about 1,100 turns. To come near this the machine needs many states: at $N = 18$ the first bound of \eqref{eq:cy:13} gives $F = 0.120$, against $2/A = 0.111$. With three states $F$ is at least

\begin{equation*}
\tfrac13\coth 3 = 0.335
\end{equation*}

and $n = F/\varepsilon^{2}$ is about 3,350 turns, or $60{,}000\,kT$. Either cost is small. A bacterium uses some $10^{10}$ ATP to make a cell. For most purposes, then, precision in timing is limited by the design of the machine and not by its fuel.

**5. A machine that makes itself.** Let $w$ be the worth of one machine, $\partial V/\partial z_{E}$. A turn adds one of the $m$ units of a new machine. Food is supplied by the bath and has no worth of its own, and if unfinished machines are completed quickly, each unit added is worth $w/m$. With $u = w/m$, \eqref{eq:cy:20} gives

\begin{equation*}
(\lambda + d)\,w = J\,\frac{w}{m}, \qquad \lambda + d = \frac Jm
\end{equation*}

The worth itself cancels. During its mean stay $1/(\lambda + d)$ the machine makes $J/(m(\lambda + d))$ copies, which is exactly one. This holds at every growth rate, since the stay includes dilution. The number $\mathcal{R}$ of Part One counts the copies made before breaking, with dilution left out. It is $J/(md) = 1 + \lambda/d$, in agreement with equation \eqref{eq:gs:7}. For a ribosome, counting only its amino acids, $J/m$ is one per 8.3 minutes. Since $\lambda$ can't exceed it, no cell with such ribosomes can double in less than $8.3\,\ln 2$, or 5.7 minutes, whatever else it does.
