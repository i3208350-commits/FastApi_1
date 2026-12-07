from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app=FastAPI()

tickets=[{
    "id": 1,
    "customer_name":"itamar",
    "title":"not working",
    "description": "The system stopped working",
    "priority": "LOW",
    "status": "CLOSED"
},{
    "id": 2,
    "customer_name": "eli",
    "title": "not working",
    "description": "The system stopped working",
    "priority": "LOW",
    "status": "OPEN"
}]

class item(BaseModel):
   
    customer_name: str
    title :str 
    description: str
    priority : str
    

@app.post("/tickets",status_code=201)
def opening_call(item:item):
    s=sorted(tickets, key=lambda p:p["id"],reverse=True )
    ticket = {
    "id": s[-1]["id"]+1,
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


@app.put("/tickets/{ticket_id}/{status}")
def updating(ticket_id :int,status :str):
    for i in tickets:
            if i["id"]==ticket_id:
                print("ppp")
                if i["status"]=="OPEN":
                    if status=="CLOSED" or status== "IN_PROGRESS":
                        i.update({"status":status})
                        return i
                    else:
                         raise HTTPException(status_code=422, detail={"detail":  "IN_PROGRESS"})
                if i["status"]=="IN_PROGRESS":
                    if status=="CLOSED" :
                            i.update({"status":status})
                            return i
                    else:
                        raise HTTPException(status_code=422, detail={"detail":  "IN_PROGRESS"})

                if i["status"]=="CLOSED ":
                     raise HTTPException(status_code=422, detail={"detail":  "IN_PROGRESS"})
            else:
                 return "not pound"
                 
                     

@app.delete("/tickets/{ticket_id}" ,status_code=204)

def delete(ticket_id :int):
        x=None
        for i in tickets:
            if i["id"]==ticket_id :
                x=i
        if x==None:
            raise HTTPException(status_code=404, detail={"detail":  "not found"})               
        
        if x["status"]=="CLOSED":  
            tickets.remove(x)
            return tickets   
        else:
             raise HTTPException(status_code=409, detail={"detail":  "not found"})        
    

  
@app.get("/tickets/summary")
def total():
    total=len(tickets)
    open=0
    closed=0
    in_progress=0
    high_priority_active=0
    for i in tickets:
        if i["status"]=="OPEN":
             open+=1
        if i["status"]=="CLOSED":
             closed+=1
        if i["status"]=="IN_PROGRESS":
             in_progress+=1
        if i["priority"]=="HIGH": 
             high_priority_active+=1     
        return{
        "total": total,
        "open": open,
        "in_progress": in_progress,
        "closed": closed,
        "high_priority_active": high_priority_active
        }
                   
