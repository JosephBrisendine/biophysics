# The growing state {#ch:gs}

Matter at rest is described by its equilibrium. Matter through which something flows is described by its steady state. A cell is neither, since nothing in it is constant. What is constant is the way it changes: everything in it grows by the same factor in the same time. **A cell is a state of matter that growth returns to itself, enlarged.** This chapter defines that state, finds what has to be true of a set of parts for it to exist, and solves the simplest example.

## The bath, the parts and the contents {#sec:gs:1}

A cell sits in a **bath**, which is large and held at a fixed composition. The bath supplies food, takes up waste, and is not changed by either.

Inside the cell are its **contents**. Let $z$ be the list of their amounts, $z_{i}$ for kind $i$. The amounts are numbers of molecules, except for the membrane, which is counted by its area. Some contents are only passing through: food that has just entered, and pieces not yet assembled. Others take part in making without being used up by it, such as an enzyme, a pore, or the membrane. These are the **parts**.

The kinds of part a cell makes, and the shares in which it makes them, are its **parts list**. In a real cell the list is written in a molecule, which is copied and handed to both daughters. How that is done, and what it costs, is the subject of Chapter \ref{ch:he}. Here the list is taken as given and is inherited whole.

Bath and list are the conditions of the problem, as temperature and volume are for a gas. The contents are what must be found.

## Twice the cell does twice as much {#sec:gs:2}

Let $F$ be the rate at which each content changes, by every process together:

\begin{equation}\label{eq:gs:1}
\frac{dz}{dt} = F(z)
\end{equation}

$F$ may be as complicated as chemistry can make it. One thing about it is simple. Reactions inside depend on concentrations, and the total rate of a reaction is a concentration law times the volume. Exchange with the bath is proportional to the membrane, which is itself one of the contents. Put two cells of the same composition side by side, call them one, and every amount and every rate has doubled:

\begin{equation}\label{eq:gs:2}
F(s z) = s\,F(z)
\end{equation}

A function with this property is said to be of degree one. The property is that of extensive quantities in thermodynamics, extended to rates. It says that a cell has no preferred size. It fails when distance matters, either because the inside is not stirred or because the shape no longer lets the membrane grow with the rest.

Euler’s theorem on such functions allows \eqref{eq:gs:1} to be written as a matrix equation, without approximation:

\begin{equation}\label{eq:gs:3}
F(z) = K(z)\,z, \qquad K_{ij} = \frac{\partial F_i}{\partial z_j}
\end{equation}

$K$ is the table of responses: how much faster content $i$ is made when a little of content $j$ is added. By \eqref{eq:gs:2} it depends on the proportions of the contents and not on their amounts.

## The state {#sec:gs:3}

Look for a state in which all contents grow alike, in proportion to $e^{\lambda t}$. Then

\begin{equation}\label{eq:gs:4}
K(z)\,z = \lambda\,z
\end{equation}

**The growing cell is an eigenstate, and its growth rate is the eigenvalue.** The state fixes the proportions of the contents. Their amounts remain free, as the amplitude of an eigenvector always does.

Equation \eqref{eq:gs:4} has the form of an eigenvalue problem but not the linearity of one. The matrix depends on the state it acts on. The parts make the conditions under which the parts are made. The same circle appears in the theory of many particles, where each moves in a field that all of them produce, and the state must be found self-consistently. Section \ref{sec:gs:8} shows that the likeness is more than one of form.

Does such a state exist? Measure the size of a cell by the mass of its contents, and let $y$ be the contents per unit mass. By \eqref{eq:gs:2}, $y$ has a motion of its own, whatever the size:

\begin{equation}\label{eq:gs:5}
\frac{dy}{dt} = F(y) - \lambda(y)\,y
\end{equation}

where $\lambda(y)$ is the rate at which mass is gained at composition $y$. No amount can become negative, since what is absent can’t be used up. So the flow \eqref{eq:gs:5} never leaves the set of possible compositions, which is closed and bounded and has no holes. By Brouwer’s theorem a flow on such a set has at least one point of rest. **For any parts list in any bath, there is at least one composition that the cell would keep.**

The theorem promises less than it seems to. The state it finds may be shrinking and not growing. There may be several, and none need be stable. The state is stable if $\lambda$ exceeds the real part of every other eigenvalue of $K$: a disturbance then grows more slowly than the cell does, and is left behind.

Division has not been mentioned, because \eqref{eq:gs:4} doesn’t notice it. Cut a cell into pieces of the same composition, and by \eqref{eq:gs:2} each piece goes on as before. The steady state of an engine returns to itself in time. The growing state returns to itself in time and scale together, and division takes out the scale.

## Closure {#sec:gs:4}

The state found by Brouwer’s theorem may lack some of the parts. We want the one that has them all.

Parts are lost. They break, and growth thins them out. In a state that keeps its proportions, each part must be replaced as fast as it is lost, and all of it must be made by the parts present, out of food, or taken up by them from the bath. This is the **closure condition**:

\begin{equation}\label{eq:gs:6}
F(z) = \lambda z, \qquad z_i > 0 \ \text{for every part on the list}, \qquad \lambda \ge 0
\end{equation}

It is the same equation as \eqref{eq:gs:4}. **To say that a list of parts is closed is to say that it has a growing state with every part in it.**

A list may fail in two ways. A part may be on it that no part makes and the bath doesn’t supply; growth then dilutes it to nothing. Or each part may be made, but not for the others. Two parts that each make only themselves, at different rates, never keep their proportions, and the slower one vanishes from the mixture. A closed list is one whose parts are made for one another. A cell that goes on growing when the bath holds no ready-made parts is a prototroph. One that stops growing when a part is removed from the bath is an auxotroph for that part. Equation \eqref{eq:gs:6} is the same for both, since $F$ includes what is taken up.

The sign of $\lambda$ can be read from a count. Let part $j$ make part $i$ at the rate $M_{ij}$, at the composition of the state, and let it be lost at the rate $d_{j}$. During its life it makes $M_{ij}/d_{j}$ of part $i$. Let $\mathcal{R}$ be the largest eigenvalue of this table of replacements. Then

\begin{equation}\label{eq:gs:7}
\lambda \ge 0 \quad\Longleftrightarrow\quad \mathcal R \ge 1, \qquad\text{and}\qquad \mathcal R = 1 + \frac{\lambda}{d}
\end{equation}

with the second relation when all parts are lost at the same rate $d$. **On average, the parts of a living thing make at least one replacement each before they fall apart.** Exactly one is standing still.

**The dead states.** Suppose a part can be made only with its own help. Once it is absent it stays absent, and the compositions without it form a closed world of their own, one face of the set in which $y$ moves. Brouwer’s theorem applies on that face too. So the same equation, on the same bath, has other solutions, in which something is missing. If the other parts can’t be kept up without it, they decay. These are the dead states of the list. The bath allows them as readily as it allows the living one.

This tells what a cell must inherit. It must receive some of every part that can’t be made without itself. Of parts that can be made only by one another, it must receive some of at least one. The rest it could rebuild.

## The least cell {#sec:gs:5}

The smallest list that describes a cell and not merely a reaction has two parts, a machine that builds and a membrane that lets food in and holds what is built.

Let there be $M$ machines and an amount $W$ of membrane. Food stands at $c_{0}$ in the bath and at $c$ inside. It crosses at a rate proportional to $W(c_{0} - c)$ and is built into parts at a rate proportional to $M(c - c_{1})$, where $c_{1}$ is the level at which building stalls. If there is little free food inside, the two rates are equal, and $c$ can be eliminated:

\begin{equation}\label{eq:gs:8}
J = \big(1-e^{-X}\big)\,\frac{pW\,kM}{pW + kM}, \qquad e^{-X} = \frac{c_1}{c_0}
\end{equation}

Here $p$ and $k$ are the greatest rates at which a unit of membrane can admit and a machine can build, and $X$ is the fall in free energy, in units of $kT$, from food in the bath to finished part. The two steps act like resistances in series. $J$ is of degree one, as it must be.

The list says that a share $f$ of what is built is machine and $1 - f$ is membrane. Parts of both kinds are lost at the rate $d$. Hence

\begin{equation}\label{eq:gs:9}
\frac{dM}{dt} = fJ - dM, \qquad \frac{dW}{dt} = (1-f)J - dW
\end{equation}

Let $y$ be the share of machines in the contents. From \eqref{eq:gs:9}, $dy/dt$ is the rate of building per part times $(f - y)$. A cell of any composition that can build at all moves towards $y = f$ and stays there. So there is one growing state, it is stable, and its growth rate is

\begin{equation}\label{eq:gs:10}
\lambda = \big(1-e^{-X}\big)\,\frac{p\,k\,f(1-f)}{p(1-f) + k f} \;-\; d
\end{equation}

![The least cell, with $p = 4$, $k = 1$, $d = 0.12$ in arbitrary units and a strong push. Left: growth rate for each list. Right: the share of machines in cells with the best list, from seven starting compositions. A trace of the scarcer part is enough. Without any, the cell stays dead.](figures/least-cell.pdf){#fig:least-cell}

Three solutions of \eqref{eq:gs:4} are present: the growing state, a cell with no membrane, and a cell with no machines. In the last two nothing is built, and $\lambda = -d$.

A list of machines alone, $f = 1$, gives a dead cell, and so does a list of membrane alone. Between them is a best list:

\begin{equation}\label{eq:gs:11}
f^* = \frac{\sqrt p}{\sqrt p + \sqrt k}, \qquad \lambda^* = \big(1-e^{-X}\big)\,\frac{p\,k}{(\sqrt p + \sqrt k)^2} - d
\end{equation}

If $\lambda^{*}$ is negative, no list of these two parts can live in this bath. There is a threshold in the push $X$ as well. It lies above zero, because parts decay: a cell in a bath only slightly better than equilibrium can build, but not fast enough.

## What a part is worth {#sec:gs:6}

Take two cells of the same size and different composition. Both settle into the growing state, and from then on their contents stand in a constant ratio. Let $V(z)$ be this lasting size, relative to a cell that was in the growing state from the start. It is the cell’s **prospects**: its descendants in the long run, against those of the average cell. Prospects grow at the rate $\lambda$ along any course the cell takes, so

\begin{equation}\label{eq:gs:12}
F(z)\cdot\nabla V = \lambda\,V, \qquad V(sz) = s\,V(z)
\end{equation}

In the growing state, $\nabla V$ is the left eigenvector of $K$ belonging to $\lambda$. The right eigenvector says how much of each part there is. The left one says how much a little more of it would be worth.

For the least cell \eqref{eq:gs:12} can be solved:

\begin{equation}\label{eq:gs:13}
V \propto M^{\alpha}\,W^{1-\alpha}, \qquad \alpha = \frac{p(1-f)}{p(1-f)+kf}
\end{equation}

The share $\alpha$ of the cell’s worth is held in its machines. It is also the share of control that machines have over building: raise $k$ by one per cent, and $J$ rises by $\alpha$ per cent. A part is worth much when it is the one that holds the others up. If either part is wholly missing, $V = 0$. **A dead cell is one without prospects.** This is a statement about its future, and no inventory of its contents replaces it.

On the best list $\alpha = f$. The share of building given to each part then equals the share of worth it holds, so that a unit of membrane and a unit of machine are worth the same. If they weren’t, it would pay to make less of one and more of the other.

## Standing still {#sec:gs:7}

Let $G$ be the free energy of the contents, $\dot W$ the free energy taken from food per unit time and $D$ the rate at which free energy is dissipated, all in units of $kT$. Then

\begin{equation}\label{eq:gs:14}
\lambda\,G = \dot W - D, \qquad D \ge 0
\end{equation}

In the least cell let each part store $g$. Building at the rate $J$ takes $J(g + X)$ from food. The dissipation is $JX$ in building, and $g$ for every part that falls apart. When the cell stands still, building just matches loss, and $D$ equals the whole of what is taken in. **Nothing is stored, nothing changes, and the food is spent all the same.** The cost of existing is $d(g + X)$ per unit time for each part.

This is what sets a cell apart from a crystal. A crystal in a saturated solution also keeps its form, but it is at equilibrium there, and lasts for nothing. A flame does pay to stand still. But a flame has no parts list: the fuel decides what it is, and it can be lit from anything hot.

## One cell and many {#sec:gs:8}

A single cell is not quite described by \eqref{eq:gs:4}. Its molecules are counted in whole numbers, reactions happen by chance, its genome is copied at one moment and not gradually, and at some moment it divides. Put all of this into the internal state, and let $x$ be the label of that state. Now consider not one cell but a large number, so dilute that none affects another. Let $n_{x}$ be the mean number in state $x$. Twice as many cells do twice as much, whatever each is doing, so

\begin{equation}\label{eq:gs:15}
\frac{dn}{dt} = L\,n, \qquad L\,n = \lambda\,n \ \text{ in steady growth}
\end{equation}

This equation is linear, and exactly so. It is linear because cells are independent of one another. Equation \eqref{eq:gs:4} is linear only in appearance, because the parts of one cell are not.

|  | One cell | Many cells |
| --- | --- | --- |
| Equation | $K(z)\,z = \lambda z$ | $L n = \lambda n$ |
| The unknown | How much of each part | How many cells in each state |
| Reason for its form | Twice the cell does twice as much | Twice as many cells do twice as much |
| Linear? | No. $K$ depends on $z$ | Yes. $L$ is fixed by bath and list |
| Exact? | When numbers of molecules are large | Always, in a held, dilute bath |
| Right eigenvector | The composition | The mix of cell states |
| Left eigenvector | The worth $\nabla V$ of each part | The prospects $v$ of each state |

: One cell and many cells. {#tbl:one-and-many}

The two are one theory. In passing from the amounts $z$ to the numbers of cells at each $z$, a crooked motion of points becomes a linear flow of a density. Mechanics does this when it passes from Newton’s equations to Liouville’s. When numbers of molecules are large, the function $V$ that solves \eqref{eq:gs:12} is also the left eigenvector of $L$, with the same $\lambda$. Division doesn’t disturb this, for by \eqref{eq:gs:12} two half-cells have together the prospects of the whole.

In the other direction, take \eqref{eq:gs:15}, multiply by the contents of each state and add over all cells. Division shares contents out and changes no sum. If cells do not die whole,

\begin{equation}\label{eq:gs:16}
\lambda\,\langle z\rangle = \langle F(z)\rangle
\end{equation}

exactly, with averages over the cells of the population. Equation \eqref{eq:gs:4} follows if the average of $F$ is replaced by $F$ of the average. **$L$ is the many-body problem, and $K$ is its mean field.** What the replacement costs is worked out in Chapter \ref{ch:me}.

The larger equation also has room for more. States that can’t be reached from one another fall into separate blocks of $L$: the dead, and each list with its own growing state. Mutation is a small leak between the blocks. Each block has its own $\lambda$, and in the long run the largest prevails. A mixture of two kinds of cell is therefore no difficulty for \eqref{eq:gs:15}. For \eqref{eq:gs:4} it is meaningless, since the sum of two growing states isn’t the state of any cell.

## Why cells divide {#sec:gs:9}

If \eqref{eq:gs:2} held without limit, a cell would never need to divide. It is geometry that objects. Growth multiplies the area $A$ of the membrane and the volume enclosed by the same factor, and no body keeps its shape while doing that.

Let a cell be born as a sphere of area $A_{0}$, and let area and volume both grow by the factor $s$. A sphere holding the new volume needs only the area $s^{2/3}A_{0}$. The membrane in excess is

\begin{equation}\label{eq:gs:17}
\frac{\Delta A}{A_0} = s - s^{2/3}
\end{equation}

which is zero at birth and grows steadily (Figure \ref{fig:why-cells-divide}). When $s = 2$ the cell has the area and the volume of exactly two spheres like the first. **Growth in fixed proportions makes the membrane of the next cell, and division is the shape in which the proportions fit again.** Whether the membrane finds that shape unaided is a question about its mechanics, and it is open (Chapter \ref{ch:oq}).

![A cell whose area and volume have both grown by the factor $s$. Left: outlines with exactly that area and volume, drawn as two equal spheres that overlap. This is one family of shapes among many, chosen because it begins as one sphere and ends as two. Right: the area made, and the area that a sphere of the new volume would need.](figures/why-cells-divide.pdf){#fig:why-cells-divide}

A cell that kept its shape would have to give up its proportions. One that keeps its proportions and divides can go on for ever.

## The living state {#sec:gs:10}

The chapter can be put in a sentence. Given a bath and a list of parts, **the cell is the state, bounded by a membrane that it keeps up, in which every part on the list is replaced at least as fast as it is lost.** Its composition is the right eigenvector of $K$, its growth rate the eigenvalue, and the worth of its parts the left eigenvector.

| Question | Answer |
| --- | --- |
| What grows? | Everything on the list, in proportion, at the rate $\lambda$ |
| What dissipates? | Building, and the replacement of what falls apart, even at $\lambda = 0$ |
| What decays? | Every part. A list is closed when $\mathcal{R} \ge 1$ |
| What crosses the boundary? | Food, in proportion to the membrane the cell has made |
| What could kill it? | Loss of any part that can’t be made without itself |
| What is inherited? | The list, and some of every such part |

: The questions of this book, put to the growing state. {#tbl:answers-gs}

## Magnitudes {#sec:gs:11}

A ribosome is the machine that builds machines. It joins about 15 amino acids a second and contains about 7,400 of them, so it needs some 8 minutes to make the protein of another ribosome. This is $1/k$, and it bounds the growth of every cell that builds in this way: even one made of ribosomes alone could multiply by no more than $e$ in that time. *E. coli* at its fastest doubles in about 20 minutes, which is within a factor of four of the bound.

The bulk of its protein falls apart at about 1% an hour. At one doubling an hour $\lambda = 0.69$ per hour, and $\mathcal{R}$ is about 70. A fast bacterium is very far from standing still. For one that doubles once in three days, growth and decay are equal, and $\mathcal{R} = 2$.

## Problems {.unnumbered}

1. **Alone together.** Two parts each make only themselves, at rates $k_{1} > k_{2}$, and are lost at the same rate. Find all solutions of \eqref{eq:gs:4} and show that none has both parts. Now let a common machine build both in fixed shares. What has changed?
2. **A longer chain.** Building requires $n$ parts in series, so that $1/J$ is the sum of $1/(k_{i}z_{i})$. Show that the best list has shares proportional to $1/\sqrt{k_{i}}$, and that then $\lambda^{*} + d = (\Sigma 1/\sqrt{k_{i}})^{-2}$. What does each further part cost?
3. **Membrane from the bath.** Let the membrane take up its own material from the bath at the rate $q$ per unit of membrane, and let machines build only machines. Show that the cell has a growing state with both parts only if $q < k$, and find its composition. What becomes of the shape when $q > k$?
4. **The crystal.** A crystal grows at a rate proportional to its surface. Show that it has no growing state in the sense of \eqref{eq:gs:4}. In what sense does it still make more of itself?
5. **Two tables.** In the least cell one may also write $F = K'z$, with $K'$ the table $M_{ij}$ of who makes what, less the losses. Show that $K'$ and $K$ have the same right eigenvector in the growing state, and that in general only $K$ has $\nabla V$ for its left one.

## Notes {.unnumbered}

The chapter assumes a held bath, a stirred interior, and a list inherited whole and without error. The last is a stated idealisation, removed in Chapter \ref{ch:he}. In \eqref{eq:gs:8} every step has its reverse, and food inside is neglected as a content. The loss rate $d$ is a net rate, that of falling apart less that of forming unaided, and the second is neglected. Infinite push is a limit, taken for convenience in Figure \ref{fig:least-cell}.

- Rates of degree one, the separate motion of the composition, and the exponential growth that follows are treated by [Lin, Kussell, Young and Jacobs-Wagner](https://pmc.ncbi.nlm.nih.gov/articles/PMC7668091), who call such networks scalable. They also show that growth requires at least one autocatalytic circuit. The use of Brouwer’s theorem here is elementary, and no priority is claimed for it.
- How steady growth depends on what triggers division is studied [here](https://arxiv.org/html/2510.05675v2). A rule for division that looks only at concentrations does not hold the size of cells fixed.
- The replacement number has the form of the number of new cases per case in an epidemic. Relation \eqref{eq:gs:7} assumes that parts can only help the making of other parts.
- The left eigenvector as worth, and its relation to control, are developed in Chapter \ref{ch:cg}.
- That growth requires a balance of supply against building is the common theme of models of bacterial growth. Equations \eqref{eq:gs:11} and \eqref{eq:gs:13} in this form were not found in a short search. No claim of priority is made.
- The time for a ribosome to make its own protein is [a rule-of-thumb estimate](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=107063), good to a factor of two or three. The decay of bulk protein is from [this entry](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=109924). The doubling time of 20 minutes is the usual textbook figure.
- Equation \eqref{eq:gs:13} was compared with an exact calculation for a counted cell, shown in Chapter \ref{ch:me}.

## Solutions {.unnumbered}

**1. Alone together.** Here $F_{1} = (k_{1} - d)z_{1}$ and $F_{2} = (k_{2} - d)z_{2}$, so \eqref{eq:gs:4} reads $(k_{1} - d - \lambda)z_{1} = 0$ and $(k_{2} - d - \lambda)z_{2} = 0$. If both amounts were positive, $\lambda$ would have to equal both $k_{1} - d$ and $k_{2} - d$, which differ. The solutions are part 1 alone, with $\lambda = k_{1} - d$, and part 2 alone, with $\lambda = k_{2} - d$. A mixture tends to the first, since the ratio $z_{2}/z_{1}$ falls as $e^{-(k_{1} - k_{2})t}$.

Now let part 1 be the common machine. It works at the rate $k$ and puts a share $f$ of its work into itself and $1 - f$ into part 2:

\begin{equation*}
\lambda = fk - d, \qquad \frac{z_2}{z_1} = \frac{1-f}{f}
\end{equation*}

Both parts are present, although part 2 does nothing for part 1. What has changed is that part 2 no longer depends on its own numbers. It is made because it is on the list. It is also a burden, since the growth rate is lower than it would be at $f = 1$.

**2. A longer chain.** In the growing state $z_{i} = f_{i}s$, where $s$ is the number of parts, and each part is lost at the rate $d$. So $\lambda + d = J/s$, or

\begin{equation*}
\frac{1}{\lambda + d} = \sum_i \frac{1}{k_i f_i}, \qquad \sum_i f_i = 1
\end{equation*}

By the Cauchy–Schwarz inequality,

\begin{equation*}
\Big(\sum_i \frac{1}{k_i f_i}\Big)\Big(\sum_i f_i\Big) \;\ge\; \Big(\sum_i \frac{1}{\sqrt{k_i}}\Big)^2
\end{equation*}

with equality when $f_{i}$ is proportional to $1/\sqrt{k_{i}}$. This is the best list, and it gives the stated $\lambda^{*}$. Each further part adds $1/\sqrt{k}$ to $(\lambda^{*} + d)^{-1/2}$. For $n$ parts of equal rate, $\lambda^{*} + d = k/n^{2}$. Twice as many steps in series make growth four times slower, once because there are twice as many parts to build and once because each has half the share.

**3. Membrane from the bath.** Absorb the factor $1 - e^{-X}$ into $p$ and $k$. Then

\begin{equation*}
\frac{dW}{dt} = (q-d)\,W, \qquad \frac{dM}{dt} = \frac{pW\,kM}{pW+kM} - d\,M
\end{equation*}

If $W$ is not zero, the first equation fixes $\lambda = q - d$. The second then requires $pWk/(pW + kM) = q$, or

\begin{equation*}
\frac{W}{M} = \frac{q\,k}{p\,(k-q)}
\end{equation*}

This is positive only if $q < k$. The state is stable: with less membrane than this the machines grow more slowly than the membrane, and with more they grow faster. The cell is an auxotroph for its membrane, and the membrane sets the pace. The machines only adjust their numbers to it.

When $q > k$ no supply of food lets machines keep up. The ratio $W/M$ rises without limit and the composition tends to membrane alone, a dead state. There is then more and more surface for the same contents. The cell must fold, put out tubes, or divide into ever smaller cells that hold ever less.

**4. The crystal.** Let $z$ be the number of molecules. The surface is proportional to $z^{2/3}$, so $F = cz^{2/3}$ and $F(sz) = s^{2/3}F(z)$, which is not of degree one. Equation \eqref{eq:gs:4} would give $\lambda = cz^{-1/3}$. This changes as the crystal grows, so no state keeps its rate. Instead $z^{1/3}$ rises in proportion to time, and $z$ as its cube. The relative rate of growth falls to zero.

A crystal still makes more of itself in that new layers copy the order of the old ones, and new surface is made by surface. It lacks a way to return to its first size. If something outside breaks it in two whenever it reaches $2z_{0}$ molecules, the pieces multiply exponentially, with

\begin{equation*}
\lambda = \frac{\ln 2}{T}, \qquad T = \frac{3\,z_0^{1/3}}{c}\,\big(2^{1/3}-1\big)
\end{equation*}

A stirred solution of crystals does this. The breaking is done by the stirrer, whereas a cell divides on its own account.

**5. Two tables.** Give all credit for building to the machines, which do it. With the contents in the order $M$, $W$,

\begin{equation*}
K' = \begin{pmatrix} fJ/M - d & 0 \\ (1-f)J/M & -d \end{pmatrix}
\end{equation*}

and $K'z = F$ by inspection. Also $Kz = F$, by Euler’s theorem \eqref{eq:gs:3}. In the growing state $F = \lambda z$, so both tables have $z$ as a right eigenvector with eigenvalue $\lambda$.

For the left eigenvector, differentiate \eqref{eq:gs:12} with respect to $z$:

\begin{equation*}
(\nabla V)\,K + F\cdot\nabla(\nabla V) = \lambda\,\nabla V
\end{equation*}

In the growing state $F = \lambda z$. Since $V$ is of degree one, $\nabla V$ is of degree zero and doesn’t change along $z$, so the middle term vanishes. Therefore $(\nabla V)K = \lambda\nabla V$.

The left eigenvector of $K'$ is (1, 0), because $fJ/M - d = \lambda$. It says that all the worth lies in the machines and none in the membrane. That is wrong: by \eqref{eq:gs:13} the membrane holds the share $1 - \alpha$. $K'$ records who does the work. $K$ records what would be lost if a little of a part were missing, and this includes the help a part gives to work done by others. The two agree only when each part’s output depends on its own amount alone.
