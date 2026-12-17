# Research: burnt-rice rescue entry

## 1. Requirements and gate

This is a new Make Fun entry for the slug `u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea`. The repository is `/home/hatch/workspace/makefun/burnt-rice-rescue-20261217`; the generation work directory is `/home/hatch/workspace/makefun/batch-20261217-2147/grupC/burnt-rice-rescue-work`. The entry must be practical kitchen rescue advice for the edible top layer of freshly cooked rice whose bottom has scorched. The output is judged as a pairwise field entry, so the complete submitted text matters, not a title or an explanation around it.

The coordinator gate is a cap of 600 characters. The requested operating target is 430–560 characters, which gives a readable entry without crowding out the three-step structure. The brief also asks that the target length be stated as 0.75–0.98x of the gate: that is 450–588 characters. I will use the 450–560 portion of that range as the practical target, keeping the final result below 600 and above 430. The program must assert the 600-character gate at generation time, and the final entry must be exactly three numbered lines: `1.`, `2.`, and `3.`, with no title, preamble, explanation, or blank fourth step.

The final text should be English, compact, and immediately actionable. It should show the rescue rather than merely name the problem: stop heating, release steam, protect a buffer of unburnt rice, lift the good layer, cool and spread it, remove dark fragments, and deal with residual odour without adding water to the grains. A single useful number should have a visible consequence, with no more than two numerical anchors in the whole entry. There must be no arithmetic ledger, no filler, no vague advice, and no claim that the method is universal. The tone is a calm home-cook instruction, not a product pitch.

## 2. Rank, blind field, and saturation check

The field has 7264 entries, is blind, and shows titles only; contents are withheld. The brief supplies no verified rank for this entry, so the honest rank field is unknown rather than guessed. Any comparison below is about the supplied sampled title counts and the judge brief, not about unseen contents or a fabricated ranking.

Supplied saturation counts from the sampled titles are:

- rice: 867
- burnt: 791
- save: 763
- three: 520
- rescue: 518
- towel: 197
- top: 186
- bread: 185
- lift: 92
- pale: 81
- smoke: 79
- layer: 78
- cold: 73
- stir: 72
- vent: 57
- damp: 56
- spoon: 54

The saturation check is a vocabulary check, not a claim that these are the only titles in the field. `rice`, `burnt`, `save`, `three`, and `rescue` are already crowded, so the idea should not depend on repeating those words as its headline. The `bread` (185) and `drink/drinks` cluster is explicitly out of bounds, and `smoke` (79) is crowded enough not to be the gimmick. `towel` (197) and `damp` (56) together suggest a damp-towel headline cluster, which is also out of bounds. The entry will not use bread, drinks, or a towel, and will not make any of those the trick. `damp chopsticks` is retained only as a precise implement for picking out char, not as a headline or a shortcut.

Useful lower-frequency action words include `lift`, `pale`, `layer`, `cold`, `stir`, `vent`, and `spoon`. The working entry uses the action language of lifting, venting, a pale buffer layer, a cold tray, a wide spoon, and damp chopsticks; these words are not promoted as a title claim. A separate bowl with vinegar, onion, or lemon beside the rice is an optional odour cue, not the headline, and the rice itself is never mixed with liquid. This keeps the content visibly distinct from both prohibited clusters.

The winner pattern I infer comes only from the judge brief, not from hidden titles: a winner should give a home cook an immediate sequence, preserve the grain rather than turn it mushy, and visibly remove or contain the burnt smell and charred pieces. Exactly three short numbered steps are therefore a feature, not decoration. Concrete numbers and visible actions make the advice more usable than a generic “replace the rice” or “cover the smell” line. The likely winning punchline is not a clever noun but a safe escalation: if the smell remains, briefly re-steam without adding water to the grains, so the texture is not sacrificed.

## 3. Competition rules and editorial constraints

The relevant competition rules, as specified for this entry, are:

- **Force_Last:** the final submitted entry is the one that counts for the gate and judge. The generated `entry.txt` therefore needs to be complete, deterministic, and the exact text reviewed here; no later ad-hoc wording should be assumed.
- **Quota:** the entry occupies one allowed submission slot under the platform quota. The brief gives no numeric quota, so no numeric quota is invented; the safe action is to submit one valid entry and avoid duplicate or speculative submissions.
- **Blind rounds:** the field is blind. Titles are visible to the field sample, but contents are withheld. The writer must therefore make the entry understandable from its full text without relying on a title, spoiler, or external context.
- **Swiss and playoff:** the platform uses Swiss rounds and a playoff to resolve the field. A useful entry needs to be strong on the stated criteria early enough to survive a blind Swiss comparison, while remaining suitable for direct pairwise judging in a playoff. It should be easy to understand when read beside another entry, not dependent on a long setup.
- **Tie smaller text:** when judged results tie, smaller text wins. This reinforces the need to stay inside the coordinator gate and avoid a fourth explanatory line, but it is not permission to remove essential actions or make the entry cryptic.

The editorial constraints are equally binding. There must be exactly three short steps and no extra prose in `entry.txt`. The content should not use a bread, drink, or smoke headline, nor a damp-towel solution. It should not promise that every scorched batch is recoverable; it should identify the top layer as the portion being rescued. “Practical advice a home cook can follow right away” favors verbs and order over general warnings. “Keeps saved rice texture, not mushy” favors a brief re-steam without pouring water onto grains. “Cuts burnt smell, keeps charred bits out” favors a separate odour bowl and explicit removal of dark or crispy pieces.

## 4. Judge criteria, in binding order

The criteria are quoted in their given order:

1. “practical advice a home cook can follow right away”
2. “keeps saved rice texture, not mushy”
3. “cuts burnt smell, keeps charred bits out”

Criterion 1 is the first filter because a rescue tip that cannot be performed immediately is not useful. It includes the physical state of the pot, a clear order of actions, and concrete tools and timing. Criterion 2 is the next filter because the goal is edible rice with a usable grain, not a wet paste or a dry brittle shell. It rules out soaking, stirring into a wet mass, or adding water directly to the grains. Criterion 3 is the final filter because the visual and olfactory failure of scorched rice is the problem the cook is trying to solve. Charred fragments must be picked out, and any odour treatment must be separate from the food.

The pairwise judge sees only the submitted contents for this comparison, so the entry should make each criterion observable in one read: turn off the heat and vent, preserve and lift the pale layer, spread it thin on a cold tray, remove dark pieces, keep the deodorising bowl beside the rice, and re-steam only briefly if needed. A concrete number should be attached to a consequence, such as a vent interval that prevents trapped steam or a measured buffer that protects unburnt rice. Two anchors are the maximum; “briefly” may remain non-numeric when the second anchor has already established the method.

## 5. Candidate comparison, risk review, and selection

The scores below are editorial estimates against the binding criteria, with criteria 1 and 2 deliberately scored before criterion 3. A five means excellent coverage, three means workable with a visible gap, and one means a likely veto. The character counts are planning figures and will be checked by the generator.

### Candidate A — “vent lift rescue”

Text direction: turn off the heat and vent for five minutes; leave a 2 cm buffer of pale rice above the scorch; lift the top layer with a wide spoon onto a cold tray; spread it thin and pick out dark pieces with damp chopsticks; put vinegar, onion, or lemon in a separate bowl beside it; if smell remains, loosely cover and briefly re-steam over hot water without adding water to the grains.

- Criterion 1: 5/5. It begins with an immediate heat decision and gives a short ordered procedure.
- Criterion 2: 5/5. Lifting and spreading avoid stirring or soaking, and the brief re-steam protects the grains.
- Criterion 3: 5/5. It explicitly removes dark pieces and places odour sources beside, not in, the rice.
- Editorial risk: **revise** if a numeric detail feels crowded; the two anchors are the 5-minute vent and 2 cm buffer, and no other numeric anchor is needed.
- Overall: best balance of immediate action, texture care, and odour/char control.

### Candidate B — “cold tray rescue”

Text direction: turn off the heat, uncover the pot, wait for the steam to leave, lift the good rice onto a cold tray, spread it thin, discard dark fragments, place a separate bowl of lemon or onion beside it, and cover or re-steam only if the rice dries.

- Criterion 1: 4/5. The tray action is concrete and accessible, but “wait for the steam to leave” is less testable than a timed vent.
- Criterion 2: 4/5. A thin layer protects texture, but it needs an explicit warning not to add water to the grains.
- Criterion 3: 4/5. It mentions dark fragments and odour, though the final escalation is underdeveloped.
- Editorial risk: **revise** for vagueness about vent timing and for a weaker final escalation.
- Overall: a good secondary method, but weaker than A on the first two criteria.

### Candidate C — “heat and spoon rescue”

Text direction: stop the cooker as soon as the bottom smells burnt, leave the lid ajar, lift a layer with a broad spoon, rest it away from the pot, then cover it briefly with onion or lemon.

- Criterion 1: 4/5. Stopping heat and using a spoon are clear, but “as soon as” and “briefly” give no working measurement.
- Criterion 2: 3/5. It does not explicitly address thin spreading, water, or mushiness.
- Criterion 3: 3/5. It addresses smell but risks putting onion or lemon against or among the rice without clear separation.
- Editorial risk: **veto** if the odour treatment is mistaken for a rice ingredient or if the missing texture instruction makes the advice unsafe for the judge’s second criterion.
- Overall: simple, but not reliable enough for a pairwise winner.

### Candidate D — “separate deodoriser rescue”

Text direction: keep the cooked rice in a wide bowl, set a bowl of vinegar, onion, and lemon nearby, lift out the burnt layer, and let the rice cool before serving.

- Criterion 1: 3/5. It is easy to understand but does not tell the cook how to protect or cool the good layer.
- Criterion 2: 2/5. It says nothing decisive about grain texture or avoiding added water.
- Criterion 3: 3/5. The separate odour bowl is sensible, but the instruction does not fully remove charred bits.
- Editorial risk: **veto** for making a deodorising bowl the central trick, which resembles the prohibited gimmick pattern and loses practical rescue detail.
- Overall: a useful idea used as the wrong centre of gravity.

I choose Candidate A, after scoring criteria 1 and 2 first, because it covers the full causal sequence in the fewest numbered steps: heat and steam are controlled, the protected layer is physically separated, texture is preserved by lifting and thin spreading, and the remaining odour is handled beside the rice without wetting the grains. The choice is not merely for being shortest or sweetest; A earns the strongest evidence on the first two judge filters and still satisfies the third. Candidate B is the closest revision path, and its timed vent and measured buffer are folded into A.

The final editorial decision is to keep exactly two numerical anchors: the five-minute uncovered vent and the 2 cm buffer above the scorched bottom. Use visible actions and concrete objects rather than extra adjectives. The final step must end with a practical escalation: if the smell remains, briefly re-steam without adding water to the grains, then serve. The wording below is the exact phrase handoff required by the brief.

3-word angle: vent lift rescue
Criterion 1: Turn off the heat -> Turn off the heat
Criterion 2: spread it thin -> spread it thin
