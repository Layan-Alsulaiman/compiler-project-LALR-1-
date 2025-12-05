# This function tokenizes the input string based on the grammar terminals.
## It expects the input to have no spaces and applies the longest match rule.
# If an invalid symbol is encountered the function prints an error and exits.
# The function appends the end marker '$' and returns the token list.

def tokenize_general(input_string, terminals):
 
    tokens = []
    i = 0
    # 1. Sort terminals by length and scan the input
    terminals_sorted = sorted(terminals, key=len, reverse=True)

    while i < len(input_string):
        matched = False
    # 2. Try to match the longest possible terminal 
        for t in terminals_sorted:
            if input_string.startswith(t, i):
                tokens.append(t)
                i += len(t)
                matched = True
                break

    # 3. If no terminal matches print an invalid symbol and exit.
        if not matched:
            print(f"Invalid symbol starting at: {input_string[i:]}")
            exit()

    # 4. Append the end of input marker and return the token list.
    tokens.append("$")   
    return tokens

# This function run an LALR parser using the generated ACTION and GOTO tables.
# It simulates the parsing process by maintaining a stack and reading input tokens.
# It handles shift ,reduce and accept also errors from missing entries.
# Reductions correctly pop ( Right Hand Side * 2 ) items and transition using the GOTO table.
def run_LALR_parser(LALR_action, LALR_goto, productions, input_string, terminals):
   
    # 1. Tokenize the input string and initialize the parsing stack and pointer
    tokens = tokenize_general(input_string, terminals)
    stack = ["0"]
    pointer = 0
    # 2. Print the table header 
    print("\nStack\t\t\tInput\t\t\tAction\t\tOutput")
    print("-------------------------------------------------------------------------")

    # 3. Main parsing loop read the current state and lookahead then decide the action
    while True:
        state = stack[-1]
        lookahead = tokens[pointer]

        action = LALR_action.get(state, {}).get(lookahead, "")
        output = ""
   
    # 4. If there is no ACTION entry print an error and reject the input
        if action == "":
            print(f"{' '.join(stack):<23} {' '.join(tokens[pointer:]):<23} {action:<15} {output}")
            print("ERROR: no ACTION entry. input rejected :(")
            return
       

    # 5. SHIFT step push the terminal and the next state onto the stack
        if action.startswith("s"):
            new_state = action[1:]
            print(f"{' '.join(stack):<23} {' '.join(tokens[pointer:]):<23} {action:<15} {output}")
            stack.append(lookahead)
            stack.append(new_state)
            pointer += 1
            continue

  
    # 6. REDUCE step apply a production and update the stack using the GOTO table
        if action.startswith("r"):
            rule_num = int(action[1:])
            left_side, right_side = productions[rule_num]
            right_side_len = len(right_side)

     # 7.Format the production for output
            right_side_str = ' '.join(right_side) if right_side else 'ε'
            output = f"{left_side} -> {right_side_str}"

            print(f"{' '.join(stack):<23} {' '.join(tokens[pointer:]):<23} {action:<15} {output}")

    # 8. Compute how many items to pop (2 per Right Hand Side symbol)
            items_to_pop = right_side_len * 2

    # 9. Check that the stack has enough entries to pop
            if items_to_pop > len(stack) - 1:  
                print(f"ERROR: Stack underflow. Cannot pop {items_to_pop} items from stack of size {len(stack)}")
                return

    # 10. Pop symbols and states for the RHS from the stack
            for _ in range(items_to_pop):
                stack.pop()

          
    # 11. After pop read the top state and consult GOTO with the LHS
            after_state = stack[-1]
            
            goto_state = LALR_goto.get(after_state, {}).get(left_side, "")

            if goto_state == "":
                print(f"ERROR: missing GOTO[{after_state}, {left_side}]")
                print(f"Available GOTO entries for state {after_state}: {LALR_goto.get(after_state, {})}")
                return
            
   # 12. Push the LHS nonterminal and the new state onto the stack
            stack.append(left_side)
            stack.append(goto_state)
            continue

    # 13. ACCEPT step if the action is 'acc', the input is accepted
        if action == "acc":
            print(f"{' '.join(stack):<23} {' '.join(tokens[pointer:]):<23} {action:<15} {output}")
            print("input accepted :)")
            return
