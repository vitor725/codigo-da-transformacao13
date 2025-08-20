class Usuario:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha

class SistemaCadastro:
    def __init__(self):
        self.usuarios = []

    def cadastrar_usuario(self):
        nome = input("Digite seu nome: ")
        email = input("Digite seu email: ")
        senha = input("Digite sua senha: ")

        # Verificando se o email já está cadastrado
        for usuario in self.usuarios:
            if usuario.email == email:
                print("Email já cadastrado!")
                return

        # Cadastrando o usuário
        usuario = Usuario(nome, email, senha)
        self.usuarios.append(usuario)
        print("Usuário cadastrado com sucesso!")

    def listar_usuarios(self):
        if not self.usuarios:
            print("Nenhum usuário cadastrado!")
            return

        print("Usuários cadastrados:")
        for i, usuario in enumerate(self.usuarios, start=1):
            print(f"{i}. Nome: {usuario.nome}, Email: {usuario.email}")

    def excluir_usuario(self):
        email = input("Digite o email do usuário que deseja excluir: ")

        # Verificando se o email está cadastrado
        for usuario in self.usuarios:
            if usuario.email == email:
                self.usuarios.remove(usuario)
                print("Usuário excluído com sucesso!")
                return

        print("Email não encontrado!")

def main():
    sistema = SistemaCadastro()

    while True:
        print("\nSistema de Cadastro")
        print("1. Cadastrar usuário")
        print("2. Listar usuários")
        print("3. Excluir usuário")
        print("4. Sair")

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            sistema.cadastrar_usuario()
        elif opcao == "2":
            sistema.listar_usuarios()
        elif opcao == "3":
            sistema.excluir_usuario()
        elif opcao == "4":
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
