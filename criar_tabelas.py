from database import Base, engine
from models import Funcionario

Base.metadata.create_all(bind=engine)
print("Tabelas criadas com sucesso!")
