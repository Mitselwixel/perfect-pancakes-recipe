"""One-line recipe for the perfect pancakes, for the make.fun bounty.

Drafts were compared against the brief and criticised for concrete
faults: the first ran long and read like a slogan, the second had no
memorable trick, and a third lost the resting time while shrinking.
The surviving line keeps a measured flour-to-buttermilk ratio, both
leaveners with the acid that activates the soda, whipped whites for
lift, a short rest, the pan heat, and the bubble cue for flipping.
Its closing trick is the one home cooks most often break: leave the
lumps alone and never press the pancake, so the steam can lift it.
The whipped whites go in last, folded gently, for the same reason.
"""

import os

RECIPE = (
    "250g flour,2tsp baking powder,½tsp soda,salt; fold 300ml "
    "buttermilk,2 yolks,40g butter+whipped whites; rest 5min; "
    "med-low pan, flip when bubbles pop/edges set; leave lumps, "
    "never press: steam lifts."
)


def main() -> None:
    assert 1 <= len(RECIPE) + 1 <= 200, "entry must fit 1-200 characters"
    assert "\n" not in RECIPE, "entry must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
