# Open questions {#ch:oq}

Part One described a cell by the state it returns to, doubled. Part Two described a machine by the cycle it returns to, unchanged, and a sequence by the errors made in copying it. Each description took the other as given. The cell was handed its list of parts, and the machine was handed its cell. **What is not understood about life lies almost wholly in the joining of the two.**

This chapter lists the questions that the book cannot answer. Each is put as sharply as the earlier chapters allow, with what is established on either side of it. Two of them, in Sections \ref{sec:oq:4} and \ref{sec:oq:5}, mark the places where present theory gives no purchase at all. The chapter has no problems, because every section is one. A reader who wishes to judge how far the subject is from completion, or from making a cell out of things that are not alive, may count them.

## Two descriptions {#sec:oq:1}

For a list of parts in a held bath, Part One gave

\begin{equation}\label{eq:oq:1}
L\,n = \lambda\,n, \qquad v\,L = \lambda\,v
\end{equation}

and with it the growth rate $\lambda$, the composition, and the prospects $v$ of every state. For a machine, Part Two gave the ratio of forward to backward turns, which is fixed by the bath alone. It also showed that a machine has no worth of its own, since every state of a cycle has the same prospects. Its worth is lent by the cell. For a sequence that is copied once in every generation it gave the rent,

\begin{equation}\label{eq:oq:2}
\rho = n_e\,\varepsilon \;\le\; \ln M - \lambda T
\end{equation}

where $n_{e}$ is the number of letters that matter, $\varepsilon$ the error made on each, $M$ the number of copies left by each working sequence, and $T$ the generation time.

In each of these results the other description appears as a constant. The operator $L$ contains the rates of every machine. The worth of a turn contains the cell. The number $n_{e}$ contains a judgement of which letters matter, and only the cell can make it.

To join them, one function is needed. Let $\xi$ stand for everything about a sequence that its surroundings can feel: the weight of its fold, the firmness of its grip, its rate of turning. Let $\beta(\xi,\,z)$ be the number of copies made in unit time of a sequence with parameters $\xi$, in a cell with contents $z$. Then the numbers $n(\xi)$ of sequences in each cell of a growing line obey

\begin{equation}\label{eq:oq:3}
\frac{dn(\xi')}{dt} = \sum_{\xi} n(\xi)\,\beta(\xi, z)\,Q(\xi \to \xi') \;-\; \lambda\,n(\xi')
\end{equation}

where $Q$ is the chance that a copy made from $\xi$ arrives at $\xi'$. This is equation \eqref{eq:mu:1} with one change. **The machines that make up $z$ are the sequences counted by $n$.** The things copied set the rates of copying (Figure \ref{fig:two-descriptions}).

![The two descriptions, and what each takes from the other.](figures/two-descriptions.pdf){#fig:two-descriptions}

Equation \eqref{eq:oq:3} is a way of putting the problem, and no more. Every question below is about what is needed to write it down, or to solve it, or to start it.

## Which sequences are machines {#sec:oq:2}

The first need is the map from a sequence to its parameters $\xi$. Chapter \ref{ch:ma} found what values a machine should have. Its grip should release near the geometric mean of two rates, and its fold should lie in a window set by the generation time. Chapters \ref{ch:se} and \ref{ch:mu} found the cost of finding such values. If a share $\Omega$ of all sequences has them, the cost is

\begin{equation}\label{eq:oq:4}
I = -\ln \Omega
\end{equation}

and the same $\Omega$ fixes how easily they are lost, since the share of sequences at $\xi$ times the chance of stepping to $\xi'$ equals the share at $\xi'$ times the chance of stepping back.

**Nothing in the book says what $\Omega$ is.** It has been measured in a few cases. Among $6 \times 10^{12}$ random chains of 80 amino acids, four families were found that bind ATP. This is about one in $10^{11}$, or 25 nats. For a chain of 104 that holds a haem in a bundle of helices, the count from the rules of design gives an upper bound of 250 bits, or 173 nats. The two tasks differ, and so do the two ways of counting. No theory says how many nats a stated task should need.

The fold of a natural sequence can now be predicted from the sequence, by programs trained on known structures. Enzymes have been designed that have no ancestor. In a set published in 2025, the best of the designed hydrolases reached a catalytic efficiency of $2.2 \times 10^{5}$ per molar per second. Natural ones reach $10^{8}$ on their own substrates. In the first round 2 designs of 129 were active, and in the third 20 of 132. These are feats of search. They yield sequences, and they do not yield $\Omega$.

The questions are these.

1. Let a job be stated in physical terms, as a free energy of binding and a rate of turning. What share of sequences of length $n$ does it, to within a few nats?
2. How does the share fall as the job is made harder? If it falls exponentially in some parameter, the mutation landscape has a temperature in that parameter. Is there a density of states for function, as there is for the energy levels of a solid?
3. A sequence is counted against a reference, and the reference is the bath. How much of the answer to the first two questions changes when the bath does?

## When the two can be solved apart {#sec:oq:3}

Suppose that the copying rate were a product,

\begin{equation}\label{eq:oq:5}
\beta(\xi, z) = a(z)\,h(\xi)
\end{equation}

The steady solution of \eqref{eq:oq:3} would then be the same in every cell. The sequences could be found with no cell in the problem, and the cell would need only the mean of $h$. This book was written as though \eqref{eq:oq:5} were true. Part One held the list fixed, and Part Two held the cell fixed.

Where \eqref{eq:oq:5} holds, a sequence carries no information about the cell it is in. Over any set of cell states for which the solution of \eqref{eq:oq:3} is the same, the mutual information between sequence and state is zero,

\begin{equation}\label{eq:oq:6}
I(\sigma; z) = \Big\langle \sum_{\xi} p_z(\xi)\,\ln\frac{p_z(\xi)}{\bar p(\xi)} \Big\rangle_z = 0
\end{equation}

where $p_{z}$ is the distribution of sequences in state $z$ and $\bar{p}$ its mean over the states. **The directions in which the problem separates are those in which a sequence says nothing about its cell.** Whatever a sequence knows of its cell lies in the remainder, and there the two descriptions must be solved together.

With $\beta$ fixed, equation \eqref{eq:oq:3} is linear. Its growth rate is the greatest value of a known expression, the mean rate of copying less a loss to errors, taken over the ancestors of the living. When the copier is among the copied, \eqref{eq:oq:3} is no longer linear in the composition. It is still of degree one, since twice the contents make twice the copies. It is therefore an equation of the kind $F(z) = \lambda z$ of Chapter \ref{ch:gs}, with a list as long as the number of sequences.

4. Does a maximum principle survive when $\beta$ depends on what is copied?
5. How many growing solutions does \eqref{eq:oq:3} have in a given bath? Each is a kind of cell. Part One observed that the bath allows a living state without deciding it. Nothing in the book bounds the number of states allowed.
6. A sequence that is copied quickly and does nothing is favoured inside one cell and is fatal to a line of cells. Division sorts the two. The rent of Part One was found for lines of cells. What rent does a cell pay, in growth, to hold its sequences against others that are copied faster within it? Models of this exist. A statement as general as \eqref{eq:oq:2} does not.

## Basins {#sec:oq:4}

A sequence in a cell is somewhere. It may be dissolved, or lie in the membrane, or be clumped with others like it, or be bound along another polymer. Its parameters differ from place to place. A chain that does nothing in water may be a channel in a membrane. So the space of sequences is divided into basins, according to the place that draws each sequence most, and $\xi$ has to be given basin by basin.

Something is known about where a single chain goes. For a stretch of protein, the free energy of entering a membrane is nearly a sum over its letters. It has been measured letter by letter. Whether a chain clumps, or joins a droplet, can be guessed from its composition with fair success.

What is not known is the rest, and it is the first place where present theory stops.

7. **The basins are made by the sequences that fall into them.** A droplet exists because of the chains that condense in it. A membrane changes with the chains that enter it. The equilibrium of a mixture of many components is partly understood. Such a mixture can hold more phases than it has components, and the number is related to the unstable modes of its matrix of interactions. For a mixture that is driven, a recent review calls the matter largely unexplored, and growth makes it harder. Given the contents $z$ of a growing cell, how many places are there in it, and what is in each?
8. Growth dilutes everything at the rate $\lambda$. A droplet in a growing cell must therefore be fed at that rate to persist, and its tendency to coarsen competes with the division of the cell. Models of droplets that are fed and that divide have been made. Is there a law for the places in a growing cell like the one for its membrane, where growth acts as an outflow?
9. The place of a molecule is information that the cell holds. It is at most the logarithm of the number of places, for each molecule, and it is written in the sequence, where it pays rent. Does the number of places that a cell can keep apart bound the number of jobs its list can describe?

Part One set these questions aside in two steps. Positions were left out wherever mixing is fast. Crowding was absorbed into the rate constants, because a growing state keeps its proportions. The second step absorbs how much of each thing there is. It cannot absorb where the things are. In this book a cell is a point with a skin, and no one knows how to write $\beta$ for a cell that is more.

## The membrane in motion {#sec:oq:5}

Chapter \ref{ch:mb} took the membrane as a surface with a given area for each unit of volume, $s$, and given permeabilities. It found what such a surface must do. Food must cross it more easily than the contents do, by a stated ratio, and growth itself then acts as a pump. Division was an event that shares out the contents. How the membrane moves was left alone, and this is the second place where present theory stops.

**Division has been produced, observed and prescribed. It has not been derived.** The shape of a closed membrane of given area, volume and preferred curvature is an old problem of equilibrium, and it is solved. In vesicles as large as cells, a neck closes and then breaks when a single kind of bound protein raises the preferred curvature far enough. Bacteria that have lost their walls divide with no division machine, provided that they make membrane faster than volume. Vesicles of fatty acid that are fed grow into threads and break when the liquid is gently stirred.

Against these stands the smallest cell that has been built. With 473 genes it divided into pieces of every size. Seven more genes made its division regular. Two of them belong to the known division machine, and the function of the other five is unknown. The most complete computed model of that cell prescribes the dividing shape as two overlapping spheres. A calculation of the shape from bending energy was tried there, and it gave shapes longer than the ones seen.

10. Given the area, the volume and the composition of a growing membrane, what is the chance in unit time that it divides, and into what sizes? The preferred curvature has to follow from the contents, and the breaking of the neck needs a rate.
11. What makes the cycle repeat? The growing state of Chapter \ref{ch:gs} keeps its proportions at any size. To keep its size and shape as well, division must return the cell to its starting size, generation after generation. One case is solved. A vesicle of fixed preferred curvature that stays near its shape of least energy becomes two equal spheres at doubling only if one number, made of the doubling time, the permeability to water, the stiffness and the curvature, has a certain value. What is not known is why a cell whose contents set all four should meet such a condition and go on meeting it.

A membrane is also a mixture in two dimensions, and it can separate as a liquid in three dimensions can. Cells appear to hold their membranes close to the point of separation. In yeast grown at 20, 25 and 30 degrees, the membrane of the vacuole separates at 32, 40 and 47 degrees. A margin of 12 to 17 degrees is kept. Near such a point a small cause has a large effect, and it is hard to believe that the margin serves no purpose.

12. Why should a cell hold its membrane near a transition, and what does it pay to do so? A theory of how a cell senses its surroundings would presumably begin here. A part of this book on the phases of membranes and on signalling can be written when that is understood. It isn't yet.
13. The fluctuations of a membrane at rest are tied to its response to a push. The membranes of red blood cells flicker more than this relation allows. For a membrane that is growing, what replaces the relation?
14. A membrane with no machines in it must leak in order to feed the cell. A membrane that holds what the cell makes must be tight. Lipids with two chains tighten a membrane of single chains, and vesicles that contain some of them grow at the cost of those that do not. Each step from a leaky membrane to a tight one with machines to carry food across must itself be a growing state. Is there such a sequence of steps?
15. A machine enters a membrane that already exists, and it faces the way the membrane directs. This is inheritance that is not in the list. Chapter \ref{ch:he} counted the information passed on through lists. How much is passed on through the state?

## Gaining a part {#sec:oq:6}

Part One found when a part is kept. Its gain in growth must exceed its rent. It also found what a line of cells has to spend on finding a new part, the search potential, which is the logarithm of the number of cells added to the growth left over after rent. It did not find whether the next part is ever within reach.

A step from a list $A$ to a list with one part more changes the distribution of sequences from $p_{A}$ to $p_{B}$. Its cost is

\begin{equation}\label{eq:oq:7}
I(A \to B) = \sum_{\xi} p_B(\xi)\,\ln\frac{p_B(\xi)}{p_A(\xi)}
\end{equation}

16. Is there a staircase? That is, a sequence of lists, each of them a growing state, in which every step costs less than the search potential of the state before it, running from a few parts to a cell.
17. Growth sets no least number of kinds of part. It limits how simple the food can be. A staircase would therefore begin on food that is nearly finished, and it would descend toward simple food as parts are added. Is each step toward simpler food one that pays?
18. Can one whole step be shown? What is wanted is a setting in which list $A$ is not kept and list $A$ with $B$ is, with both simple enough for $\lambda$ to be computed from the physics on each side. None was found in preparing this book.

Whether the steps are small enough is a property of $\Omega$ and of $\beta$. These questions wait on those of Sections \ref{sec:oq:2} and \ref{sec:oq:3}.

## A list and its reader {#sec:oq:7}

Every known cell keeps its list in one polymer and does its work with another. A machine reads the first and makes the second, and that machine is itself on the list. The book has treated lists, and it has treated machines. It has not said why there should be two polymers, or how the letters of one came to stand for those of the other.

The rent sharpens an old difficulty. A list is held only if $n_{e}\,\varepsilon$ is less than $\ln M$. A reader that makes few errors is long, and a long reader is a long list. Let the reader need $n_{r}(\varepsilon)$ letters to reach the error $\varepsilon$. Then

\begin{equation}\label{eq:oq:8}
\big[\,n_r(\varepsilon) + n_0\,\big]\,\varepsilon \;\le\; \ln M
\end{equation}

where $n_{0}$ counts the letters for everything else. Whether \eqref{eq:oq:8} can be met at all depends on how fast $n_{r}$ rises as $\varepsilon$ falls, and this is a fact about machines that is not known.

The smallest copier found so far shows where matters stand. It is an RNA of 45 letters, which makes its own complement and itself from pieces three letters long, and in one place six, with an error near 0.06 on each letter. If every letter mattered, its rent would be $45 \times 0.06$, or 2.7 nats in each copy. Each working molecule would have to leave fifteen copies to stand still. In 72 days it made 0.002 of one.

19. How long must a reader be to copy with a given error? This is $n_{r}(\varepsilon)$, and with \eqref{eq:oq:8} it decides the shortest list that can hold its own reader.
20. When does it pay to keep the list and the machines in different polymers? A template must open to be copied. A machine must stay folded long enough to work. The window of stabilities in Chapter \ref{ch:ma} suggests that one chain does both jobs poorly. That argument has not been turned into an inequality.
21. How does a correspondence between two alphabets begin? In a bath of the amino acids that form most easily, about half are glycine, so the distinction that pays most is glycine against everything else. Chapter \ref{ch:se} showed this. It did not show how any distinction comes to be made by a machine that the distinction itself describes.

## Starting {#sec:oq:8}

A dead mixture stays dead. A state with a part missing is also a solution of the equations of Chapter \ref{ch:gs}, and food builds nothing that needs a machine which is not there. To start a cell is to prepare a state whose prospects $v$ are greater than zero.

The laboratory has done the following.

| What was done | What it shows | What was inherited |
| --- | --- | --- |
| A genome was made chemically and placed in a living cell of a related kind, 2010 | A list can be written from the outside | The whole state: membrane, machines, arrangement |
| The list was cut down to 473 genes, 2016 | A cell needs few kinds of part | The state. The function of 149 of the genes was unknown |
| A mixture of 36 purified proteins and ribosomes makes protein from DNA. Fed continuously, it has renewed up to 7 of its own proteins | Part of the cycle runs outside a cell | Every part, purified from cells. The first mixture had at most a tenth of the capacity to renew all 36. Improved ones are estimated to have enough, which has not been shown, and the ribosomes are still supplied |
| Both halves of the ribosome were made and assembled in one mixture, 2025 | The largest machine can be built outside a cell | The mixture that built it |
| An RNA of 45 letters copies itself and its complement, 2026 | A copier can be short | Nothing, but the replacement number is far below one |

: What has been done in the laboratory. {#tbl:done}

**No cell has been started from parts that were not themselves taken from cells.** In each row either the state was inherited, or the number of replacements made by a part in its lifetime is less than one.

22. How small is the smallest seed, and how exactly must it be composed? For a known $L$, equation \eqref{eq:oq:1} gives $v$ for every composition. The seeds are the compositions for which $v$ is appreciable. For no real list is $L$ known.
23. A seed is an arrangement as well as a composition. Machines must face the right way in a membrane that is already closed. This returns to Sections \ref{sec:oq:4} and \ref{sec:oq:5}. Can the order of assembly be chosen so that each stage is stable enough to wait for the next?
24. Without a chemist, a seed must form by chance. If food builds nothing until a seed is there, its rate of forming is at most of the order of a rate of decay times $e^{-G}$, where $G$ is the free energy of the smallest seed above the bath. Whether life starts readily or almost never is then the size of this one number, and it waits on Sections \ref{sec:oq:2} and \ref{sec:oq:6}. Where food can react without a seed the bound fails, and that chemistry has to be counted too. Physics cannot say what happened. It should be able to say what could.

## What was assumed throughout {#sec:oq:9}

Three assumptions were made in every chapter, and each of them conceals a subject.

The bath was held. Cells that change their bath change one another’s rates, and $L$ then depends on $n$. Equation \eqref{eq:oq:1} is no longer linear, and $\lambda$ is no longer what selection raises.

The cells were independent and their lines never joined. Cells that exchange parts of their lists do not have lines in the sense used here, and the rent was computed for lines.

The numbers were large wherever a mean was taken. At the edge of growth, where a newborn cell holds a few copies of some part, chance decides, and the edge is where the questions of Sections \ref{sec:oq:6} and \ref{sec:oq:8} are asked.

Ecology and population genetics have theories of the first two. How they join to the description of a growing state has not been treated here.

## How close {#sec:oq:10}

| Question | Established | Missing |
| --- | --- | --- |
| Which sequences are machines | What a machine should be. The cost of finding it, given $\Omega$ | $\Omega$ itself, for any stated job |
| Solving cell and sequences together | Each alone. The condition \eqref{eq:oq:5} under which they separate | Existence, number and stability of joint solutions |
| The arrangement of the contents | Where a single chain goes. Mixtures at equilibrium | The places in a growing cell, made by its own contents |
| The membrane in motion | What a fixed membrane must do. Shapes at equilibrium | A rate of division. A reason for the nearness to separation |
| Gaining a part | When a part is kept. What a line can spend on search | Whether any step is affordable. One step shown whole |
| A list and its reader | The rent on a list | The length of a reader. Why two polymers. The code |
| Starting | That a dead state stays dead. Prospects, for a known $L$ | $L$ for any real list. A seed. A cell made from parts |

: What is established, and what is missing. {#tbl:how-close}

Everything in the middle column concerns a cell whose list is given, or a machine whose cell is given. Everything in the last column concerns the two at once.

None of these questions is known to need physics beyond what the book has used. Several need measurements that have not been made, and several need mathematics that does not exist. Whether that amounts to being close is left to the reader.

## Notes {.unnumbered}

This chapter reports no new results. Equations \eqref{eq:oq:3}, \eqref{eq:oq:5}, \eqref{eq:oq:6} and \eqref{eq:oq:7} restate the problem in the notation of the book, and \eqref{eq:oq:8} is the rent of Part One applied to a reader. The numbered questions are open to the best of a search made in December 2026, which was not exhaustive. Corrections are welcome.

- Equation \eqref{eq:oq:3} with fixed $\beta$ is Eigen’s. The maximum principle for it is due to [Hermisson, Redner, Wagner and Baake](https://doi.org/10.1006/tpbi.2002.1582). The mutation landscape, the basins, and the reading of sequence information as mutual information with the state of the cell are ideas of J. M. Brisendine, developed in unpublished work on which Sections \ref{sec:oq:1} to \ref{sec:oq:4} and 6 draw. That work is unfinished, and nothing from it is quoted as a result.
- The ATP-binding proteins are those of [Keefe and Szostak](https://doi.org/10.1038/35070613). The estimate of 250 bits is from [Brisendine and Koder](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856154). The designed hydrolases are those of [Lauko and co-workers](https://doi.org/10.1126/science.adu2454).
- The free energy of entering a membrane, letter by letter, was measured by [Hessa and co-workers](https://doi.org/10.1038/nature03216). The state of the theory of mixtures with many components, and its open problems, are taken from the review by [Jacobs](https://arxiv.org/abs/2305.03150). Droplets that are fed and divide were treated in theory by [Zwicker, Seyboldt, Weber, Hyman and Jülicher](https://arxiv.org/abs/1603.01571).
- Equilibrium shapes of vesicles are the work of Helfrich, and of Seifert and Lipowsky. Division of vesicles by one bound protein is from [Steinkühler and co-workers](https://doi.org/10.1038/s41467-020-14696-0). Division of bacteria without walls is from [Mercier, Kawai and Errington](https://pmc.ncbi.nlm.nih.gov/articles/PMC4244569), who leave the mechanism of the break outside their study. The condition for two equal vesicles at doubling is due to Božič and Svetina. It is stated in [this study of vesicles that reproduce](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833773). Threads of fatty acid are from [Zhu and Szostak](https://doi.org/10.1021/ja900919c). The seven genes are from [Pelletier and co-workers](https://doi.org/10.1016/j.cell.2021.03.008), who state that their study could not identify what the gene products do. The computed cell is that of [Thornburg and co-workers](https://doi.org/10.1016/j.cell.2026.02.009), read here in its [preprint](https://www.biorxiv.org/content/10.1101/2025.06.10.658899).
- The temperatures for the yeast vacuole are from [Leveille, Cornell, Merz and Keller](https://pmc.ncbi.nlm.nih.gov/articles/PMC8795566), who give reasons to think the transition matters and say that its use is still to be tested. That red blood cells flicker beyond what equilibrium allows was shown by [Turlier and co-workers](https://doi.org/10.1038/nphys3621), who compared the fluctuations of the membrane with its response to a force. The effect of two-chain lipids is from [Budin and Szostak](https://doi.org/10.1073/pnas.1100498108).
- That life began on nearly finished food and moved toward simple food was proposed by [Horowitz](https://doi.org/10.1073/pnas.31.6.153).
- The difficulty in Section \ref{sec:oq:7} is Eigen’s. That real molecules tolerate many errors, which eases it, was shown by [Kun, Santos and Szathmáry](https://doi.org/10.1038/ng1621). The conflict between folding and serving as a template is discussed by [Ivica and co-workers](https://doi.org/10.1007/s00239-013-9584-x). The RNA of 45 letters is that of [Gianni and co-workers](https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777). Its fidelity was 94.1% on each letter for the complement. The two syntheses were run separately, with yields of 0.24% and 0.17% in 72 days, and the authors estimate that a fidelity near 97.4% would be needed to hold a sizeable population. The origin of the code is reviewed by [Koonin and Novozhilov](https://pmc.ncbi.nlm.nih.gov/articles/PMC3293468). A recent proposal is that of [Carter and co-workers](https://academic.oup.com/gbe/article/17/6/evaf095/8157605). The share of glycine is from [Higgs and Pudritz](https://arxiv.org/abs/0904.0402).
- In Section \ref{sec:oq:8} the rows are from [Gibson and co-workers](https://doi.org/10.1126/science.1190719), [Hutchison and co-workers](https://doi.org/10.1126/science.aad6253), [Lavickova, Laohakunakorn and Maerkl](https://pmc.ncbi.nlm.nih.gov/articles/PMC7733450) with [Ganesh and Maerkl](https://doi.org/10.1101/2024.04.03.587879), [Kosaka and co-workers](https://doi.org/10.1038/s41467-025-55853-7), and Gianni and co-workers. The cell of 493 genes that followed [still has many genes of unclear function](https://pmc.ncbi.nlm.nih.gov/articles/PMC6609329).
