from database import SessionLocal
from models import Funcionario

class Gerencia:
    def __init__(self):
        self.session = SessionLocal()
        
    def login(self,email,senha):
        funcionario = self.session.query(Funcionario).filter_by(email=email,senha=senha).first()
        if funcionario:
            print('Login feito com sucesso')
            return funcionario
        else:
            print('Credenciais inválidas')
            return None

    def cadastrarFuncionario(self, nome, email, matricula, senha,is_admin=False):
        funcionario = Funcionario(nome=nome, email=email, matricula=matricula, senha=senha,is_admin=is_admin)
        self.session.add(funcionario)
        self.session.commit()
        return f"Funcionario {nome} cadastrado com sucesso!"

    def removerFuncionario(self, nome):
        funcionario = self.session.query(Funcionario).filter_by(nome=nome).first()
        if funcionario:
            self.session.delete(funcionario)
            self.session.commit()
            return f"O funcionário {nome} foi removido com sucesso"
        return "O funcionário solicitado não foi encontrado"

    def buscarFuncionario(self, nome):
        return self.session.query(Funcionario).filter_by(nome=nome).first()

    def atualizarFuncionario(self, nome, novoNome, novoEmail, novaMatricula, novaSenha):
        funcionario = self.buscarFuncionario(nome)
        if funcionario:
            funcionario.nome = novoNome
            funcionario.email = novoEmail
            funcionario.matricula = novaMatricula
            funcionario.senha = novaSenha
            self.session.commit()
            return "Os dados do funcionário foram atualizados com sucesso"
        return "O funcionário solicitado não foi encontrado"
    
    

    def listarFuncionarios(self):
        return self.session.query(Funcionario).all()
    
    def verMeuPerfil(self,usuario_logado):
        
        print('Suas informações')
        print(f'ID:{usuario_logado.id}')
        print(f'Nome: {usuario_logado.nome}')
        print(f'Email:{usuario_logado.email}')
        print(f'Matricula: {usuario_logado.matricula}')
        print(f"Administrador: {'Sim' if usuario_logado.is_admin else 'Não'}")
