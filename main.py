from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app=FastAPI()

tickets=[{
    "id": 1,
    "customer_name":"itamar",
    "title":"not working",
    "description": "The system stopped working",
    "priority": "LOW",
    "status": "open"
},{
    "id": 2,
    "customer_name": "eli",
    "title": "not working",
    "description": "The system stopped working",
    "priority": "LOW",
    "status": "open"
}]

class item(BaseModel):
   
    customer_name: str
    title :str 
    description: str
    priority : str
    

@app.post("/tickets",status_code=201)
def opening_call(item:item):
    ticket = {
    "id": len(tickets)+1,
    "customer_name": item.customer_name,
    "title": item.title,
    "description": item.description,
    "priority": item.priority,
    "status": "open"
}

    if len(ticket["title"])==0 and len(ticket["customer_name"]==0):
        raise HTTPException(status_code=422, detail="Inserting empty fields")
    if len(ticket["description"])<5:
        raise HTTPException(status_code=422, detail="Inserting a reading field that is too short")
    if ticket["priority"] not in ["LOW","MEDIUM","HIGH"]:
            raise HTTPException(status_code=422, detail="Priority can only be LOW, MEDIUM or HIGH.")
    
    tickets.append(ticket)
    
    return tickets


@app.get("/tickets",status_code=201)
def viewing_filtering(status : str = None,priority : str = None):
    for i in tickets:
        if status != None and  priority != None:
            if status == i["status"]:
                if priority== i["priority"]:
                    return i
            else: 
                return []
        elif status != None and  priority == None:
            if  status == i["status"]:
                return i
            else:
                return []
        elif status == None and  priority != None:
            if  priority == i["priority"]:
                return i
            else:
                    return []
        else:
            return tickets
                
@app.get ("/tickets{ticket_id}")
def ticket_id(ticket_id :int):
    for i in tickets:
        if i["id"]==ticket_id :
            return i
    
    raise HTTPException(status_code=422, detail={"detail": "Ticket not found"})


