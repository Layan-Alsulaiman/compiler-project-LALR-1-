# lalr_generic_parser.py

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


def run_LALR_parser_generic(lalr_action, lalr_goto, productions, input_string, terminals):
    """
    General-purpose LALR(1) parser.
    Takes:
      - ACTION table,
      - GOTO table,
      - extracted productions,
      - terminals list,
      - input string (no spaces).
    Prints classic: Stack | Input | Action
    """

    tokens = tokenize_general(input_string, terminals)
    stack = ["0"]
    pointer = 0

    print("\nStack\t\tInput\t\tAction")
    print("---------------------------------------------")

    while True:
        state = stack[-1]
        lookahead = tokens[pointer]

        action = lalr_action.get(state, {}).get(lookahead, "")

        print(" ".join(stack), "\t\t", " ".join(tokens[pointer:]), "\t\t", action)

        if action == "":
            print("ERROR: no ACTION entry. Reject.")
            return

        # SHIFT
        if action.startswith("s"):
            new_state = action[1:]
            stack.append(lookahead)
            stack.append(new_state)
            pointer += 1
            continue

        # REDUCE
        if action.startswith("r"):
            rule_num = int(action[1:])
            lhs, rhs = productions[rule_num]
            rhs_len = len(rhs)

            # FIX 1: Handle empty productions (rhs_len = 0)
            # FIX 2: Check if we have enough items to pop
            items_to_pop = rhs_len * 2
            
            if items_to_pop > len(stack) - 1:  # -1 because we need to keep at least state 0
                print(f"ERROR: Stack underflow. Cannot pop {items_to_pop} items from stack of size {len(stack)}")
                return

            # Pop symbols and states from the stack
            for _ in range(items_to_pop):
                stack.pop()

            # FIX 3: After popping, the top of stack should be a STATE, not a symbol
            after_state = stack[-1]
            
            goto_state = lalr_goto.get(after_state, {}).get(lhs, "")

            if goto_state == "":
                print(f"ERROR: missing GOTO[{after_state}, {lhs}]")
                print(f"Available GOTO entries for state {after_state}: {lalr_goto.get(after_state, {})}")
                return

            stack.append(lhs)
            stack.append(goto_state)
            continue

        # ACCEPT
        if action == "acc":
            print("ACCEPTED.")
            return