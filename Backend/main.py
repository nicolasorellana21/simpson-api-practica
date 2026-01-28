from fastapi import FastAPI
import httpx
from pydantic import BaseModel
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # SOLO para desarrollo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

simpsons_api_char = "https://thesimpsonsapi.com/api/characters"
simpsons_api_epi = "https://thesimpsonsapi.com/api/episodes"
BASE_IMAGE_URL = "https://thesimpsonsapi.com"

"""esta es la creacion del endpoint de caracteres"""

@app.get("/personajes")
async def get_characters():
    async with httpx.AsyncClient() as client:
        response = await client.get(simpsons_api_char)

    data = response.json()

    filter_characters = []

    for character in data["results"]:
        filter_characters.append({
            "id": character["id"],
            "edad": character.get("age"),
            "descripcion": character.get("description"),
            "nombre": character["name"],
            "foto": character.get("portrait_path"),
            "estado": character.get("status"),
        })
    
    return filter_characters

"""creacion de endpoint de episodios"""

@app.get("/episodes")
async def episodios():
    async with httpx.AsyncClient() as client:
        response = await client.get(simpsons_api_epi)

    data = response.json()
   # print(type(data))
   # print(data.keys())
    episodes_array = []

    for info_epi in data["results"]:
        image_path = info_epi.get("image_path")

        episodes_array.append(
            {
                "id": info_epi["id"],
                "imagen": f"{BASE_IMAGE_URL}{image_path}" if image_path else None,
                "episodio": info_epi["name"],
                "sinopsis": info_epi.get("synopsis"),
            }
        )
        print(f"{BASE_IMAGE_URL}{image_path}")

    return episodes_array

"""creacion de contrato de campos de episodios para api front"""
class EpisodesOut(BaseModel):
    id: int
    imagen: Optional[str]
    episodio: str
    sinopsis: Optional[str]

"""creacion de contrato de campos de personajes para api front"""
class CharacterOut(BaseModel):
     id: int
     edad: Optional[int]
     descripcion: Optional[str]
     nombre:str
     foto:Optional[str]
     estado:Optional[str]