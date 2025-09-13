import os

# Mapeamento correto conforme App.jsx
rename_map = {
    "src/pages/Autenticacao/Home.jsx": "Home.jsx",
    "src/pages/Autenticacao/Criar_Conta.jsx": "Criar_Conta.jsx",
    "src/pages/Autenticacao/Erro404.jsx": "Erro404.jsx",
    "src/pages/Autenticacao/Esqueceu_senha.jsx": "Esqueceu_senha.jsx",
    "src/pages/Autenticacao/Verificacao_recuperacao.jsx": "Verificacao_recuperacao.jsx",
    "src/pages/Autenticacao/alteracao_senha.jsx": "alteracao_senha.jsx",
    "src/pages/Autenticacao/Tela_cadastrada.jsx": "Tela_cadastrada.jsx",

    "src/pages/Home/Tela.jsx": "Tela.jsx",
    "src/pages/Home/Quizzes.jsx": "Quizzes.jsx",
    "src/pages/Home/Certificados.jsx": "Certificados.jsx",
    "src/pages/Home/Perfil.jsx": "Perfil.jsx",

    "src/pages/Home/Disciplinas/Desenvolvimento_Web/Quiz_Iniciado.jsx": "Quiz_Iniciado.jsx",
    "src/pages/Home/Disciplinas/Desenvolvimento_Web/desistiu.jsx": "desistiu.jsx",

    "src/pages/Home/Disciplinas/Quizzes_de_Programacao/Quiz_iniciado.jsx": "Quiz_iniciado.jsx",
    "src/pages/Home/Disciplinas/Quizzes_de_Programacao/desistiu_2.jsx": "desistiu_2.jsx",
}

for path, correct_name in rename_map.items():
    dir_path = os.path.dirname(path)
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)

    # procura qualquer arquivo com mesmo nome base (ignorando maiúsculas/minúsculas)
    if os.path.exists(path):
        print(f"✅ Já está correto: {path}")
    else:
        # procura arquivo parecido na pasta
        for file in os.listdir(dir_path):
            if file.lower() == correct_name.lower():
                old_path = os.path.join(dir_path, file)
                new_path = os.path.join(dir_path, correct_name)
                os.rename(old_path, new_path)
                print(f"🔄 Renomeado: {old_path} → {new_path}")
                break
        else:
            print(f"⚠️ Arquivo não encontrado para: {correct_name}")
