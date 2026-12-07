from operator import index
from fastapi.openapi.utils import status_code_ranges
from storage import fetch_data
from fastapi import HTTPException, status
import main

"""
Helpers
"""
def get_next_id():
    data = fetch_data()
    if not data:
        return 1
    return data[-1]["id"]+1
"""
Validations
"""
   
def validate_call(ticket):
    try:
        if not type(ticket['customer_name'])== str or not type(ticket['title']) == str or not \
            ticket['customer_name'] or not ticket['title']:
            raise HTTPException(status_code=422,detail='Cutomer name and title cannot be empty.')
        if not type(ticket['description'])==str or len(ticket['description']) <5:
            raise HTTPException(status_code=422,detail='Description must contain at least 5 Characters.')
        if not type(ticket['priority'])==str or ticket['priority'] not in ['HIGH','MEDIUM','LOW']:
            raise HTTPException(status_code=422,detail="Priority must be HIGH,MEDUIM or LOW")
    except HTTPException as e:
        raise HTTPException(f"Error:{e}")
    except KeyError:
        raise HTTPException(status_code=422,detail="Error:Ticket in the wrong format.")
    
def validate_priority(priority):
     if priority and (not type(priority)==str or priority not in ['HIGH','MEDIUM','LOW']):
            raise HTTPException(status_code=422,detail="Priority must be HIGH,MEDUIM or LOW")

def validate_status(status):
         if status and (not type(status)==str or status not in ['OPEN','IN_PROGRESS','CLOSED']):
            raise HTTPException(status_code=422,detail="Status must be OPEN,IN_PROGRESS or CLOSED")
    
def validate_id(ticket_id):
    try:
        ticket_id = int(ticket_id)
    except ValueError:
        raise HTTPException(status_code=422, detail='Id must be integer.')
    value_to_return = fetch_data()
    ticket_id = int(ticket_id)
    value_to_return = list(filter(lambda d:d["id"] == ticket_id, value_to_return))
    if not value_to_return:
        raise HTTPException(status_code=404,detail='Ticket not found')
    
def validate_ststus_update(ticket_id,status):
    ticket_id = int(ticket_id)
    data = fetch_data()
    call = list(filter(lambda d:d['id'] == ticket_id,data))
    current_status = call[0]['status']
    lst_of_options = ["OPEN","IN_PROGRESS","CLOSED"]
    current_status_idx = lst_of_options.index(current_status)
    if current_status == "CLOSED":
        raise HTTPException(status_code=409)
    if status not in lst_of_options[current_status_idx+1:]:
        raise HTTPException(status_code=409)
    
def validate_status_closed(ticket_id):
    ticket = main.get_ticket_by_id(ticket_id)[0]
    if ticket['status'] != "CLOSED":
        raise HTTPException(status_code=409)
        
        
        