"""What will it cost each month, at three sizes? Practice prices, in dollars for one million tokens."""
import json

PRICE_IN, PRICE_OUT = 3.00, 15.00
TOKENS_IN, TOKENS_OUT = 400, 150  # for one call
CALLS_PER_DAY = {"pilot": 100, "launch": 5_000, "busy": 80_000}


def monthly_cost(calls_per_day, tokens_in=TOKENS_IN, tokens_out=TOKENS_OUT):
    # Gap 1: add the price of the tokens in and the price of the tokens out, then divide by 1,000,000.
    one_call = (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1_000_000
    return round(one_call * calls_per_day * 30, 2)


if __name__ == "__main__":
    plan = {size: monthly_cost(calls) for size, calls in CALLS_PER_DAY.items()}
    with open("my-work/plan_cost.json", "w", encoding="utf-8") as file:
        json.dump(plan, file, indent=2)
    for size, dollars in plan.items():
        print(f"{size:7} ${dollars:,.2f} a month")
