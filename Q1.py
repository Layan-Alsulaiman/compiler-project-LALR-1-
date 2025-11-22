#S -> L = R | R
#L -> * R | id
#R -> L

# terminals and nonterminals 
terminals= ["id", "*", "=", "$"]
nonterminals= ["S", "L", "R"]

# action_LR1[state][terminal] = shift or reduce or acc
action_table_LR1 = {
    0:{"id": "s5",  "*": "s4"},
    1:{"$":  "acc"},
    2:{"=": "s6",  "$": "r5"}, # R -> L
    3:{"$":  "r2"}, # S -> R
    4:{"id": "s5",  "*": "s4"},
    5:{"=": "r4",  "$": "r4"}, # L -> id
    6:{"id": "s12", "*": "s11"},
    7:{"=": "r3",  "$": "r3"}, # L -> *R
    8:{"=": "r5",  "$": "r5"}, # R -> L
    9:{"$":  "r1"}, # S -> L = R
    10:{"$":  "r5"}, # R -> L
    11:{"id": "s12", "*": "s11"},
    12:{"$":  "r4"}, # L -> id
    13:{"$":  "r3"}, # L -> *R
}

# goto_LR1[state][nonterminal] = next state
goto_table_LR1 = {
    0:  {"S": 1, "L": 2, "R": 3},
    1:  {},      
    2:  {},      
    3:  {},     
    4:  {"L": 8, "R": 7},
    5:  {},     
    6:  {"L":10, "R": 9},
    7:  {},      
    8:  {},      
    9:  {},      
    10: {},      
    11: {"L":10, "R":13},
    12: {}, 
    13: {},
}


# merge LR1 states into LALR states
old_to_new = {
    0:"0",
    1:"1",
    2:"2",
    3:"3",
    4:"4,11",
    11:"4,11",
    5:"5,12",
    12:"5,12",
    6:"6",
    7:"7,13",
    13:"7,13",
    8:"8,10",
    10:"8,10",
    9:"9",
}


# build the list of LALR states
old_states= set(action_table_LR1.keys()) or set(goto_table_LR1.keys())
new_states= []
for old in old_states:
    name = old_to_new[old]
    if name not in new_states:
        new_states.append(name)

# intialize LALR tables
action_table_LALR= {s: {} for s in new_states}
goto_table_LALR= {s: {} for s in new_states}
conflicts= []  # to record the conflicts if any


# insert the ACTION entries
for old_state, row in action_table_LR1.items():

    # convert LR1 state to LALR merged state
    new_state= old_to_new[old_state]

    # for each terminal symbol
    for symbol, action in row.items():

        # if shift action 
        if action.startswith("s"):
            t_old= int(action[1:])
            t_new= old_to_new[t_old]
            action_new= "s" + t_new
        # if reduce action or acc  
        else:
            action_new = action

        # check for conflict
        if symbol in action_table_LALR[new_state] and action_table_LALR[new_state][symbol] != action_new:
            conflicts.append(f"ACTION[{new_state}, {symbol}] conflict: {action_table_LALR[new_state][symbol]} vs {action_new}")
        else:
            action_table_LALR[new_state][symbol] = action_new


# insert the GOTO entries, similar to ACTION inserts
for old_state, row in goto_table_LR1.items():

    # convert LR1 state to LALR merged state
    new_state = old_to_new[old_state]

    # for each nonterminal symbol 
    for A, target_old in row.items():

        # convert the old target to the merged new name
        target_new = old_to_new[target_old]

        # check for conflict
        if A in goto_table_LALR[new_state] and goto_table_LALR[new_state][A] != target_new:
            conflicts.append(f"GOTO[{new_state}, {A}] conflict: ""{goto_table_LALR[new_state][A]} vs {target_new}")
        else:
            goto_table_LALR[new_state][A] = target_new

# this is only for output purposes
from tabulate import tabulate

# Build table rows
table= []

for state in new_states:
    row= [state]  # first cell= state

    # ACTION part
    for t in terminals:
        row.append(action_table_LALR[state].get(t, ""))

    # GOTO part
    for A in nonterminals:
        row.append(goto_table_LALR[state].get(A, ""))

    table.append(row)

# Headers
headers = ["State"] + terminals + nonterminals

print("\n================ LALR(1) PARSING TABLE ================\n")
print(tabulate(table, headers=headers, tablefmt="fancy_grid"))


# check  if the grammar is LALR 
if conflicts:
    print("\nThe grammar is not LALR\nConflicts:")
    for conflict in conflicts:
        print("  -", conflict)
else:
    print("\nThe grammar is LALR")