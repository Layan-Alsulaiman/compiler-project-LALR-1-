
# This function parses one LR1 item from the user.
# The item must contain '->' and a '.' so that we can find the parsing position otherwise it returns none.
# The function extracts the left side, the right side symbols and the dot position and returns those values as a tuple.
def parse_item(item_string):
    """
    Parse a single LR(1) item of form:
        A -> X Y . Z
    Returns:
        (left, right_symbols_list, dot_position)
    If invalid, return None.
    """

    # Check if it has ->
    if "->" not in item_string:
        print("Missing '->' in item")
        return None

    left_side, unprocessed_right_side = item_string.split("->", 1)
    left_side = left_side.strip()

    # Split right hand side into symbols
    tokens = unprocessed_right_side.strip().split()

    # Check if it has .
    if "." not in tokens:
        print("Missing '.' in item")
        return None

    # Get the . position
    dot_position = tokens.index(".")

    # Remove dot → produce clean right side
    processed_right_side = [t for t in tokens if t != "."]

    return left_side, processed_right_side, dot_position
