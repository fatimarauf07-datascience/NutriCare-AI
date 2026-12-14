import json, os
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
PROFILE_FILE = os.path.join(DATA_DIR, "patients.json")
CHAT_FILE = os.path.join(DATA_DIR, "chat.json")

def _read(path, default):
    try:
        with open(path,"r",encoding="utf-8") as f: return json.load(f)
    except (FileNotFoundError,json.JSONDecodeError): return default

def _write(path, data):
    os.makedirs(DATA_DIR,exist_ok=True)
    with open(path,"w",encoding="utf-8") as f: json.dump(data,f,indent=2,ensure_ascii=False)

def save_profile(profile,result):
    records = _read(PROFILE_FILE,[])
    records.append({"saved_at":datetime.now().strftime("%Y-%m-%d %H:%M"),"profile":profile,"result":result})
    _write(PROFILE_FILE,records)

def load_profiles():
    return _read(PROFILE_FILE,[])

def save_chat(messages):
    _write(CHAT_FILE,messages[-60:])

def load_chat():
    return _read(CHAT_FILE,[])
