from fastapi import FastAPI
from typing import Optional

app = FastAPI(title="Motorbike Rental API")


@app.get("/")
async def root() -> dict:
    return {
        "name": "Motorbike Rental API",
        "version": "1.0.0",
        "domain": "motorbike-rental"
    }


@app.get("/{actor}/{name}")
async def welcome(actor: str, name: str, language: Optional[str] = "es") -> dict:
    messages = {
        "es": f"¡Bienvenido al sistema de alquiler de motos, {name}!",
        "en": f"Welcome to the motorbike rental system, {name}!",
        "fr": f"Bienvenue dans le système de location de motos, {name}!"
    }

    return {
        "actor": actor,
        "message": messages.get(language, messages["es"])
    }


@app.get("/{entity}/{identifier}/info")
async def entity_info(entity: str, identifier: str, detail_level: Optional[str] = "basic") -> dict:
    
    if entity == "bikes":
        basic = {
            "id": identifier,
            "model": "Yamaha MT-07",
            "status": "available"
        }
        full = {
            **basic,
            "year": 2023,
            "engine": "689cc",
            "maintenance_status": "ok"
        }

    elif entity == "customers":
        basic = {
            "id": identifier,
            "name": "Juan Pérez",
            "active": True
        }
        full = {
            **basic,
            "license": "A2",
            "rentals": 5
        }

    elif entity == "rentals":
        basic = {
            "id": identifier,
            "bike_id": "B001",
            "customer_id": "C001"
        }
        full = {
            **basic,
            "start_date": "2026-04-01",
            "end_date": "2026-04-05",
            "status": "completed"
        }

    elif entity == "maintenance":
        basic = {
            "id": identifier,
            "bike_id": "B001",
            "status": "scheduled"
        }
        full = {
            **basic,
            "date": "2026-05-01",
            "type": "oil change"
        }

    else:
        return {"error": "Entidad no válida"}

    return basic if detail_level == "basic" else full


@app.get("/service/schedule")
async def schedule(hour: int) -> dict:
    
    if 6 <= hour <= 11:
        return {
            "message": "Horario de mañana - Alta disponibilidad de motos",
            "available": ["rentals", "customer support"]
        }

    elif 12 <= hour <= 17:
        return {
            "message": "Horario de tarde - Gestión de alquileres activa",
            "available": ["rentals", "returns", "maintenance"]
        }

    else:
        return {
            "message": "Horario nocturno - Servicio limitado",
            "available": ["emergency support"]
        }


@app.get("/health")
async def health() -> dict:
    return {
        "status": "healthy",
        "domain": "motorbike-rental"
    }