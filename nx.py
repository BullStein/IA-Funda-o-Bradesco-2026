import networkx as nx
import matplotlib.pyplot as plt
from graph import *

G = nx.DiGraph()

graph = load_graph()

for concept in graph:
    for relation in graph[concept]:
        G.add_edge(concept, relation)

plt.figure(figsize=(10, 6))
nx.draw(
    G,
    with_labels=True, 
    node_size=3000,     
    font_size=10,       
    node_color="white",
    font_weight="bold" 
)

plt.title("Grafo de conhecimento")
plt.show()