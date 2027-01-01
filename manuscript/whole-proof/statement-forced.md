# How many minimum assignments are there, and what do they force?

Use the [solver](statement-solve.py) model on 67,726 classes of monomorphic theorems. Each class pays the full source span of one retained proof. Other members point to it. The objective includes classes that later become unreachable. These are claims about the reference graph, with no Lean rebuild. Run [statement-forced.py](statement-forced.py) after the solver with the same three arguments to produce `forced.json`.

## Counting assignments

Let $k_g$ count the members of class $g$ occurring in **some** minimum assignment. Pool their within-region `needs` arcs on the classes. Every minimum uses only these options. Any cycle among them lies in one strongly connected component of this union, since a cycle cannot leave its original solver region. Conversely, acyclic choices in each component combine freely. Hence costs minimize independently on those components.

There are 67,716 singleton components without loops and five pairs. In each pair reject mutually dependent choices, then retain the cheapest combinations.

| Classes | All combinations | Acyclic | Minimum |
|---|---:|---:|---:|
| 259651, 259652 | 20 | 12 | 10 |
| 261112, 261267 | 10 | 9 | 9 |
| 266930, 283320 | 12 | 10 | 10 |
| 361554, 1072654 | 4 | 3 | 2 |
| 441690, 456103 | 60 | 59 | 59 |

All singleton options tie within their class. Multiplying the last-to-first count ratios gives exactly
$\frac{59}{320}\prod_g k_g$ minimum assignments, a 4,383-digit integer. The JSON gives the histogram of $k_g$. Each assignment counts once regardless of the order used to schedule it.

## Forced paths and the price of containment

A mask records the exports reaching a constant, with 31 denoting all five. In every feasible assignment all five exports reach both 241935 and 241874. The certificate gives five prefixes, a common segment from 1484702 to 241936 and the two tails through 241935 or through 241925, 241921, 241920, 241874. All are original value links from consumer to prerequisite. The only replaceable sources along them form two classes of size two. The links 1484702 → 1484701 and 1484704 → 1484703 force the lower member in each pair, since retaining the higher would create a two-cycle. The aliases preserve those links.

Reaching a member forces its representative. The two destination classes each occupy a separate one-class solver region. Each has three candidates without internal requirements.

| Class | Unique minimum | Original mask | Cheapest with mask 31 | Span change |
|---|---:|---:|---:|---:|
| 227088 | 1484718 | 8 | 241935 | 16 → 22 |
| 241874 | 1484725 | 16 | 243715 | 4 → 5 |

Every minimum therefore raises both selected masks to 31. The retained link 1484718 → 1484717 also raises 1484717 from 8 to 31. **These are all the gains in every minimum.** Enlarge the three original masks to 31. Each is a singleton block and the only outgoing original reference from these three to a destination originally below 31 is the displayed link. All other individually optimal representatives already cover the union of their class's original masks. Thus the enlarged masks are inclusion-monotone from consumer to prerequisite along every retained edge and alias. They bound reach from every root by induction.

Requiring each export's reachable set to stay within its original set forces both representatives to have original mask 31. This costs at least $6+1$ by region independence. The two replacements attain the bound because every alias now respects the original masks. The exact minimum rises from **1,808,906 to 1,808,913**. Both replacements are unique at their prices, so the number of minimum assignments stays the same. The same argument prices any partial prohibition on new root–constant pairs. Charge six if it forbids a forced gain at 1484718 or 1484717, and one if it forbids a forced gain at 1484725.
