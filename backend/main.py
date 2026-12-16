from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Autoriser notre site GitHub Pages
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # À restreindre ensuite
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def accueil():
    return {"message": "Serveur Python opérationnel !"}

@app.get("/somme")
def somme(a: int, b: int):
    return {"resultat": a + b}
