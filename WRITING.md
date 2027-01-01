# Writing for ENG3023

These rules apply to all text that students read: slides, figure labels, handouts, tutorials and notebooks. They do not apply to the
speaker notes, where only the terms must be the same.

`python3 slides/scripts/check-writing.py` lists the places that may break a rule. It changes nothing. Read the sentence before you change it.

## Rules

1. **Use the textbook term, and explain it once** where it is first used, with its unit. "Voltage standing wave ratio (VSWR), the largest
   voltage on the line divided by the smallest."
2. **One name for one thing**, in the slides, the handout, the tutorial and the exam practice. The list is below.
3. **Write abbreviations out** at the first use in each lecture. A term that is used once or twice gets no abbreviation.
4. **The content decides the number of items.** Take the last item away. If nothing is lost, leave it out. The same is true for the
   parts of a lecture. A list of three is fine if there are three things.
5. **Connect each step to the one before**, so that the reader sees why it follows.
6. **Give a number and not an impression.** "About two millionths of the field", not "a tiny field".
7. **Say what the field or the circuit does.** A circuit does not feel, want or see. An analogy must help to calculate or to predict.
8. **One idea in one sentence**, about 25 words or fewer.

The rules on titles, neutral wording and problem statements are in `slides/README.md`, "Style of the slides".

## University language guide (handouts)

The handouts, the formula sheet, the reading guide and the Smith chart also follow the language guide of the University brand toolkit:
titles in sentence case, no full stops in abbreviations, `1,000` with a comma, Gauss' law and Stokes' theorem. Units are the one exception:
they keep the space of the SI standard (`30 MHz`), as in the slides.
The list is in `handouts/README.md`, "Brand rules", and `python3 handouts/check-brand.py` finds the places that differ. The slides still
write Gauss's law.

## One name for one thing

| Write | Do not write |
|---|---|
| in parallel ("shunt" is explained once, in Lecture 8 and Tutorial 2) | shunt |
| component | element (of a circuit) |
| matching network ("L-network" is explained once) | L-match, L-section |
| trace | track |
| point form | differential form (both names are given once, in Lecture 3) |
| slot in a ground plane | gap or split in a plane ("gap" is the space between two separate planes) |
| fraction of the power | share of the power |
| path loss | FSPL |
| source, path, receptor | aggressor, victim, culprit |
| disadvantage | price (if no money is meant) |
| calculate | compute |

## Signs of generated text

Readers know these patterns from text that was written by a language model. Each one also has a reason of its own to be avoided.

| Pattern | Do this |
|---|---|
| A list of three in which the third item says nothing new ("fast, reliable and seamless") | Rule 4 |
| "It is not only a filter, it is a design tool" | Say what it is |
| A dash in the middle of a sentence | Use a comma, a colon or a new sentence |
| "From circuits to antennas, everything radiates" | Name the cases |
| A closing sentence that repeats the paragraph ("In conclusion", "Overall") | Leave it out |
| A short sentence made for effect ("A proof is as strong as its assumptions") | State the fact: "The limit is valid only under its assumptions" |
| delve, crucial, pivotal, intricate, landscape, tapestry, testament, underscore, showcase, foster, enhance, leverage, robust, seamless, insight, key, powerful, elegant | Use the plain word, or a number |
| "Note that", "It is important to", "simply", "clearly", "of course" | Leave it out |
| toolkit, recipe, ingredients, lever, journey, story | Name the equations, the steps or the quantities |
| Bold words in every line, or a list in which each item is a bold word and a colon | Write sentences. Use bold for a result or a new term |

A listed word can be the right one, for example in the title of a paper or as a technical term. Put `writing: ok` in a comment on that line,
and the script skips it.
