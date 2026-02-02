from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from database import Base

# Modèle pour un cours dans la base de données
class CoursDB(Base):
    __tablename__ = "cours"
    
    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String, index=True)
    description = Column(String)
    instructeur = Column(String)
    duree = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
