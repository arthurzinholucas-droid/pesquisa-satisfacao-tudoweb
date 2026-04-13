# Programa de Pesquisa de Satisfação - TudoWeb

# Configuração do número de entrevistados
# Para o teste solicitado, utilize 10. Para a versão final, utilize 50.
total_entrevistados = 10 

excelente = 0
bom = 0
ruim = 0

print(f"--- Início da Pesquisa de Satisfação ({total_entrevistados} entrevistados) ---")

for i in range(1, total_entrevistados + 1):
    print(f"\nEntrevistado nº {i}:")
    nome = input("Digite o nome: ")
    idade = input("Digite a idade: ")
    
    print("Opinião sobre o atendimento:")
    print("1: EXCELENTE | 2: BOM | 3: RUIM")
    
    # Coleta da opinião
    opiniao = input("Escolha uma opção (1, 2 ou 3): ")
    
    # Estrutura de decisão para verificar a opinião
    if opiniao == "1":
        excelente += 1
    elif opiniao == "2":
        bom += 1
    elif opiniao == "3":
        ruim += 1
    else:
        print("Opção inválida. Esta resposta não será contabilizada.")

# Exibição dos resultados finais
print("\n" + "="*30)
print("RESULTADO DA PESQUISA")
print("="*30)
print(f"a) Quantidade de respostas EXCELENTE: {excelente}")
print(f"b) Quantidade de respostas RUIM: {ruim}")
print(f"Total de respostas BOM: {bom}")
print("="*30)