# Come back on day 1, day 7 and day 30

Answer from memory. Then open the answers.

## Day 1

1. Does temperature 0 promise the same answer every time?
2. The JSON is valid. Is the answer right?
3. Why add a random wait between retries?
4. Can the judge model be wrong?

<details><summary>Answers</summary>

1. No. It is steadier, but not a promise.
2. Not always. The shape can be right and the facts wrong.
3. So all clients do not retry at the same moment.
4. Yes. Compare it with a person on a sample.
</details>

## Day 7

1. Why can it sound sure and be wrong?
2. Where do the standing rules go?
3. Where do you find current prices?
4. When do you run the tests again?

<details><summary>Answers</summary>

1. It picks likely words. It does not check facts.
2. In the system message.
3. On the provider's own price page, on the day you plan.
4. When the prompt, the model, or the data changes.
</details>

## Day 30

1. Draw the split, predict, repeat loop without looking.
2. Write a system message, an example and a two-box form for a job you do often.
3. Work out the monthly cost of 1,000 calls a day, with today's prices from a provider's own page.
4. Add two cases to `data/golden.jsonl` and an answer for each. Do your scores still make sense?
5. Run `make ready`. Is it still green?
