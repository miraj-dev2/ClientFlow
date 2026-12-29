from fastapi import APIRouter, HTTPException
from app.schemas.clients import ClientCreate, ClientResponse, ClientStatus, ClientPatch

from datetime import date
router = APIRouter(prefix="/clients", tags=["Clients"])
clients: list[dict] = [
    {
        "id": 1,
        "name": "Rahim Ahmed",
        "company": "TechNova Solutions",
        "email": "rahim@technova.com",
        "phone": "+8801712345678",
        "service": "Website Development",
        "status": "active",
        "date_joined": date(2026, 12, 10),
    },
    {
        "id": 2,
        "name": "Sarah Khan",
        "company": "Digital Growth BD",
        "email": "sarah@digitalgrowth.com",
        "phone": "+8801812345679",
        "service": "AI Chatbot Development",
        "status": "active",
        "date_joined": date(2026, 12, 15),
    },
    {
        "id": 3,
        "name": "Tanvir Hasan",
        "company": "Creative Pixel",
        "email": "tanvir@creativepixel.com",
        "phone": "+8801912345680",
        "service": "Automation Services",
        "status": "inactive",
        "date_joined": date(2026, 12, 20),
    },
    {
        "id": 4,
        "name": "Nadia Islam",
        "company": "NextGen Commerce",
        "email": "nadia@nextgencommerce.com",
        "phone": "+8801612345681",
        "service": "E-commerce Platform",
        "status": "active",
        "date_joined": date(2026, 12, 25),
    },
]
@router.get("/")
def get_clients():
    return clients


@router.get("/{client_id}")
def client_id(client_id:int):
    results = [client for client in clients if client["id"] == client_id]
    if not results:
        raise HTTPException(status_code=404, detail = "Client not found")

    return results[0]

@router.post("/", response_model=ClientResponse, status_code=201)
def clients_create(client : ClientCreate):
    for existing_client in clients:
        if existing_client["email"] == client.email or existing_client["phone"] == client.phone:
            raise HTTPException(status_code=409, detail="User already exists")
    new_client = {
        "id" : len(clients) + 1,
        **client.model_dump(),
        "date_joined": date.today()
    }

    clients.append(new_client)
    return new_client
    

@router.patch("/{client_id}", response_model=ClientResponse)
def update_client(client_id: int, client: ClientPatch):

    existing_client = next(
        (c for c in clients if c["id"] == client_id),
        None
    )

    if existing_client is None:
        raise HTTPException(status_code=404, detail="Client not found")

    update_data = client.model_dump(exclude_unset=True)

    if "email" in update_data:
        if any(c["email"] == update_data["email"] for c in clients if c["id"] != client_id):
            raise HTTPException(status_code=409, detail="Email already exists")

    if "phone" in update_data:
        if any(c["phone"] == update_data["phone"] for c in clients if c["id"] != client_id):
            raise HTTPException(status_code=409, detail="Phone already exists")

    existing_client.update(update_data)

    return existing_client


@router.delete("/{client_id}")
def delete_client(client_id: int):
    existing_client = next(
        (c for c in clients if c["id"] == client_id),None
    )
    if existing_client is None:
        raise HTTPException(status_code=404, detail="Client not found")

    clients.remove(existing_client)
    return {"message": "Client deleted successfully"}


