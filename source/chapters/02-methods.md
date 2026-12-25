# Methods {#ch:me}

A cell is small enough for its molecules to be counted and large enough for most of the counts not to matter. Two languages are in use for such things: probabilities of events, and smooth equations for amounts. They are often presented as rival models. **They are one description, taken with more or less detail, and the detail to keep is fixed by times, numbers and distances.** This chapter sets out the full description, the rules that thermodynamics lays on it, and the price of each simplification.

The bath, the contents $z$, the parts list and the growing state are those of Chapter \ref{ch:gs}. Free energies are in units of $kT$.

## States and events {#sec:me:1}

The **state** $x$ of a cell is everything about it that must be known to give the rates of what can happen next. The **events** are what happens: a molecule crosses, two react, a part breaks, the cell divides.

The definition of a state looks harmless and carries most of the weight. If the future depends on something besides $x$, that something belongs in $x$. A gene that is on or off, a genome half copied, an old pole and a new one are all part of the state when they alter rates for long enough to matter. With enough put into $x$, events have no memory, and each has a definite rate.

For two dilute substances $A$ and $B$ in a volume $V$, an event needs one molecule of each to meet. The number of pairs is the product of the counts, and a given pair meets the more rarely the larger the volume:

\begin{equation}\label{eq:me:1}
\text{rate} = k\,\frac{n_A\,n_B}{V}
\end{equation}

This is the law of mass action, for counts. If all counts and the volume are doubled, the rate doubles. That is the property of degree one on which Chapter \ref{ch:gs} rests.

## What thermodynamics says about rates {#sec:me:2}

It says nothing about how fast an event is. It fixes the ratio of an event to its reverse. Let $L_{yx}$ be the rate of going from $x$ to $y$, $G$ the free energy of a cell in a given state, and $w$ the free energy the bath gives up in the event. Then

\begin{equation}\label{eq:me:2}
\frac{L_{yx}}{L_{xy}} = e^{\sigma_{yx}}, \qquad \sigma_{yx} = w_{yx} - (G_y - G_x)
\end{equation}

The reason is short. Close the box and wait. At equilibrium the states have probabilities proportional to $e^{-G}$, bath included, and each event is as frequent as its reverse. That fixes the ratio. But a molecule about to react doesn’t know whether the box is closed, so the ratio is the same when it is open.

The quantity $\sigma$ is the free energy dissipated in the event. **Each event is more frequent than its reverse by the exponential of what it dissipates.** An event with no reverse would dissipate without limit. One may write it as a convenience, when the reverse is too rare to matter, but the rule that every event has a reverse is never given up.

Counting and thermodynamics are not independent. For dilute contents the free energy is

\begin{equation}\label{eq:me:3}
G(n) = \sum_i \Big[\, n_i\,\mu_i^\circ + \ln n_i! - n_i \ln\frac{V}{v_0} \Big]
\end{equation}

with $v_{0}$ a fixed reference volume. The term $\ln n!$ is there because molecules of a kind are alike. Put \eqref{eq:me:3} in \eqref{eq:me:2}, and the factors of $n$ in \eqref{eq:me:1} come out of it. Mass action and the ideal free energy are the same assumption.

**Cycles.** Follow a series of events that brings the cell back to its starting state. $G$ returns to its first value, so all its changes cancel, and

\begin{equation}\label{eq:me:4}
\prod_{\text{cycle}} \frac{L_{yx}}{L_{xy}} = e^{A}, \qquad A = \sum_{\text{cycle}} w_{yx}
\end{equation}

The drive $A$ of a cycle is what the bath gives up in one turn. If the bath is at equilibrium with itself $A$ is zero, and the cycle turns as often one way as the other, whatever catalysts are present. An enzyme can choose which cycles are fast. It can’t choose which way they run. Chapter \ref{ch:cy} builds the theory of enzymes on this.

## Cells that multiply {#sec:me:3}

For a system that doesn’t divide, the probability $p$ of each state obeys $dp/dt = Lp$, the master equation. What leaves one state arrives at another, so every column of $L$ adds up to zero and the total probability is one.

Let the system now be a cell in a dilute, held bath. An event may take away one cell and leave two, or none. The mean numbers of cells in each state obey the same equation,

\begin{equation}\label{eq:me:5}
\frac{dn}{dt} = L\,n, \qquad \sum_y L_{yx} = b_x - \delta_x
\end{equation}

and only the columns have changed. They add up to the rate $b$ at which a cell in state $x$ divides, less the rate $\delta$ at which it dies. **Probability is the special case of number in which nothing multiplies.** The familiar steady state is the eigenvector of $L$ with eigenvalue zero. The growing state is the eigenvector with eigenvalue $\lambda$, and nothing requires $\lambda$ to be zero.

Equation \eqref{eq:me:5} is exact for means at any numbers, even for a single founding cell. It is silent about chance in the number of cells itself. A line that grows on average may still die out in its first few generations (Problem \ref{prob:me:1}).

## What is dissipated, and what is seen of it {#sec:me:4}

Consider one kind of event in the whole population. Let it occur $a$ times per unit time, and its reverse $b$ times. The force behind it is $\ln(a/b)$, and the rate of dissipation is

\begin{equation}\label{eq:me:6}
D = \sum_{\text{events}} (a-b)\,\ln\frac{a}{b} \;\ge\; 0
\end{equation}

Every term is positive or zero, since the two factors always have the same sign. This $D$ is the one that stands in $\lambda G = \dot W - D$. It belongs to the population as a whole, dying cells included, at one moment.

There is a second quantity, the $\sigma$ of \eqref{eq:me:2} added up along the history of one line of cells. It obeys a stronger law, the fluctuation theorem, of which the positive sign is only the average. Chapter \ref{ch:tt} derives it for growing matter. The two should not be confused: one counts events in all cells, the other follows the lines that survive.

Now suppose that some states can’t be told apart, or that we choose not to. Their events are added together, and $a$ and $b$ become sums. The function $(a - b)\,\ln(a/b)$ is convex and of degree one, and for such a function the value at a sum never exceeds the sum of the values:

\begin{equation}\label{eq:me:7}
\Big(\sum_i a_i-\sum_i b_i\Big)\ln\frac{\sum_i a_i}{\sum_i b_i} \;\le\; \sum_i (a_i-b_i)\ln\frac{a_i}{b_i}
\end{equation}

**What is left out of a description goes on dissipating unseen.** A simplified model may give the right rates and the right growth. The dissipation it shows is a lower bound. The two sides of \eqref{eq:me:7} agree when all the events that were joined had the same force, and in particular when the states that were merged are at equilibrium with one another and the joined events take the same free energy from the bath.

## Fast and slow {#sec:me:5}

Most of what happens in a cell is finished long before anything we care about. Let some events be fast and others slow. The fast ones settle into a steady distribution $\pi(u)$ over the fast variables $u$, at each value of the slow ones. A slow event then proceeds at its average rate:

\begin{equation}\label{eq:me:8}
\bar k = \sum_u \pi(u)\,k(u)
\end{equation}

The fast variables have gone from the state. Their effect remains in the way $\bar{k}$ depends on the slow ones. This was done for the food inside the least cell, which vanished from the state and left behind a building rate that is no longer mass action. Every law of saturation in this book arises so.

A variable may be removed when it turns over many times while the slow ones change once. In a growing cell the amounts themselves change at the rate of growth, so a pool in which molecules stay for a time $\tau$ can be removed when $\lambda\tau$ is small. For ATP this is about $10^{-4}$. For a protein that lasts it is one or more, and proteins must stay.

It may be objected that a pool of a few molecules can’t be replaced by an average. Whether it can depends on the waiting time. Let a pool hold $n$ molecules on average, each staying for a time $\tau$ at random. The relative variance of its average over a time $T$ is

\begin{equation}\label{eq:me:9}
\frac{2\tau}{n\,T}
\end{equation}

The number that must be large is $nT/\tau$, the number that pass through. **What makes a quantity definite is not how many molecules are present but how many come and go while it is being read.** A bacterium holds some 15 free protons, each for about a microsecond. Over a millisecond its acidity is definite to about one per cent.

## The mean field {#sec:me:6}

Multiply \eqref{eq:me:5} by the contents of each state and add. Division shares contents out without changing their sum, so if cells don’t die whole,

\begin{equation}\label{eq:me:10}
\lambda\,\langle z\rangle = \langle F(z)\rangle
\end{equation}

The equation of Chapter \ref{ch:gs}, $F(z) = \lambda z$, has the function outside the average. How far apart are the two?

First, size makes no difference. $F$ is of degree one, so cells of the same composition and different size can be averaged without error, and the whole cycle from birth to division drops out. **The mean field is exact in size. It errs only through differences of composition.**

Second, the error often has a definite sign. Let every component of $F$ be concave, as it is when rates saturate or need two different parts, and let more of one part never slow the making of another. Then the average of $F$ is no greater than $F$ at the average, and so $F(\langle z\rangle) \ge \lambda\langle z\rangle$. A large cell started with the contents $\langle z\rangle$ therefore grows at least as fast as $\lambda$, and goes on doing so. Writing $\lambda_{K}$ for its growth rate in the growing state,

\begin{equation}\label{eq:me:11}
\lambda \;\le\; \lambda_K
\end{equation}

**In such a cell chance never helps.** Molecules that arrive in unequal numbers leave some cells with machines they can’t feed, and others with food they can’t use. Where a rate curves upwards, as when several copies of one part must act together, chance may help.

Third, the size of the error is known. Take the least cell of Chapter \ref{ch:gs}, now counted molecule by molecule, with parts dealt at random at division. Let it hold $s$ parts of which $M$ are machines. To leading order the scatter of $M$ is that of $s$ parts each drawn as a machine with probability $f$:

\begin{equation}\label{eq:me:12}
\big\langle (M - f s)^2 \big\rangle = f(1-f)\,s
\end{equation}

This holds at every size between birth and division. Growth adds parts by drawing them, loss removes them blindly, and division deals them blindly, and a random draw is left random by all three. Let $j(y)$ be the rate of building per part at machine share $y$. Then

\begin{equation}\label{eq:me:13}
\lambda = \lambda_K + \frac{f(1-f)\,j''(f)}{2\,\langle s\rangle} + \dots
\end{equation}

![The least cell, counted. Left: growth rate against the mean number of parts, for $p = k = 1$, $f = \tfrac12$, $d = 0.05$. Right: the prospects of a cell with 60 parts, by its number of machines, for $p = 4$, $k = 1$, $f = \tfrac12$. The curve is equation \eqref{eq:gs:13}.](figures/counted-cell.pdf){#fig:counted-cell}

When $p = k$ the correction is a fraction $1/\langle s\rangle$ of the rate of building. The mean field is off by one per cent for a cell of a hundred parts, and by less than one part in a million for a bacterium with its three million proteins. For the whole budget of a cell it is as good as exact.

## Where counts can’t be avoided {#sec:me:7}

The expansion in $1/\langle s\rangle$ hides two effects, because both are exponentially small in a number. When the number is small they are not small at all.

**Nothing left.** Let a part that can’t be made without itself be present in $N$ copies at division, each dealt at random. A daughter gets none with probability $2^{-N}$. If division takes a time $T$ and such daughters are lost,

\begin{equation}\label{eq:me:14}
\lambda\,T = \ln\big[\,2\,(1-2^{-N})\,\big]
\end{equation}

With $N = 1$ this is zero. The copy is handed on, and nothing multiplies. With $N = 2$ a quarter of the daughters are lost, where a mean field would see one copy each and no loss. With $N = 20$ the loss is one in a million. A cell with many such parts, $K$ kinds in all, needs $N$ well above $\log_{2}K$ of each. For 4,000 kinds, $\log_{2}K$ is 12.

A genome is present in two copies at division. **It can’t be left to chance, and it is the one part that a cell must hand over by a mechanism.** Its copying and its transmission are therefore written with events and not with amounts.

**Rare passages.** If the smooth equations have two stable states, they never pass from one to the other. A counted cell does, after a time that grows as the exponential of the number of molecules involved. The mean field then fails after a long time, however good it is at each moment. Whether a gene switches by itself, whether a dying cell recovers, and whether dead matter comes to life are questions of this type.

## Distance {#sec:me:8}

So far a cell has been a point. It has positions as well, and they too can be put in the state. They may be left out when mixing is one of the fast events of Section \ref{sec:me:5}. A molecule with diffusion constant $D_{A}$ that lasts for a time $\tau$ travels

\begin{equation}\label{eq:me:15}
\ell = \sqrt{D_A\,\tau}
\end{equation}

If $\ell$ is much greater than the cell, the substance is uniform. If it is less, the substance has a map and not merely an amount, and $D\nabla^{2}c$ must be added to its equation. Chapter \ref{ch:fl} applies this to bacteria, which are uniform for nearly everything.

Even in a uniform cell diffusion sets a limit. Two molecules react no faster than they meet. In three dimensions, if they react on touching at distance $r$,

\begin{equation}\label{eq:me:16}
k \;\le\; 4\pi\,(D_A + D_B)\,r
\end{equation}

This is the greatest value of the constant in \eqref{eq:me:1}. That it is a constant at all depends on the number of dimensions. In space, two molecules that miss each other have a fair chance of never meeting again. In a plane they always meet again. For reactions between parts within a membrane there is strictly no rate constant: $k$ falls slowly, as one over the logarithm of the distance between partners. **The mean field is at its weakest in the membrane.** The phenomenon is known from the theory of phase transitions, where fluctuations matter more the fewer the dimensions.

## Crowding {#sec:me:9}

The inside of a cell isn’t dilute. Large molecules occupy between a third and a half of the interior of *E. coli*. Each excludes the others from its own neighbourhood, and the free energy \eqref{eq:me:3} gains a term. For equal hard spheres that fill a fraction $\varphi$ of the volume, the free energy of adding one more rises by

\begin{equation}\label{eq:me:17}
\ln\gamma = \frac{8\varphi - 9\varphi^2 + 3\varphi^3}{(1-\varphi)^3}
\end{equation}

At $\varphi = 0.34$ this is 6.2, so such a molecule behaves as if it were some 500 times as concentrated. Crowding of this strength is no small correction.

Why may it so often be left out? Because the growing state keeps its proportions. $\varphi$ is a ratio of contents to volume, and so is every $\gamma$. **In steady growth crowding is constant, and is absorbed into the constants.** Equation \eqref{eq:me:2} holds with the true $G$, rates remain of degree one, and every result of Chapter \ref{ch:gs} stands. The dilute form of the equations is kept, with rate constants that are those of the cell and not those of the test tube.

Crowding must be brought back when $\varphi$ itself changes: when water leaves or enters, when a cell runs out of food and shrinks, when the density of the contents is the question. It must also be brought back when attraction makes the contents separate into regions of different composition. Then one state has become two, and no change of constants will describe it. The same line is drawn in the physics of liquids, between a dense phase and a change of phase.

## Choosing {#sec:me:10}

The choice of method is a matter of comparing numbers. Ask in this order:

| Compare | If large | If small |
| --- | --- | --- |
| Time of interest against turnover time of a variable | Remove the variable by \eqref{eq:me:8} | Keep it in the state |
| Molecules that pass during that time, $nT/\tau$ | Use its amount | Count events |
| Copies at division of a part that can’t be remade | Treat as dealt evenly | Count, and ask how it is handed on |
| Distance $\ell$ against the size of the cell | Use one value for the cell | Use a map |
| Time to cross between stable states against time of interest | Treat them as separate kinds | Use the master equation |
| Change of $\varphi$ during the process | Use the true $G$ | Absorb $\gamma$ into the constants |

: How to choose a description. {#tbl:choosing}

One cell may need several answers at once. The usual case is a genome that is counted, proteins that are amounts, and small molecules that have been removed. The rest of the book uses the simplest language that can state the question.

## The chapter’s answers {#sec:me:11}

| Question | How it is put in this language |
| --- | --- |
| What grows? | The leading eigenvector of $L$ |
| What dissipates? | Every event, by \eqref{eq:me:2}. A simplified description shows only part, by \eqref{eq:me:7} |
| What decays? | Any part, by events whose reverse is rare but not absent |
| What crosses the boundary? | Events with $w \ne 0$. They are the only place where the bath enters |
| What could kill it? | Chance, when a needed part is present in few copies, \eqref{eq:me:14} |
| What is inherited? | The state, dealt between two daughters by the columns of $L$ |

: The questions, put in the language of states and events. {#tbl:answers-me}

## Problems {.unnumbered}

1. **A line that dies.** Cells divide at the rate $b$ and die at the rate $\delta < b$, whatever their state. Show that a single cell founds a lasting line with probability $1 - \delta/b$. What does \eqref{eq:me:5} give for the mean number of its descendants, and how large are the lines that do last?
2. **Mass action from entropy.** Derive the factors of $n$ in the forward and reverse rates of $A + B \rightleftharpoons C$ from \eqref{eq:me:2} and \eqref{eq:me:3}. Which factor is $n + 1$, and why?
3. **An invisible motor.** Three states in a ring are driven round by $A$ units of $kT$ per turn. Two of them look alike. Show that the steady state of the merged system has no net flow and appears to dissipate nothing.
4. **A binomial cell.** Show that if parts are added by drawing machines with probability $f$, lost at random and dealt at random, a composition that is binomial at birth stays binomial. Where was it assumed that building does not depend on composition? Why does this not matter in \eqref{eq:me:13} to the order given?
5. **Pairs.** Two copies of a chromosome are joined and pulled apart, but the pulling fails with probability $q$, and then both go to one daughter. Find $\lambda T$. Compare $q = \tfrac12$ with \eqref{eq:me:14}.

## Notes {.unnumbered}

The chapter assumes a held, dilute bath and independent cells. In \eqref{eq:me:14}, daughters without the part neither divide nor regain it.

- The master equation, the ratio \eqref{eq:me:2} (known as local detailed balance) and the cycle rule \eqref{eq:me:4} are standard. The thermodynamics of networks open to a bath is reviewed by [Rao and Esposito](https://arxiv.org/pdf/1807.09242).
- That ignoring fast hidden states underestimates dissipation is shown by [Esposito](https://arxiv.org/pdf/1112.5410), who splits the whole into three parts, none negative. The short argument from \eqref{eq:me:7} is the log-sum inequality.
- Growth at composition-dependent rates of degree one is treated with noise by [Lin and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC7668091), and with large deviations [here](https://arxiv.org/pdf/2609.30970). Neither treats division. The bound \eqref{eq:me:11} and the correction \eqref{eq:me:13} were not found in a short search. No claim of priority is made.
- Random dealing at division, with pairs and clusters that make it more or less even, is analysed by [Huh and Paulsson](https://pmc.ncbi.nlm.nih.gov/articles/PMC3208402).
- [At least a tenth of the kinds of protein in *E. coli*](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=114115) are present in fewer than 10 copies. The total of three million follows from [2 to 4 million per cubic micrometre](https://pmc.ncbi.nlm.nih.gov/articles/PMC3910158/).
- Equation \eqref{eq:me:17} is that of Carnahan and Starling. The occupied fraction, [34 to 44%](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=105814), is from Zimmerman and Trach. Real molecules are neither spheres nor alike, and the factor of 500 is a guide only.
- The numbers for protons are those of Chapter \ref{ch:fl}.
- The dots in Figure \ref{fig:counted-cell} are leading eigenvectors of $L$, computed without approximation for cells that divide at a fixed number of parts. The bound \eqref{eq:me:11} was tested on 300 such cells with random rates of three concave forms and unequal losses, \eqref{eq:me:7} on 2,000 random driven networks, and \eqref{eq:me:9} by simulation. At 40 to 79 parts \eqref{eq:me:12} holds to within 8%.

## Solutions {.unnumbered}

**1. A line that dies.** Let $\varepsilon$ be the probability that the line of one cell dies out. The first thing that happens to the cell is death, with probability $\delta/(b + \delta)$, or division, with probability $b/(b + \delta)$. After a division both daughters’ lines must die out, so

\begin{equation*}
\varepsilon = \frac{\delta}{b+\delta} + \frac{b}{b+\delta}\,\varepsilon^2, \qquad (\varepsilon - 1)(b\,\varepsilon - \delta) = 0
\end{equation*}

The probability of having died out by time $t$ rises from zero and can’t pass the smaller root, so $\varepsilon = \delta/b$, and the line lasts with probability $1 - \delta/b$. Equation \eqref{eq:me:5} has a single state here and gives the mean number $e^{(b - \delta)t}$. This mean includes the lines that have ended. The lines that last carry all of it at late times, so their mean size is

\begin{equation*}
\frac{b}{b-\delta}\;e^{(b-\delta)t}
\end{equation*}

When $b$ is only slightly greater than $\delta$, a few lines are very large and most have ended. The mean describes neither.

**2. Mass action from entropy.** Let the state hold $a$, $b$ and $c$ molecules of $A$, $B$ and $C$. The event leads to $a - 1$, $b - 1$, $c + 1$. From \eqref{eq:me:3},

\begin{equation*}
G_y - G_x = \Delta\mu^\circ + \ln\frac{c+1}{a\,b} + \ln\frac{V}{v_0}, \qquad \Delta\mu^\circ = \mu^\circ_C - \mu^\circ_A - \mu^\circ_B
\end{equation*}

Nothing is taken from the bath, so $w = 0$ and \eqref{eq:me:2} gives

\begin{equation*}
\frac{\text{forward rate}}{\text{reverse rate}} = e^{-\Delta\mu^\circ}\,\frac{v_0}{V}\,\frac{a\,b}{c+1}
\end{equation*}

In a dilute solution the meeting of an $A$ and a $B$ doesn’t depend on how many $C$ there are, and the breaking of a $C$ doesn’t depend on $A$ and $B$. The ratio can then be divided in only one way: the forward rate is $k_{+}ab/V$ and the reverse rate is $k_{-}(c + 1)$, with $k_{+}/k_{-} = v_{0}e^{-\Delta\mu^{\circ}}$. The factor is $c + 1$ because the reverse event starts from the state that the forward event has reached, in which there is one more $C$.

**3. An invisible motor.** Let the states be 1, 2 and 3, with 2 and 3 alike. In the steady state the same net flow $j$ passes along each side of the ring, $1 \to 2 \to 3 \to 1$. The merged system has two states, 1 and the pair. The net flow from 1 to the pair is $j$ along the side to 2, and $-j$ along the side to 3. Their sum is zero. In \eqref{eq:me:6} the total rates $a$ and $b$ are therefore equal, and the merged system shows no dissipation. The true dissipation is $jA$. It is hidden because every turn leaves state 1 on one side and returns on the other, and the sides can’t be told apart.

Nothing is special to the ring here. A steady state with only two visible states never shows a net flow, since what leaves one must return to it.

**4. A binomial cell.** Think of a binomial composition as a row of $s$ parts, each marked machine with probability $f$, independently of the others.

- *Addition.* The new part is marked by the same rule. There are now $s + 1$ independent marks.
- *Loss.* A part is removed without looking at its mark. The marks of the others are still independent, with the same $f$.
- *Dealing.* Each part is sent to one daughter or the other without looking at its mark. Given the number she receives, a daughter’s parts have independent marks.

The assumption about building came in when cells of one size were treated as one group. If building depends on composition, cells with a favourable composition leave the size $s$ sooner and leave more descendants, so the cells found at size $s$ are no longer a fair sample.

To see why \eqref{eq:me:13} stands, note first that the mean share is unaffected. The averages of equation \eqref{eq:gs:9} over the population give

\begin{equation*}
(\lambda + d)\langle M\rangle = f\,\langle J\rangle, \qquad (\lambda + d)\langle s\rangle = \langle J\rangle
\end{equation*}

so $\langle M - fs\rangle = 0$ exactly. Now write $J = s j(y)$ and expand $j$ about $f$. The linear term is $j'(f)\langle M - fs\rangle$, which vanishes. The quadratic term is $\tfrac12j''(f)\langle(M - fs)^{2}/s\rangle$, and with \eqref{eq:me:12} it gives \eqref{eq:me:13}. The bias alters the variance \eqref{eq:me:12} only by a fraction that vanishes as $s$ grows, because rates of building differ between cells of one size by a fraction of order $1/\sqrt{s}$. It therefore changes \eqref{eq:me:13} only beyond the order given.

**5. Pairs.** A division that succeeds gives two cells with the chromosome. One that fails gives one cell with it and one without, which is lost. The mean number of cells that go on is $2(1 - q) + q$, so

\begin{equation*}
\lambda T = \ln(2-q)
\end{equation*}

Here a daughter that receives both copies is taken to grow like the others and to have one pair at its next division. For $q = \tfrac12$ this is $\ln 1.5$, the same as \eqref{eq:me:14} with $N = 2$. A pair dealt at random goes to one side half the time, so random dealing is pulling that fails half the time. For small $q$ the growth lost per generation is $q/2$. The gain from a mechanism lies in making $q$ small, and a pair with a small $q$ does as well as many copies dealt at random.
