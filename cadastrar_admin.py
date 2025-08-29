from gerencia import Gerencia

gerencia = Gerencia()

print(gerencia.cadastrarFuncionario(
    nome="Alan",
    email="alan123",
    matricula="0001",
    senha="123456",
    is_admin=True
))
