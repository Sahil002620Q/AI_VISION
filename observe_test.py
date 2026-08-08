from vision.enrichers import Enrichers

ai = Enrichers("qwen2.5vl:3b")

answer = ai.ask(

    "frames/latest.jpg",

    """
Describe the person.

Mention only:

- clothes
- activity
- emotion

Keep under 40 words.
"""

)

print(answer)