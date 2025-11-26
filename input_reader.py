from item_parser import parse_item

# This function reads the LR1 item sets I0, I1, .., In from the user.
# The user enters all items for each state separated by commas.
# The function keeps asking for items until the user types 'done'.
# Every item is parsed using parse_item() and all states are stored in a dictionary.
# If any item is invalid the program stops immediately.
def read_LR1_item_sets():
  
    print("Enter the LR(1) items for each state.")
    print("Write ALL items for each state separated by commas.")

    item_sets = {}
    state_index = 0

    while True:
        state_name = f"I{state_index}"
        print(f"Enter {state_name} or type 'done' to stop:")

        line = input().strip()

        # Stop
        if line.lower() == "done":
            break

        # Prepare list for this state
        item_sets[str(state_index)] = []

        # Split by commas into separate LR(1) items
        items = line.split(",")

        for item in items:
            item = item.strip()
            if item == "":
                continue

            # Parse items using the parser we created
            parsed = parse_item(item)
            if parsed is None:
                print("Stoping program..")
                exit()
            item_sets[str(state_index)].append(parsed)

        print()
        state_index += 1

    return item_sets


# This function reads the LR1 ACTION and GOTO tables from the user.
# The function keeps asking for entries until the user types 'done'.
# The function stores the tebles in two dictionaries and returns them.
# If any item is invalid the program stops immediately.
def read_LR1_tables():
    print("\nEnter the ACTION table.")
    print("Write in this format: state terminal action.")

    action_table = {}

    while True:
        line = input("Enter ACTION entry or type 'done' to stop:").strip()
        if line.lower() == "done":
            break
        if line == "":
            continue

        parts = line.split()
        if len(parts) != 3:
            print("Wrong format. Use: state terminal action")
            continue

        state, terminal, action = parts

        if state not in action_table:
            action_table[state] = {}

        action_table[state][terminal] = action


    print("\nEnter the GOTO table.")
    print("Write in this format: state nonterminal action.")

    goto_table = {}

    while True:
        line = input("GOTO entry or type 'done' to stop:").strip()
        if line.lower() == "done":
            break
        if line == "":
            continue

        parts = line.split()
        if len(parts) != 3:
            print("Wrong format. Use: state nonterminal target")
            continue

        state, nonterminal, target = parts

        if state not in goto_table:
            goto_table[state] = {}

        goto_table[state][nonterminal] = target

    return action_table, goto_table