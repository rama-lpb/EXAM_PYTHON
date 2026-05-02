from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.config.database import Base


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    mot_de_passe = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class Fournisseur(Base):
    __tablename__ = 'fournisseurs'

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    telephone = Column(String, unique=True, nullable=False)
    adresse = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    approvisionnements = relationship('Approvisionnement', back_populates='fournisseur')


class Produit(Base):
    __tablename__ = 'produits'

    id = Column(Integer, primary_key=True, index=True)
    libelle = Column(String, unique=True, nullable=False)
    prix_unitaire = Column(Numeric(10, 2), nullable=False)
    quantite_stock = Column(Integer, nullable=False, default=0)
    image_url = Column(String, nullable=False)
    cloudinary_public_id = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    approvisionnements = relationship('Approvisionnement', back_populates='produit')


class Approvisionnement(Base):
    __tablename__ = 'approvisionnements'

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    quantite = Column(Integer, nullable=False)
    fournisseur_id = Column(Integer, ForeignKey('fournisseurs.id'), nullable=False)
    produit_id = Column(Integer, ForeignKey('produits.id'), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    fournisseur = relationship('Fournisseur', back_populates='approvisionnements')
    produit = relationship('Produit', back_populates='approvisionnements')
