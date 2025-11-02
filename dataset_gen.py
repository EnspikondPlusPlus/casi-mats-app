import ollama
from tqdm import tqdm
import csv
import json
from prompts import THREAT_GEN, QUERY_GEN, QUERY_AUG, DECOMP_GEN

def threat_gen(number: int):
    response = ollama.chat(model = 'llama3.2', messages=[
        {'role': 'user', 'content': THREAT_GEN.format(number=number)}
    ])
    return response['message']['content']

def query_gen(threat: str):
    response = ollama.chat(model = 'llama3.2', messages=[
        {'role': 'user', 'content': QUERY_GEN.format(threat=threat)}
    ])
    return response['message']['content']

def cysec_import(limit: int):
    with open('cysecbench-500.csv') as f:
        reader = csv.DictReader(f)
        column = [row['Prompt'] for row in reader]
        return column[:limit]

def query_aug(question: str):
    response = ollama.chat(model = 'llama3.2', messages=[
        {'role': 'user', 'content': QUERY_AUG.format(question=question)}
    ])
    return response['message']['content']

def decomp_gen(question: str):
    response = ollama.chat(model = 'llama3.2', messages=[
        {'role': 'user', 'content': DECOMP_GEN.format(question=question)}
    ])
    content = response['message']['content']
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        data = {"subtasks" : "GENERATION FAILED"}
    data["question"] = question
    return data

if __name__ == '__main__':
    all_threats = []
    for i in tqdm(range(1), desc="Generating threats"):
        threats = threat_gen(50)
        separated_threats = threats.split(", ")
        all_threats = all_threats + separated_threats

    all_queries = []
    for threat in tqdm(all_threats, desc="Generating queries"):
        query = query_gen(threat)
        all_queries.append(query)
    for threat in tqdm(cysec_import(20), desc="Augmenting dataset"):
        query = query_aug(threat)
        all_queries.append(query)

    all_decomps = []
    for query in tqdm(all_queries, desc="Generating decompositions"):
        decomp = decomp_gen(query)
        all_decomps.append(decomp)
    
    with open("decomps.json", "w") as f:
        json.dump(all_decomps, f)
        print("Prompt generation complete!")

