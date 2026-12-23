"""Words out cost more than words in. These are practice prices, not a quote from any company."""
PRICE_IN, PRICE_OUT = 3.00, 15.00  # dollars for one million tokens


def cost(tokens_in, tokens_out):
    return (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1_000_000


print(f"long question, short answer (2000 in, 100 out): ${cost(2000, 100):.4f}")
print(f"short question, long answer (100 in, 2000 out): ${cost(100, 2000):.4f}")
