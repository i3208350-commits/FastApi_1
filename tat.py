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




s=sorted(tickets, key=lambda p:p["id"],reverse=True )
print(s)