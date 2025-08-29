from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Funcionario(Base):
    __tablename__ = "funcionarios"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    matricula = Column(String(50), nullable=False)
    senha = Column(String(50), nullable=False)
    
    is_admin = Column(Boolean, default=False)
    
 
