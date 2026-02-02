from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Modèle pour un cours
class Cours(BaseModel):
    id: int
    titre: str
    description: str
    instructeur: str
    duree: int  # en minutes

# Base de données fictive (liste en mémoire)
cours_db = [
    {
        "id": 1,
        "titre": "Python Avancé",
        "description": "Apprenez les concepts avancés de Python",
        "instructeur": "Alice",
        "duree": 120
    },
    {
        "id": 2,
        "titre": "FastAPI",
        "description": "Créez des APIs modernes avec FastAPI",
        "instructeur": "Bob",
        "duree": 90
    }
]

# ============ GET ============

# 1️⃣ Récupérer TOUS les cours
@app.get("/api/cours")
def get_all_cours():
    return cours_db

# 2️⃣ Récupérer UN cours par ID
@app.get("/api/cours/{cours_id}")
def get_cours_by_id(cours_id: int):
    for cours in cours_db:
        if cours["id"] == cours_id:
            return cours
    # Si le cours n'existe pas
    raise HTTPException(status_code=404, detail="Cours non trouvé")

# ============ POST ============

# 3️⃣ Créer un NOUVEAU cours
@app.post("/api/cours")
def create_cours(cours: Cours):
    # Vérifier que l'ID n'existe pas déjà
    for c in cours_db:
        if c["id"] == cours.id:
            raise HTTPException(status_code=400, detail="Ce cours existe déjà")
    
    # Ajouter le cours à la liste
    cours_db.append(cours.dict())
    
    return {
        "message": "Cours créé avec succès",
        "cours": cours
    }

# ============ PUT ============

# 4️⃣ Modifier un cours EXISTANT
@app.put("/api/cours/{cours_id}")
def update_cours(cours_id: int, cours_update: Cours):
    for i, cours in enumerate(cours_db):
        if cours["id"] == cours_id:
            # Mettre à jour le cours
            cours_db[i] = cours_update.dict()
            return {
                "message": "Cours modifié avec succès",
                "cours": cours_db[i]
            }
    
    raise HTTPException(status_code=404, detail="Cours non trouvé")

# ============ DELETE ============

# 5️⃣ Supprimer un cours
@app.delete("/api/cours/{cours_id}")
def delete_cours(cours_id: int):
    for i, cours in enumerate(cours_db):
        if cours["id"] == cours_id:
            # Supprimer le cours
            cours_supprime = cours_db.pop(i)
            return {
                "message": "Cours supprimé avec succès",
                "cours": cours_supprime
            }
    
    raise HTTPException(status_code=404, detail="Cours non trouvé")

# Route de bienvenue
@app.get("/")
def root():
    return {"message": "Bienvenue sur l'API des cours"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
