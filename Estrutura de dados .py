
dados = {input("Cadastre o usuário: "): input("Cadastre a senha: ")}

print("\n--- LOGIN ---")
login = input("Usuário: ")
senha = input("Senha: ")

if login in dados and dados[login] == senha:
    print("Logado com sucesso! Valeu.")
else:
    print("Usuário ou senha incorretos.")