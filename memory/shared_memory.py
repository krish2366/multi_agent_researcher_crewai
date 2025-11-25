import json
import os

MEMORY_PATH = "shared_memory.json"

def init_memory():
    if not os.path.exists(MEMORY_PATH):
        with open(MEMORY_PATH,"w") as f:
            json.dump({},f)

def load_shared_memory():
    if not os.path.exists(MEMORY_PATH):
        init_memory()
        return {}
    try:
        with open(MEMORY_PATH,"r") as f:
            return json.load(f)
    except: 
        return {}
    
def save_shared_memory(key, value):
    try:
        data = load_shared_memory()
        data[key] = value
        # print("SAVE MEMORY:", key, value)

        with open(MEMORY_PATH, "w") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print("ERROR in save_shared_memory:", e)
        # do NOT raise
        return
    