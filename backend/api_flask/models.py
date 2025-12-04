#declaration de notre base de mode auquel tpus nos models vont heriteer

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Float, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()
#Initicalisation d`une instance de sqlalchemy pour interagir avec notre BD
db = SQLAlchemy(model_class=Base)



class Product(Base):
    __tablename__= 'products'  #nom de la table BD

    
    id = Column(Integer, primary_key=True, index=True)
    picture = Column(String(500), index=True, nullable=False)
    name = Column(String(200), index=True, nullable=False)
    description = Column(String(500), index=True, nullable=False)
    price = Column(Float, nullable=False)