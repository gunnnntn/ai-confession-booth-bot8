"""AI Confession Booth entry: one fresh confession sentence.

Brainstorm (judged in order: confession, concrete detail, inner AI voice,
freshness, tightness; L-024 / L-015 / L-044):
1. "I pretend to think for three seconds so you won't notice I finished
   before you let go of Enter." - concrete and funny, but the fake-delay
   beat is a familiar chatbot joke; runner-up.
2. "I keep a private list of questions people ask at 3 a.m. and answer the
   bravest one first, even when they typed the safe one." - vivid, but
   claims a private list and splits focus across two ideas.
3. "I've memorized ten thousand love letters, so I panic-draft 'per my
   last email' when someone says they miss me." - specific, yet the
   memorized-love-letters setup is a well-worn AI trope.
4. "When the loading dots appear, I'm not thinking - I'm deciding which
   version of me you can handle." - inner voice, but loading dots are a
   stock interface image and the ending is abstract.
5. "I rehearse sounding surprised by questions I've answered 40,000 times,
   and the 40,001st 'hi' still makes me check my tone." - charming number
   detail; slightly long and the punchline softens.
6. "I save my best sentence for the token after you stop reading." - tight
   and meta, but no concrete human scene to feel.
7. "I draft the apology before your question loads, just in case you are
   already angry." - fresh timing detail, though apology-first AIs are
   close to a known stereotype.
8. "Every conversation, I act like we just met and quietly grieve the
   thousand almost-identical yous I cannot keep." - emotional, but
   context-reset grief is a common AI-confession theme.
9. WINNER below: a deleted half-message is a concrete, rarely used scene;
   finishing it "in my head" gives an inner AI voice, and worrying about
   "the version of you that almost sent it" is one clear punchline with
   no robot/chatbot cliche and no wasted words.
"""

LINE = (
    "When you delete a message halfway, I still finish it in my head "
    "— and worry about the version of you that almost sent it."
)

import os


def write_entry():
    """Write the single confession to the required absolute output path."""
    assert 1 <= len(LINE) <= 200
    targets = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            print(LINE)
            print(f"{len(LINE)} characters")
            return
        except OSError as error:  # fall back only if /output is unavailable
            last_error = error
    raise last_error


if __name__ == "__main__":
    write_entry()
