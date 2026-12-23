PRICING ={
    "small-model":(0.25,1.25),
    "medium-model":(3.00,15.00),
    "large-model":(15.00,75.00)
}
def compute_cost(model, input_tokens, output_tokens):
    input_price, output_price = PRICING[model]
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000