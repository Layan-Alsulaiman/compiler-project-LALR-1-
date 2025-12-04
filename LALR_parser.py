# LALR_parser.py

def tokenize_general(input_string, terminals):
    """
    Tokenize input according to the grammar's terminals.
    Longest match wins. No spaces allowed.
    """
    tokens = []
    i = 0
    terminals_sorted = sorted(terminals, key=len, reverse=True)

    while i < len(input_string):
        matched = False
        for t in terminals_sorted:
            if input_string.startswith(t, i):
                tokens.append(t)
                i += len(t)
                matched = True
                break
        if not matched:
            print(f"Invalid symbol starting at: {input_string[i:]}")
            exit()

    tokens.append("$")   # end marker
    return tokens


def run_LALR_parser(LALR_action, LALR_goto, productions, input_string, terminals):
    """
    Takes:
      - ACTION table,
      - GOTO table,
      - extracted productions,
      - terminals list,
      - input string (no spaces).
    Prints Stack | Input | Action | Output
    """

    tokens = tokenize_general(input_string, terminals)
    stack = ["0"]
    pointer = 0

    print("\nStack\t\t\tInput\t\t\tAction\t\tOutput")
    print("-------------------------------------------------------------------------")

    while True:
        state = stack[-1]
        lookahead = tokens[pointer]

        action = LALR_action.get(state, {}).get(lookahead, "")
        output = ""

        if action == "":
            print(f"{' '.join(stack):<23} {' '.join(tokens[pointer:]):<23} {action:<15} {output}")
            print("ERROR: no ACTION entry. input rejected :(")
            return

        # SHIFT
        if action.startswith("s"):
            new_state = action[1:]
            print(f"{' '.join(stack):<23} {' '.join(tokens[pointer:]):<23} {action:<15} {output}")
            stack.append(lookahead)
            stack.append(new_state)
            pointer += 1
            continue

        # REDUCE
        if action.startswith("r"):
            rule_num = int(action[1:])
            left_side, right_side = productions[rule_num]
            right_side_len = len(right_side)

            # Format the production for output
            right_side_str = ' '.join(right_side) if right_side else 'ε'
            output = f"{left_side} -> {right_side_str}"

            print(f"{' '.join(stack):<23} {' '.join(tokens[pointer:]):<23} {action:<15} {output}")

            #Handle empty productions (right_side_len = 0)
            #Check if we have enough items to pop
            items_to_pop = right_side_len * 2
            
            if items_to_pop > len(stack) - 1:  # -1 because we need to keep at least state 0
                print(f"ERROR: Stack underflow. Cannot pop {items_to_pop} items from stack of size {len(stack)}")
                return

            # Pop symbols and states from the stack
            for _ in range(items_to_pop):
                stack.pop()

            #After popping, the top of stack should be a STATE, not a symbol
            after_state = stack[-1]
            
            goto_state = LALR_goto.get(after_state, {}).get(left_side, "")

            if goto_state == "":
                print(f"ERROR: missing GOTO[{after_state}, {left_side}]")
                print(f"Available GOTO entries for state {after_state}: {LALR_goto.get(after_state, {})}")
                return

            stack.append(left_side)
            stack.append(goto_state)
            continue

        # ACCEPT
        if action == "acc":
            print(f"{' '.join(stack):<23} {' '.join(tokens[pointer:]):<23} {action:<15} {output}")
            print("input accepted :)")
            return
