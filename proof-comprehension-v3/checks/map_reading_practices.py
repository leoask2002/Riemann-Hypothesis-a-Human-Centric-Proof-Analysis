"""Rebuild V3's study and method crosswalks from V2 and verify the cited V3 locations.
Run: python proof-comprehension-v3/checks/map_reading_practices.py
The original study findings and limits are copied verbatim. The new fields describe editorial choices.
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
V3 = HERE.parent
V2 = V3.parent / "proof-comprehension-v2"

FILES = {
    "a": "chapters/01-one-zero.md", "b": "chapters/02-analytic-windows.md",
    "c": "chapters/03-arithmetic-window.md", "d": "chapters/04-geometric-comparison.md",
    "e": "chapters/05-five-conclusions.md", "f": "chapters/06-reconstruct.md",
    "g": "review/solutions.md", "h": "review/reading-and-benchmarks.md",
    "i": "review/specialist-witnesses.md", "j": "review/coverage.md"}
# Map a compact authoring key to a heading. Refuse to publish if its destination has moved.
LOCATIONS = {
    "a1": "What would expose the zero?", "a2": "How strong does the upper bound need to be?",
    "a3": "The promise to carry into the next chapter",
    "b1": "What the arithmetic chapters must deliver", "b2": "How the prime sum records the zero",
    "b3": "Why an upper bound alone is enough",
    "c1": "Follow the character through one changing field",
    "c2": "Choose the interval before testing a field", "c3": "Why one interval works for all finite prime sets",
    "c4": "Move the window to the scale geometry measures", "c5": "Deliver one host with both properties",
    "d1": "Make two periods comparable", "d2": "Choose one grid, one family, then a host at each scale",
    "d3": "What chain length buys", "d4": "Average the excess and keep the survivors",
    "d5": "Pay the losses and hand the bound to analysis", "e1": "First recover the half-plane for every character",
    "e2": "Carry a left-half-strip zero to the right", "e3": "Match each output to its exact scope",
    "f1": "Start from the suppliers", "f2": "Change one condition at a time",
    "g1": "A forward account", "g2": "The six changes", "h1": "Three precedents from long proofs",
    "h2": "Which learning evidence changes the page?", "h3": "Test the transitions without the chapters",
    "h4": "What changed on independent rereading?", "j1":"Check the full project dependency boundary", "j2":"Check the reasons at each junction",
    "j3":"How the statistics affected the pictures", "i1": "What remains inside the boxes",
    "i2": "Which theta period can be evaluated?", "i3": "How large can the geometric lattice be?"}
STATUS = {"I":"Implemented", "A":"Adapted", "O":"Optional", "H":"Inherited from earlier edition",
          "L":"Interpretive limit"}
# I = directly visible feature; A = related but materially changed treatment; O = an available
# reader choice, not a required intervention; H = retained for provenance/earlier resources;
# L = constraint on an inference, never a claim that this research validated the new edition.
STUDIES = {
"context": """I a1 The book introduces the candidate zero before the prime sum and asks what would expose it.
I h3 The transition check asks for the same fixed-level sum on every point of the window and the common host behind it.
A e2 The fully worked conductor-5 example is followed by a case requiring a different decision; the V2 background diagnostic remains optional.
A f2 The changed cases distinguish transport, uniformity and reflection. The proposed score records a warrant alongside the conclusion.
H h2 The entry diagnostic belongs to the earlier itinerary. V3 instead gives a worked example and lets a specialist skip to its variant.
I f1 The reader must identify the supplier and consumer from memory before consulting the linked source calls.
L d5 The four terms are grouped by mathematical role; this grouping supplies no measurement of working-memory capacity.
L g2 Reattempt the particular broken inference with new values. The budget contains no allowance derived from generic memory training.
O g2 A reader can record time separately when using these exercises; the V3 rubric assigns credit to mathematical answers.
A f2 Independent cases 1, 4 and 6 change the zero, scaling and modulus. Case labels still provide orientation, so these are cued near transfers.
I e2 The labels track the character, its evaluation point and conductor before and after reflection.
A a2 The closer-zero example forces a new epsilon. V3 grades the changed conclusion and reasoning; strategy flexibility has no separate numerical scale.
A b1 A solved target-to-level diagram precedes the one-good-point counterexample. The prior singleton-versus-family practice is in V2.
O b1 An expert can enter the symbolic window criterion first and then reopen the numerical example in Chapter 1.
I a3 The whole-window quantifier sits beside the favorable-point counterexample and the changed exponent margin.
I a2 The exponent axis shows numerical order, its caption explains the moving marker and the cited source gives the quantified inequality.
I f1 Reverse the reading order while keeping the implication from suppliers to mathematical conclusions.
L h2 The visual, linear text and symbol choices target distinct questions. No estimated time savings are assigned.
O e2 Trace s to 1-s or say the three changes aloud, then specify the inverse character in the answer.
A f2 Solve the closer-zero warrant and compare with the separate key. V3 keeps the actual explanation as the score.
A h3 Reconstruct character, interval and uniformity across chapter boundaries after covering the preceding page.
H g2 The earlier ten-day defense asks for a predicted score. The V3 rubric collects first-attempt warrant and conclusion.
I g2 The separate answer distinguishes a valid numerical bound from a valid choice below the admissibility ceiling.
L g2 A hesitation while changing a cutoff has no score. Credit depends on the inequality and where it breaks.
A h3 Stops occur at specific outputs such as the common host. The explicit allowance for those stops belongs to the V2 itinerary.
L h4 The repeat-after-a-delay exercise leaves actual sleep timing open.
L h3 The prime-set and fixed-window questions still have to be answered after any break in study.
L h4 The reread records editorial results. There are no measurements of readers’ retained knowledge in this edition.
A g2 The adapted rubric scores mathematical warrants and five whole-route requirements. It does not recreate all seven V2 scoring dimensions.
I g1 Alternative valid orders of the explanation are accepted when the same logical joins can be recovered.""",
"proof": """A f1 The forward reconstruction asks how the pieces establish the result; the separate source checks answer questions about formal validation.
I e3 The public wrappers, cosine boundary and excluded trivial zero each have distinct jobs. The pinned statements remain inspectable.
I c2 The Galois-row paragraph traces the conditional window theorem back to its actual row, open-image and base-change inputs.
L h2 A reader may skip a known calculation or consult the separate specialist atlas. Its placement is a design choice.
L h4 The source checks and the unaided reconstruction test answer different questions and have separate evidence.
I f2 Reconstruct conductor descent for a changed character and locate the failure at a trivial zeta zero.
I a1 The short two-branch overview precedes a local sign argument and a changed-order problem.
O a2 A numerical or symbolic account of the marker positions works if the order of theta and epsilon is recovered.
L h3 Identifying a chart visually earns no warrant; the interchapter questions ask what must survive.
O e2 A hand trace can accompany the conductor, character and point changes without altering the test.
L h2 Every essential picture has linear prose or mathematics available; no gesture is required by the rubric.
I h3 The handoff table explicitly changes the scale, quantifier or character to expose a broken interface.
A g1 The seven-sentence account is followed by six detailed changed cases, separating overall causal order from local mathematical detail.
O f1 A spoken reconstruction is an available way to attempt the seven-sentence task. V3 records the mathematical content.""",
"neuro": """L h2 The neuroimaging work supplies no coefficients for graph ranking or study-time weights.
I e2 The reflection diagram is translated into the modulus, character and complex point in the adjacent text.
L h2 Equations provide a symbolic route through the endpoint argument. Performance on an aphasia task cannot validate proof comprehension.
L g2 In the scoring guide the conclusion and warrant carry the points; no grammar-based or imaging-based adjustment is specified.
I a2 The visual spacing of four markers is followed immediately by numerical inequalities and a changed beta.
L d5 A square-root intuition goes on to an exact four-term error calculation before it can be used in the analytic proof.
O h3 Retrieve the previous output before reading its named consumer; this choice has no measured neural-intervention effect here.
I c4 Separate the arithmetic scale z and host scale x, then justify their interval inclusion and cutoff inequality.
O i1 A reader can compare an earlier local-to-global argument with the tower input, then name the hypotheses that would have to transfer.
L h4 The proposed delayed return has no duration inferred from an animal schema experiment.
I b3 The moment calculation and its pole comparison stay together, with the short whole-proof introduction available separately.
O h3 At a chapter boundary the reader may retell what was fixed and what remained free before checking the row.
I c2 The order of fixed character, depth, prime pair, window and eligible fields is named directly around the chart.
L h3 Stops between sections include a reconstruction of the step linking them; recognition of each isolated diagram earns no evidence of that link.
O b2 Readers familiar with the explicit formula can begin with the logarithmic derivative, then identify what changes for one-sided windows.""",
"learning": """I g2 The scoring instructions preserve the first attempt and ask for a changed-case retelling on the next day.
A f1 Set the figures aside and give a forward account. A sketch is possible but the V3 task specifies a short account.
O f1 A diagram can accompany the forward reconstruction. It must still express the essential five joins reflected in the key.
I f2 Case 1 changes beta and theta and asks whether the former choice of epsilon still works.
L f2 The six cases target nearby proof changes; performance would not establish general transfer to unrelated domains.
I g2 Consult the separate worked key after answering, then vary one parameter and reconstruct the missed warrant.
H h4 Week-two scheduling belongs to the earlier ten-day itinerary; V3 asks for a delayed reattempt without prescribing the full timetable.
L h2 The original retrieval timing does not determine an optimal proof-reading interval.
I f2 The mixed cases on exponents and conductor come after their individual worked chapters.
O f2 A reader can mix the order of the conductor, window and pole questions for additional practice.
L h2 Interleaved questions provide an opportunity for discrimination; this course has no classroom replication estimate.
I f2 The main chapters teach a complete argument coherently, then the mixed cases require choosing among similar-looking repairs.
L h2 Retrieval and worked restudy can be alternatives after an error; no single ranking of them for RH has been measured.
L h4 The course offers changes, recall and feedback. Their separate benefits have not been observed in this cohort.
I a2 Work the initial exponent example completely, then ask the reader to repair the changed candidate in the assessment.
A h2 Experts may start with the changed case; the separate solution still requires the same logical conditions.
A f2 The cutoff example in Chapter 3 is complete. Here the reader supplies the comparison unaided; there is no intermediate fading condition.
I a2 The x≥1 condition licenses increasing the exponent to theta. The exercise repeats the reasoning with a smaller gap.
I d4 The subgroup-of-order-three example is solved, then a different subgroup tests the same operation.
A b3 The exact inequalities and analytic estimate give the reader a place to restudy before trying changed derivative orders again.
O b1 Formulate a candidate window condition before inspecting the actual all-points criterion; the worked counterexample provides feedback.
O g2 Generation is followed by access to a mathematical comparison and an independent retry.
L h4 An unresolved analytic step can be reopened at its pinned proof; there is no reward for prolonged struggle.
L h4 Active time and delayed accuracy would need separate observations. An efficiency result from geometry tutoring supplies no conversion into study hours.""",
"dialogue": """O e2 Two readers may independently predict the corrected character and modulus, discuss, and then test themselves on Chapter 6 case 6.
O i1 A solitary reader can inspect the precise specialist producer after an initial answer.
A f1 The V3 task explicitly asks for an unaided individual retelling. Tracking paired preparation belongs to the V2 practice.
O h3 A listener can write the objection that two good hosts need not coincide and test it on a two-host counterexample.
L g2 A changed answer earns its warrant point when the reason is supplied. Agreement between readers alone cannot supply that reason.
O h3 Two specialists can exchange the fixed-character and finite-set contracts. Each still has to recover the actual join.
I f1 The forward account can be written by a reader working alone; recording a presentation is unnecessary.""",
"attention": """I d5 The table defines n, u, v, m, k and the scale assumptions close to the errors they control.
L b3 The caption locates the kernel peak and explains the scale; the equation remains available independently.
I a1 The introduction follows a candidate zero immediately. The comparison with historical proofs is on a separate page.
L h1 Historical precedents appear where they illuminate a particular join or a missing hypothesis.
I e2 The source, formula and prose give a linear way to follow the character when a reader cannot use the drawn route.
O h2 A reader can revisit the order from linear prose and equations. This edition has no tested audio or tactile rendering.
I c4 The rescaling has its own section with one requirement and its mathematical reason per row.""",
"formal": """H h2 The prior graph explorer is an optional navigation aid. In V3 the changed-case chapter tests the underlying reason.
I g1 The key accepts alternative valid explanation orders while the pinned source preserves the actual argument selected in Lean.
A e3 The two public zeta wrappers are identified by their shared proof term. Full Lean is reached through source links rather than duplicated inline throughout.
O i1 A reader can open the producer of any selected specialist input when the compressed route conceals a needed hypothesis.
L h3 The reader can retell the arrows as a sequence of warranted implications and apply the adjacent change test."""}

METHODS = {
"Mathematical practice": ("methods/mathematical-practices.md", "| Practice |", """I h3 Work backward from the needed whole-window claim and forward from the arithmetic host to locate the missing comparison.
I b3 Follow the normalized derivative both as a Laplace integral and an isolated-pole coefficient. Require the same k.
I j2 The signed-moment and common-host entries distinguish knowing the argument’s job from justifying the actual inference.
I h1 Apply the PFR blueprint precedent by checking character, modulus and excluded point at the reflection call.
I j1 The five source cones and the independent reports have separate scopes. The endpoint chapter opens below the five actual wrappers.
I d3 Minimize the larger of a and 1−a, then compute the epsilon losses required by the actual geometric inequality.
I e3 Split the strip by side of the critical line and recover the separate zeta boundary exclusions.
I b1 Substitute one favorable point for a whole late window and follow the failure to the integral estimate.
I d4 Compute an average in a cyclic group, then account for surviving characters outside the retained set.
I h1 Apply the Flyspeck comparison to the conditional late-window obligation and its two separately sourced inputs.
I j1 Rebuild all five dependency sets and compare memberships and distances. The individual mathematical warrants are tested separately.
I b3 Retain the window-width-dependent scale in the kernel figure and compare both exponential rates.
I d5 Restore the small powers suppressed by the square-root model and recover positive 9-epsilon slack.
I c4 Prove both the interval inclusion and cutoff inequality. The plus-three versus minus-one margins expose the difference.
I f1 Retell the argument forward from suppliers and test a counterexample at each critical junction."""),
"Clustering investigation": ("methods/clustering-in-practice.md", "| Analysis already carried out |", """H j3 The original Jaccard, weighted-overlap and containment results remain available via the nine-investigation link. V3 does not infer equality of two premises from overlap.
H d2 V2’s recurring toroidal premise pairs nominated covolume for inspection. V3 shows the height and small-section hypotheses at their consumer; it does not remine pairs.
H j3 The original k-means, Ward, elbow, alternative features and uncertainty memberships remain in the referenced atlas. V3 uses the actual consumer as its reading order.
A j1 The five freshly traversed cones almost coincide, so the text explains their common argument once. The PBS ownership model is inherited.
I j1 The all-declaration type-and-body census keeps structural intermediates. Its explicit scope prevents confusing theorem-only reference totals with the full cone.
H j3 The earlier five-way landmark optimization remains an alternate navigation tool. The illustrated bottlenecks are selected by their mathematical roles.
H j3 Direct-link community fits remain in the original nine-investigation collection. The chapter route follows real cross-field calls even at community boundaries.
I d2 Check the same family, the two uses of divisibility, and the pointwise host by their actual source declarations.
A j3 Distinguish field mass and use frequency from teaching priority. A one-user analytic criterion receives a whole chapter; the large fitted flow matrix stays in the linked edition."""),
"Strategy investigation": ("course/choosing-a-route.md", "| Prior investigation |", """A f1 The visual chapters preview the consumer, then replay the proof forward from supplied inputs. The five alternate optimized forward orders remain in V2.
A h4 This edition provides changed cases, warranted answers and a delayed return. The preregistered reader-comparison design belongs to the earlier strategy investigation.
I j3 Contrast the one-user window theorem with the often-used D7 structure on a numeric plot and choose the analytic consumer for orientation.
I h3 The transition questions ask what is fixed, what changes, what warrants it and where a modified hypothesis first breaks the chain.
I h1 Three actual precedents are paired with checks at one host, a conditional window and the reflected conductor.
I d2 Recover the argument roles at one actual joint call. The two uses of divisibility remain explicit; no new higher-order mining was run.
I j2 Separate structural edges, actual mathematical conjunctions and instructional grouping. Assess the last by an independent changed-case response.""")}


def locate(key):
    doc = FILES[key[0]]
    heading = LOCATIONS[key]
    lines = (V3 / doc).read_text(encoding="utf8").splitlines()
    if lines.count("## " + heading) != 1:
        raise ValueError(f"Missing or ambiguous heading in {doc}: {heading}")
    return {"v3_document":doc, "v3_heading":heading}


def details(raw):
    state, key, feature = raw.split(" ", 2)
    return {"v3_status":STATUS[state], **locate(key), "v3_feature_or_caution":feature}


def table_rows(path, marker):
    lines = path.read_text(encoding="utf8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(marker))
    rows = []
    for line in lines[start+2:]:
        if not line.startswith("|"):
            break
        cells = [part.strip() for part in re.split(r"(?<!\\)\|", line.strip()[1:-1])]
        urls = re.findall(r"\]\((https://[^)]+)\)", line)
        if not urls:
            raise ValueError("Missing original investigation URL: " + cells[0])
        rows.append({"name":cells[0], "v2_method_row":line, "prior_notion_page":urls[-1]})
    return rows


def save(name, records):
    if not records:
        raise ValueError(name + " is empty")
    with (HERE/name).open("w", encoding="utf8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(records[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def main():
    with (V2/"methods/study-decisions.tsv").open(encoding="utf8",newline="") as handle:
        source = list(csv.DictReader(handle, delimiter="\t"))
    by_id = {r["study_id"]: r for r in source}
    updated = []
    for family, choices in STUDIES.items():
        for i, choice in enumerate(choices.splitlines(), 1):
            row = dict(by_id[f"{family}-{i:02d}"])
            row["v2_decision"] = row.pop("decision")
            row["v2_action"] = row.pop("action")
            updated.append({**row, **details(choice)})
    if len(by_id) != 102 or {r["study_id"] for r in updated} != set(by_id) or len(updated) != len(source):
        raise ValueError("Study set differs from the V2 inventory")
    save("study-crosswalk.tsv", updated)

    decisions = []
    expected = {"Mathematical practice":15, "Clustering investigation":9, "Strategy investigation":7}
    for family, (path, marker, choices) in METHODS.items():
        rows = table_rows(V2/path, marker)
        if len(rows) != expected[family]:
            raise ValueError(f"{family} had {len(rows)} V2 records")
        for row, choice in zip(rows, choices.splitlines(), strict=True):
            decisions.append({"family":family, **row, "v2_document":path, **details(choice)})
    if len({row["prior_notion_page"] for row in decisions}) != 31:
        raise ValueError("Expected 31 different underlying investigations")
    save("method-crosswalk.tsv", decisions)
    print(f"{len(updated)} study decisions and {len(decisions)} investigation decisions joined to checked V3 headings.")


if __name__ == "__main__":
    main()
