"""A pretend shelter helper for Lesson 3.1. It answers from a short fact list, and it follows its prompt."""
import json

FACTS = {
    "What time do you open?": "We open at 10:00.",
    "How much is a cat adoption?": "A cat adoption is $80.",
    "Can I bring my dog to meet a new dog?": "Yes. Book a meeting room first.",
    "Do you take rabbits?": "Yes, we take rabbits.",
    "What do I need to adopt?": "Bring a photo ID.",
}


def reply(prompt, question):
    answer = FACTS[question]
    if "Reply in JSON" not in prompt:
        return answer
    if "Always name the source" not in prompt:
        return json.dumps({"answer": answer})
    return json.dumps({"answer": answer, "source": "shelter-handbook"})
