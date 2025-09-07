import networkx as nx

G = nx.Graph()
letters = ["A", "Б", "B", "Г", "Д", "Е", "Ж", "И", "К"]
G.add_nodes_from(letters)

G.add_edges_from([
    ("A","B"), ("B","К"), ("К","И"), ("И","A"),
    ("Б","A"), ("Б","B"),
    ("Г","Д"), ("Д","Ж"), ("Ж","Е"), ("Е","Г"),
    ("A","Г"),  ("И","Е"), ("К","Ж")
])

matrix_from_table = [
    #1  2  3  4  5  6  7  8  9
    [0, 0, 0, 0, 0, 1, 0, 0, 1],  # П1
    [0, 0, 1, 0, 1, 0, 1, 0, 0],  # П2
    [0, 1, 0, 1, 0, 0, 0, 0, 1],  # П3
    [0, 0, 1, 0, 0, 1, 1, 0, 0],  # П4
    [0, 1, 0, 0, 0, 0, 0, 1, 0],  # П5
    [1, 0, 0, 1, 0, 0, 0, 1, 1],  # П6
    [0, 1, 0, 1, 0, 0, 0, 1, 0],  # П7
    [0, 0, 0, 0, 1, 1, 1, 0, 0],  # П8
    [1, 0, 1, 0, 0, 1, 0, 0, 0],  # П9
]

if len(matrix_from_table) != 9 or any(len(row) != 9 for row in matrix_from_table):
    raise ValueError("Таблица не размера 9x9")

# Построим граф H для П1...П9 из матрицы
H = nx.Graph()
p_nodes = [f"P{i}" for i in range(1,10)]
H.add_nodes_from(p_nodes)
for i in range(9):
    for j in range(i+1,9):
        if matrix_from_table[i][j]:
            H.add_edge(p_nodes[i], p_nodes[j])


# Найдём все изоморфизмы G <-> H (поиск биекций вершин)
gm = nx.algorithms.isomorphism.GraphMatcher(G, H,
    node_match=None,
    edge_match=None)

mappings = []
for iso in gm.isomorphisms_iter():
    mappings.append(iso)

if not mappings:
    print("Изоморфизма нет. Где-то ошибка(((")
else:
    print(f"Найден {len(mappings)} изоморфизм. Примеры соответствий:\n")

    for k,iso in enumerate(mappings[:5], start=1):
        print(f"Вариант {k}:")

        inv = {v:k for k,v in iso.items()}
        for i in range(1,10):
            p = f"P{i}"
            letter = inv.get(p, None)
            print(f"  {p} -> {letter}")
        print()