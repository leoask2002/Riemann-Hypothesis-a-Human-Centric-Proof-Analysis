# Shannon and reliable communication over a noisy channel

Noise can make individual symbols ambiguous while long messages remain distinguishable. Shannon's proof assigns whole blocks of symbols to messages, then compares the number of competing messages with the number of inputs compatible with a typical output. In modern notation for a finite discrete memoryless channel, capacity per use is C = maxₚ I(X;Y). Every rate R < C admits codes with error probability tending to zero. Shannon's original Theorem 11 expresses the converse in terms of equivocation and measures rates per unit time. The strict inequality is the operational claim used here. [Shannon, A Mathematical Theory of Communication (1948), §§2–7 and 11–13, Theorem 11 and Fig. 10](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)

### SH01 · Measure growth in possible messages on a logarithmic scale

In the introduction and §1, multiplying the alternatives available in successive time intervals adds their logarithmic amounts of information. A channel with m distinguishable symbols of equal duration initially offers mⁿ strings of length n.

- [Explicit] Nyquist related the permissible signaling rate to the logarithm of the number of current values in a telegraph code. Shannon names this work in his first footnote. [Nyquist, Certain Factors Affecting Telegraph Speed (1924), selection of codes](https://doi.org/10.1002/j.1538-7305.1924.tb01361.x)
- [Explicit] Hartley derived n log s for n successive selections from s symbols and argued for measuring the physical alternatives. Shannon attributes the logarithmic choice to him. [Hartley, Transmission of Information (1928), pp. 535–539](https://doi.org/10.1002/j.1538-7305.1928.tb01236.x)

### SH02 · Generate dependent symbols from a finite state

Sections 2–5 represent a source by transitions. A state stores the portion of the past that affects the next output. This makes it possible to compute long-run information production for sources with memory.

- [Direct] Markov counted vowel and consonant transitions in Russian verse and compared dependence across successive letters. The original article supplies a linguistic application. Shannon names the mathematical process, while a personal link to this particular study remains undocumented. [Markov, An Example of Statistical Investigation of the Text Eugene Onegin (1913), 2006 translation, pp. 591–600](https://doi.org/10.1017/S0269889706001074)
- [Direct] Paul and Tatiana Ehrenfest modeled redistribution by randomly moving one of a finite collection of objects. The current occupancy determines the next occupancy probabilities, an explicit finite-state mechanism in statistical physics. [Ehrenfest and Ehrenfest, Über zwei bekannte Einwände gegen das Boltzmannsche H-Theorem (1907), pp. 311–314](https://www.lorentz.leidenuniv.nl/IL-publications/sources/Ehrenfest_07b.pdf)

### SH03 · Average the logarithmic information of an outcome

In §6, outcome i has weight pᵢ. Grouping successive choices leads to the expression H = −∑ pᵢ log₂ pᵢ. Its role here is operational: entropy controls how many high-probability messages must be represented.

- [Direct] Gibbs averaged the logarithm of the probability density for a canonical ensemble and identified its negative as the analogue of thermodynamic entropy. His phase-space density supplies the averaging operation in a continuous mechanical setting. [Gibbs, Elementary Principles in Statistical Mechanics (1902), ch. XIV, equations (482)–(483) and the paragraph immediately following](https://en.wikisource.org/wiki/Elementary_Principles_in_Statistical_Mechanics/Chapter_XIV)
- [Direct] Boltzmann grouped microscopic arrangements by occupancy, counted the arrangements, and took their logarithm. The multinomial expression yields the same −∑ p log p dependence at leading order after normalization. Shannon cites Tolman's 1938 exposition for this statistical-mechanical connection. [Boltzmann, On the Relationship between the Second Fundamental Theorem and Probability (1877), §§I–II, translated original](https://doi.org/10.3390/e17041971)

### SH04 · Concentrate mass on strings with typical frequencies

Section 7, Theorems 3–4 and Appendix 3 pass from long-run frequencies to a high-probability set of strings with exponential size. For an independent finite alphabet, the average of −log₂ p(Xᵢ) tends to H, so typical word probabilities lie near 2⁻ⁿᴴ on a logarithmic scale. The Markov calculation uses transition frequencies.

- [Direct] Bernoulli proved that repeated independent trials concentrate empirical frequencies near their probabilities. This gives the binary independent prototype of the frequency step. [Bernoulli, Ars Conjectandi (1713), Part IV, ch. V, Basel edition](https://www.e-rara.ch/zut/content/titleinfo/2600091)
- [Direct] Birkhoff proved convergence of time averages in measure-preserving dynamics. Under ergodicity the limit is the space average, furnishing the dependent analogue for empirical rates. The conversion from frequencies to an exponential number of code candidates is the further coding step. [Birkhoff, Proof of the Ergodic Theorem (1931)](https://doi.org/10.1073/pnas.17.2.656)

### SH05 · Prove that a good object exists by averaging over constructions

In §13 and Fig. 10, Shannon averages the decoding error over assignments of messages to long channel inputs. If the mean error is small, at least one assignment works. For blocks with typical frequencies, the number of rival messages multiplied by their chance of being plausible decays exponentially when R < I(X;Y). Atypical blocks have probability tending to zero.

- [Direct] Erdős counted graphs with a large homogeneous vertex set and bounded their fraction below one to obtain a graph avoiding both a large clique and a large independent set. [Erdős, Some Remarks on the Theory of Graphs (1947), Theorem I](https://doi.org/10.1090/S0002-9904-1947-08785-1)
- [Direct] Siegel averaged lattice point counts. Applied to a centrally symmetric star body, the mean yields a lattice with no nonzero point in its interior under the relevant volume bound. The ensemble and bad event are both explicit. [Siegel, A Mean Value Theorem in Geometry of Numbers (1945), pp. 340–347](https://doi.org/10.2307/1969027)

### SH06 · Decide among candidate causes of an observed output

Section 13's first proof counts competitors in the fan of plausible inputs. Its subsequent equivalent formulation assigns the output to its most probable originating signal among the retained codewords. These earlier inference procedures explain two ingredients of that decoding rule.

- [Direct] Bayes computed a conditional distribution over possible causes after observing repeated outcomes. This is the posterior update needed to rank candidate inputs. [Bayes, communicated by Price, An Essay towards Solving a Problem in the Doctrine of Chances (1763), Proposition 9 and Scholium](https://doi.org/10.1098/rstl.1763.0053)
- [Parallel] Neyman and Pearson selected a rejection region by likelihood ratios for two simple hypotheses. For equiprobable inputs a likelihood comparison also orders candidate codewords, although the testing paper optimizes power at a specified size. [Neyman and Pearson, On the Problem of the Most Efficient Tests of Statistical Hypotheses (1933), §III](https://doi.org/10.1098/rsta.1933.0009)

### SH07 · Turn a distinguishability bound into a converse on rate

Section 12 defines equivocation as the remaining conditional entropy H(X|Y), and writes the delivered information as I(X;Y) = H(X) − H(X|Y). For a discrete memoryless channel over n uses, the entropy chain rule and conditional independence give I(Xⁿ;Yⁿ) ≤ ∑ᵢ I(Xᵢ;Yᵢ) ≤ nC. Thus even the best input distribution leaves at least the excess input entropy as equivocation. Theorem 11 in §13 states this converse in rates per unit time.

- [Parallel] Hartley bounded the information conveyed through physical systems by counting distinguishable selections and examining bandwidth and time. Shannon introduces a distribution over received signals conditional on each input. [Hartley, Transmission of Information (1928), pp. 535–563](https://doi.org/10.1002/j.1538-7305.1928.tb01236.x)
- [Parallel] Nyquist established signaling-rate restrictions for distortionless telegraph transmission, an earlier physical upper bound with deterministic separation conditions. [Nyquist, Certain Topics in Telegraph Transmission Theory (1928), AIEE Transactions 47, pp. 617–644](https://doi.org/10.1109/T-AIEE.1928.5055024)

### SH08 · Identify one threshold for achievability and converse

For a memoryless channel, the candidate fraction and code size in Fig. 10 produce the exponent R − I(X;Y). Maximizing the latter information quantity matches the converse. This matching of a random construction to the same sharp bound is the theorem-level claim tested here. The reviewed literature yielded two precedents for matching a limit to an attainable design, and no prior proof of Shannon's full capacity characterization.

- [Parallel] Nyquist derived a minimum bandwidth for unambiguous telegraph signaling at a given symbol speed and described ideal transmission characteristics that realize the limiting bandwidth in his model. The matching necessary bound and realizable design are an earlier communications example. His criterion is deterministic intersymbol separation. [Nyquist, Certain Topics in Telegraph Transmission Theory (1928), synopsis items 3–6 and distortionless transmission](https://www.lirmm.fr/~strauss/MasterEEA/Echantillonnage/Publi%20Nyquist.pdf)
- [Parallel] Gabor bounded the joint time and frequency spread of a signal and exhibited Gaussian-modulated elementary signals attaining the bound. He thereby paired a universal limitation with an extremizing construction in signal analysis. Shannon's limit concerns error probability across long noisy blocks. [Gabor, Theory of Communication (1946), Part I, uncertainty relation and elementary signals](https://genesis.eecg.toronto.edu/gabor1946.pdf)

### What the comparison explains

A telegraph engineer could already count possible signals. A probabilist could already guarantee an object by averaging. Shannon's proof makes the number of rival inputs, the size of a codebook, and the conditional law of the channel enter one count. That gives a specific answer to how familiar methods can yield a new theorem: a collision calculation turns the difference between two entropies into an attainable rate.
