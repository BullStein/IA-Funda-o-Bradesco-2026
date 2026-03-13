import os
import json


def load_graph():
    with open("graph.json","r") as f:
        graph = json.load(f)
    return graph

graph = load_graph() #local graph

def save_graph(data):
    with open("graph.json","w", encoding="utf-8") as f:
        json.dump(data,f,indent=5)
    
def add_relation(graph,concept,superconcept):
    if concept not in graph:
        graph[concept] = []
        
    if superconcept not in graph[concept]: 
        graph[concept].append(superconcept)
        
    save_graph(graph)

def all_superconcept(concept,graph):
    visited = set()
    queue = [concept]

    while queue:
        actual = queue.pop(0)
        
        for neighbor in graph.get(actual, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                print(neighbor)
    return visited

def enumerated_superconcepts(concept,graph):
    superconcepts = all_superconcept(concept,graph)
    print(f"conceito -> {concept}")
    for i,y in enumerate(superconcepts):
        print(f"{i+1}. {y}")

if __name__ == "__main__" :
    all_superconcept(graph, )
     
     
     
     
     
     
     
     
     
     