from sqlalchemy import text
from database import engine  

alter_sql = """
ALTER TABLE funcionarios 
ADD COLUMN is_admin TINYINT(1) DEFAULT 0;
"""

with engine.begin() as conn:
    try:
        conn.execute(text(alter_sql))
        print("Coluna 'is_admin' adicionada com sucesso!")
    except Exception as e:
        print("Erro ao adicionar a coluna (provavelmente ela já existe):", e)
