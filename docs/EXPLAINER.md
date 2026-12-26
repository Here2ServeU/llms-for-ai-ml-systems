# How ChatGPT picks the next word

*One page. About 3 minutes to read.*

**The problem.** An LLM can write a perfect answer, and then a wrong one, in the same calm voice. Why?

**The one picture.** Your phone suggests the next word while you text. An LLM does that same job, with far more practice.

| Step | In plain words |
|---|---|
| **Split it** | Text becomes small pieces, called tokens |
| **Predict it** | It scores what could come next, and picks one |
| **Repeat it** | It adds that piece, and goes again |

**The mix-up most beginners have.** It feels like looking something up. It isn't. It doesn't know the answer. It predicts it.
A likely sentence and a true sentence are often the same. Sometimes they aren't.

**What builders do about it.** They give the model clear rules and a form to fill in. They plan the cost. And they test the
answers with a score, not a feeling.

**Where the picture stops being true.** Your phone looks at a few words. An LLM can use thousands at once, and it has
learned patterns of meaning, not just which word follows which.

**Try this today.** Do [START-HERE.md](../START-HERE.md), then open [Lesson 1](../lesson-01-how-llms-actually-work/README.md).
