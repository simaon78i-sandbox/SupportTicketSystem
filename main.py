from fastapi import FastAPI,HTTPException,status,Request
import heplers
from storage import write_data,fetch_data, update_data

"""
ticket = {
"id": 1,
"customer_name": "David",
"title": "Internet problem",
"description": "No internet connection",
"priority": "HIGH",
"status": "OPEN"
}
"""

app = FastAPI()



@app.post('/tickets',status_code=status.HTTP_201_CREATED)
def recive_call(ticket:dict):
    try:
        heplers.validate_call(ticket)
    except HTTPException as e:
        return e
    ticket['id'] = heplers.get_next_id()
    ticket['status'] = 'OPEN'
    write_data(ticket)
    return ticket

@app.get('/tickets',status_code=status.HTTP_200_OK)
def return_calls(priority:str|None = None,status:str|None = None):
    try:
        heplers.validate_priority(priority)
        heplers.validate_status(status)
    except HTTPException as e:
        return f"Error:{e}"
    value_to_return = fetch_data()
    if priority:
        value_to_return = list(filter(lambda d:d['priority']==priority,value_to_return))
    if status:
        value_to_return = list(filter(lambda d:d['status']==status,value_to_return))
    return value_to_return

@app.get('/tickets/summary')
def get_summary():  
    data = fetch_data()
    total = len(data)
    open = len(list(filter(lambda d:d['status']=='OPEN',data)))
    in_progress = len(list(filter(lambda d:d['status']=='IN_PROGRESS',data)))
    closed = len(list(filter(lambda d:d['status']=='CLOSED',data)))
    high_proiotity = len(list(filter(lambda d:d['status'] in ['OPEN','IN_PROGRESS'] or d['priority']=='HIGH',data)))
    return {'total': total,
            'open': open,
            'in_progress': in_progress,
            'closed': closed,
            'high_priority_active': high_proiotity}

@app.get('/tickets/{ticket_id}')
def get_ticket_by_id(ticket_id:int):
    try:
        heplers.validate_id(ticket_id)
    except HTTPException as e:
        return e
    ticket_id = int(ticket_id)
    value_to_return = fetch_data()
    value_to_return = list(filter(lambda d:d['id'] == ticket_id,value_to_return))
    return value_to_return

@app.put('/tickets/{ticket_id}/status',status_code=status.HTTP_200_OK)
def update_status(ticket_id:int,status:str):
    try:
        heplers.validate_id(ticket_id)
        heplers.validate_ststus_update(ticket_id,status)
    except HTTPException as e:
        return e
    ticket_id = int(ticket_id)
    ticket = get_ticket_by_id(ticket_id)[0]
    data = fetch_data()
    ticket_idx = data.index(ticket)
    ticket[0]['status'] = status
    data.pop(ticket_idx)
    data.insert(ticket_idx,ticket)
    update_data(data)
    return {'status':status}

@app.delete('/tickets/{ticket_id}')
def delete_ticket(ticket_id:int):
    try:
        heplers.validate_id(ticket_id)
        heplers.validate_status_closed(ticket_id)
    except HTTPException as e:
        return e
    data = fetch_data()
    ticket = get_ticket_by_id(ticket_id)[0]
    ticket_idx = data.index(ticket)
    data.pop(ticket_idx)
    update_data(data)
    return {'status_code':204}

@app.middleware('http')
async def log_request(request:Request,call_next):
    response = await call_next(request)
    print(f'{request.method} {request.url.path} -> {response.status_code}')
    return response