from itertools import combinations


def dynamic_programming(inventory_size):
    dynamic_table = [[[] for _ in range(inventory_size + 1)] for _ in range(12)]
    items_atr = {
        "r": (3, 25), "p": (2, 15), "a": (2, 15),
        "m": (2, 20), "i": (1, 5), "k": (1, 15),
        "x": (3, 20), "t": (1, 25), "f": (1, 15),
        "d": (1, 10), "s": (2, 20), "c": (2, 20)
    }
    items = list(items_atr.keys())
    for I in range(12):
        for V in range(1, inventory_size + 1):
            cur_item = items[I]
            v_item = items_atr[cur_item][0]
            if I == 0:
                if v_item <= V:
                    dynamic_table[I][V].append(cur_item)
            else:
                take = []
                not_take = dynamic_table[I - 1][V]
                if v_item <= V:
                    take = [cur_item] + dynamic_table[I - 1][V - v_item]
                if sum([items_atr[x][1] for x in take]) > sum([items_atr[x][1] for x in not_take]):
                    dynamic_table[I][V] = take
                else:
                    dynamic_table[I][V] = not_take

    for i in dynamic_table:
        for j in i:
            s = " ".join(j)
            print(f"{s:<15}", end="")
        print()

    inventory = []
    for i in dynamic_table[-1][-1]:
        for _ in range(items_atr[i][0]):
            inventory.append(i)
    print()
    print(inventory[:4])
    print(inventory[4:])

    survival_points = 15
    for i in items:
        cost_item = items_atr[i][1]
        if i in inventory:
            survival_points += cost_item
        else:
            survival_points -= cost_item
    print(survival_points)

def comb(inventory_size): # для доп задания
    items_atr = {
        "r": (3, 25), "p": (2, 15), "a": (2, 15),
        "m": (2, 20), "i": (1, 5), "k": (1, 15),
        "x": (3, 20), "t": (1, 25), "f": (1, 15),
        "d": (1, 10), "s": (2, 20), "c": (2, 20)
    }
    items = list(items_atr.keys())
    inventories = []
    for i in range(1, 13):
        for combination in combinations(items, i):
            V = sum([items_atr[x][0] for x in combination])
            if V <= inventory_size:
                survival_points = 15
                for item in items:
                    cost_item = items_atr[item][1]
                    if item in combination:
                        survival_points += cost_item
                    else:
                        survival_points -= cost_item
                if survival_points > 0:
                    inventories.append(combination)
    for i in inventories:
        print(i)


# dynamic_programming(8)
# comb(8)