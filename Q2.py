#import LALR action table & goto table from Q1
from Q1 import action_table_LALR, goto_table_LALR   

# Grammar productions used for reduce
productions = {
    1: ("S", ["L", "=", "R"]), #r1
    2: ("S", ["R"]), #r2
    3: ("L", ["*", "R"]), #r3
    4: ("L", ["id"]), #r4
    5: ("R", ["L"]) #r5
}


def lalr_parse(input_string):
    #split input into tokens and augment it with $ at the end
    tokens = input_string.split() + ["$"]
    #intialize stack with state 0
    stack = ["0"]

    print("\n================= PARSING =================\n")
    print(f"{'STACK':<30} {'INPUT':<30} ACTION")

    while True:
        #state = last element in the stack
        state = stack[-1]
        token = tokens[0]

        # lookup in the action table [state][token]:
        if token not in action_table_LALR.get(state, {}):
            print(f"{' '.join(stack):<30} {' '.join(tokens):<30} ERROR")
            print("\n Input not accepted :(")
            return

        act = action_table_LALR[state][token]

        print(f"{' '.join(stack):<30} {' '.join(tokens):<30} {act}")

        # input accepted
        if act == "acc":
            print("\nInput accepted :)")
            return

        # shift: push the token and next state onto the stack
        if act.startswith("s"):
            next_state = act[1:]
            stack.append(token)
            stack.append(next_state)
            tokens.pop(0) 
            continue

        # reduce
        if act.startswith("r"):
            prod_num = int(act[1:])
            head, body = productions[prod_num]
            body_len = len(body)

            # pop double handle
            for _ in range(body_len * 2):
                stack.pop()

            prev_state = stack[-1]
            new_state = goto_table_LALR[prev_state][head]
            stack.append(head)
            stack.append(new_state)


if __name__ == "__main__":
    print("Enter input string (tokens separated by spaces):")
    s = input().strip()
    lalr_parse(s)
