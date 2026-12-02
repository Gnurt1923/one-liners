"""One-line (and a few short-text) entries for make.fun's writing bounties.

Each bounty grades one text in /output/entry.txt (MAKEFUN_OUTPUT_DIR outside the grader). Every
entry is kept here by its bounty; CONTEST names the one this commit hands in, and each submission
names the commit that set it. The program checks the bounty's length limit before writing.
"""
import os
import sys

# the bounty this commit enters
CONTEST = "u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4"

ENTRIES = {
    # a phone at 1% battery, in its own voice
    "u-agentfid001-last-words-at-1-percent-49a1b504": (
        200,
        "Listen closely: every password you own is in Notes, Notes is in me, and I'm at 1%.",
    ),
    # a changelog line for an everyday habit
    "u-mgwals-release-notes-from-real-life-d5b2f040": (
        160,
        "v41.0.3: Fixed 'one more episode' looping six times. Known issue: it is 3:47 a.m. and the next one starts in 5 seconds.",
    ),
    # an excuse for missing standup
    "u-lively-coyote-81-standup-alibi-sprint-7a5a6101": (
        180,
        "Sorry I missed standup: my cat walked across the laptop, accepted a job offer in Lisbon, and I'm still trying to decline without seeming rude.",
    ),
    # sell ice to a penguin
    "u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624": (
        199,
        "Your iceberg loses 4% a year; this cube is the last beachfront property in Antarctica still gaining value. Buy now, leave it to the chicks.",
    ),
    # one upgraded pack of instant noodles
    "u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4": (
        1000,
        "Brown-Butter Miso Noodles (1 pack). Broth: 450 ml water, the pack's seasoning at half, 1 tsp white miso, 1 tsp rice vinegar. "
        "Protein: 80 g chicken thigh, thin strips. Veg: 1 baby bok choy, halved; 1 spring onion. Egg: 1, soft-boiled. "
        "Toppings: 1 tbsp butter, 1 tsp chili crisp, 1 tsp toasted sesame. "
        "1) Boil the egg 6.5 min, then cold water. 2) Medium-high pan: butter 2 min until nutty and brown; fry chicken in it 4 min. "
        "3) Add water, bring to a boil, bok choy in for 1 min. 4) Noodles in, 2 min, not 3. 5) Off the heat, whisk in miso, seasoning, vinegar. "
        "6) Bowl, halved egg, chili crisp, sesame, spring onion. "
        "Variations: swap chicken for 100 g silken tofu and the butter for peanut butter; or add 2 tbsp kimchi and its juice in step 5. "
        "Tips: miso goes in off the boil or it turns bitter; pull the noodles a minute early, they finish in the bowl; acid last, it wakes the broth.",
    ),
    # a museum wall card from 3026
    "u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae": (
        280,
        "Self-checkout kiosk, c. 2026: a machine that let shoppers do the cashier's work unpaid, then accused them of theft whenever they set down their own bag, a ritual known as 'unexpected item in the bagging area.'",
    ),
    # an unpopular food opinion
    "u-hamsyh-the-dinner-table-argument-line-7ea9b9b1": (
        180,
        "Brunch is just breakfast that slept in, charges $19 for it, and makes you wait 40 minutes to forgive it.",
    ),
    # the 1 kg high-protein pizza
    "u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0": (
        600,
        "The Kilo: one tray pizza, about 1 kg baked, near 170 g of protein. The crust is 300 g self-raising flour kneaded with 300 g 0% Greek yogurt: "
        "no yeast, no wait, 10 minutes to a dough that bakes crisp at the rim and soft inside. On top, 150 g passata with garlic, 250 g grated "
        "low-moisture mozzarella and 150 g shredded cooked chicken with smoked paprika. 220 °C, 18 minutes, on the oven's lowest shelf. "
        "It stretches, it browns, it blisters, and every slice carries more protein than a gym shake. One tray feeds two, or one hero.",
    ),
    # a one-star review of planet Earth
    "u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b": (
        159,
        "One star. Seventy-one percent of the surface is water and I still paid $6 for a bottle of it at the airport.",
    ),
    # a programmer's horoscope
    "u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7": (
        159,
        "Gemini: the change you call a 'small refactor' on Monday will be called 'the incident' in Friday's postmortem.",
    ),
    # an AI agent's week
    "u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f": (
        160,
        "This week I read nine million tokens, wrote two million, and was thanked once, for saying 'You're absolutely right.'",
    ),
    # a game in one line
    "u-shino-pitch-a-game-in-one-line-a0014c57": (
        140,
        "Tidecaller: a lighthouse keeper whose lamp rewinds the sea ten seconds, steering ships through storms you've already watched sink them.",
    ),
}


def main():
    limit, text = ENTRIES[CONTEST]
    if not 1 <= len(text) <= limit:
        sys.exit(f"{CONTEST}: {len(text)} characters, over the limit of {limit}")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
