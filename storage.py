import json
from json import JSONDecodeError


def write_data(new_data):
    data = fetch_data()
    data.append(new_data)
    with open('data.json','w',encoding='utf-8') as js:
        json.dump(data,js,indent=2,ensure_ascii=False)
        
    
def fetch_data():
    try:
        with open('data.json','r',encoding='utf-8'):...
    except (FileNotFoundError,JSONDecodeError):
        print("file in wrong format!! creating new file....")
        with open('data.json','w',encoding='utf-8') as js:
            json.dump([],js,indent=2,ensure_ascii=False)
    with open('data.json','r',encoding='utf-8') as js:
        data = json.load(js)
        return data  
def update_data(new_data):
    with open('data.json','w',encoding='utf-8') as js:
        json.dump(new_data,js,indent=2,ensure_ascii=False)
        
    