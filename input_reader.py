from item_parser import parse_item

# This function reads the LR1 item sets I0, .., In from the user.
# The user enters all items for each state separated by commas.
# The function keeps asking for items until the user types 'done'.
# Every item is parsed using parse_item() and all states are stored in a dictionary.
# If the format is wrong, the entry is skipped and an error message is printed.
def read_LR1_item_sets():
  
    print("Enter the LR(1) items for each state.")
    print("Write all items for each state separated by commas.")

    item_sets = {}
    state_index = 0

    # Keep reading states I0, .., In until the user types 'done'
    while True:
        state_name = f"I{state_index}"
        print(f"Enter {state_name} or type 'done' to stop:")

        line = input().strip()

        # If the user types 'done' stop reading item sets
        if line.lower() == "done":
            break

        # Prepare an empty list to store the items for this state
        item_sets[str(state_index)] = []

        # Split the input line by commas into separate LR1 items
        items = line.split(",")

        for item in items:
            item = item.strip()
            if item == "":
                # Skip empty pieces in case of extra commas or spaces
                continue

            # Parse each item using the parser we created
            parsed = parse_item(item)
            if parsed is None:
                # If parsing fails stop the program immediately
                print("Stoping program..")
                exit()
            
            # Store the valid parsed item inside the current state list
            item_sets[str(state_index)].append(parsed)

        print()
        #  Move to the next state index 
        state_index += 1

    #  Return the dictionary that maps each state index to its LR1 items
    return item_sets


# This function reads the LR1 ACTION and GOTO tables from the user.
# The function keeps asking for entries until the user types 'done'.
# The function stores the tables in two dictionaries and returns them.
# If any item is invalid the program stops immediately.
def read_LR1_tables():
    print("\nEnter the ACTION table.")
    print("Write in this format: state terminal action.")

    action_table = {}

    # Read ACTION entries until the user types 'done'
    while True:
        line = input("Enter ACTION entry or type 'done' to stop: ").strip()
        
        # Stop reading ACTION table when the user types 'done'
        if line.lower() == "done":
            break
        
        # Skip empty lines
        if line == "":
            continue

        # Split the input into three parts: state terminal action
        parts = line.split()
        if len(parts) != 3:
            print("Wrong format. Use: state terminal action")
            continue

        state, terminal, action = parts

        # Create a new row for this state if it does not exist
        if state not in action_table:
            action_table[state] = {}

        # Store the action under ACTION: state,terminal
        action_table[state][terminal] = action


    print("\nEnter the GOTO table.")
    print("Write in this format: state nonterminal action.")

    goto_table = {}

    # Read GOTO entries until the user types 'done'
    while True:
        line = input("GOTO entry or type 'done' to stop:").strip()
        
        # Stop reading GOTO table when the user types 'done'
        if line.lower() == "done":
            break
        
        # Skip empty lines
        if line == "":
            continue

        # Split the input into three parts: state nonterminal target
        parts = line.split()
        if len(parts) != 3:
            print("Wrong format. Use: state nonterminal target")
            continue

        state, nonterminal, target = parts

        # Create a new row for this state if it does not exist
        if state not in goto_table:
            goto_table[state] = {}

        # Store the target under GOTO: state, nonterminal
        goto_table[state][nonterminal] = target

    # Return tables as a (ACTION, GOTO)
    return action_table, goto_table

