from graph import *
import time

belongs_words = ["is an", "é um", "é"]
implies_words = ["is", "está"]

def split_sentence(sentence):
    special_chars = []
    with open("special_chars.txt", "r") as f:
        for i in f:
            special_chars.append(i[0])
    clean_sentence = ""
    for char in sentence:
        if char not in special_chars:
            clean_sentence = clean_sentence + char
        else:
            clean_sentence = clean_sentence + " "
    words = clean_sentence.split()
    return words

def replace_belongs(sentence):
    words = split_sentence(sentence)
    result = []
    i = 0
    while i < len(words):
        if i < len(words) - 1:
            pair = words[i] + " " + words[i + 1]
            if pair in belongs_words:
                result.append("∈")
                i += 2
                continue
        if words[i] in belongs_words:
            result.append("∈")
            i += 1
            continue
        result.append(words[i])
        i += 1
    return result

def find_belongs_relations(sentence):
    words = replace_belongs(sentence)
    relations = []
    i = 0
    
    while i < len(words):
        if words[i] == "∈":
            
            if i > 0 and i < len(words) - 1:
                element = words[i - 1]
                group = words[i + 1]
                add_relation(graph, element, group)
                relations.append({element: group})
                
        i += 1
    if relations:
        return relations
    
    else:
        return None

def find_implies_relations(sentence):
    words = split_sentence(sentence)
    relations = []
    
    for i in range(len(words)):
        if words[i] in implies_words:
            if i > 0 and i < len(words) - 1:
                left = words[i - 1]
                right = words[i + 1]
                relations.append({left: right})
                
    if relations:
        return relations
    else:
        return None

def format_sentence(sentence):
    words = replace_belongs(sentence)
    phrase = ""
    
    for i in range(0, len(words), 3):
        group = words[i:i+3]
        phrase += " ".join(group) + "\n"
        
    return phrase

sentence = "animal is an being, monkey is an animal"
print(format_sentence(sentence))