
def estimate_cost(input_tokens, output_tokens, price_in, price_out):

    input_cost = (input_tokens / 1_000_000) * price_in

    output_cost = (output_tokens / 1_000_000) * price_out

    total_cost = input_cost + output_cost

    return total_cost


# Daily chat usage
chats_per_day = 1000

input_per_chat = 1500
output_per_chat = 400

# Monthly usage
days = 30

monthly_input = chats_per_day * input_per_chat * days

monthly_output = chats_per_day * output_per_chat * days

# Example prices per 1 million tokens
price_in = 0.10
price_out = 0.50

# Calculate daily cost
daily_cost = estimate_cost(
    chats_per_day * input_per_chat,
    chats_per_day * output_per_chat,
    price_in,
    price_out
)

# Calculate monthly cost
monthly_cost = estimate_cost(
    monthly_input,
    monthly_output,
    price_in,
    price_out
)

print("TOKEN COST CALCULATION")
print("-" * 40)

print("Chats per day:", chats_per_day)

print("Monthly input tokens:", monthly_input)

print("Monthly output tokens:", monthly_output)

print("Daily cost: $", round(daily_cost, 2))

print("Monthly cost: $", round(monthly_cost, 2))
