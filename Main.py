import time

print('Bem-Vindo ao Sistema de Gerenciamento de Clubes')
print('O que você deseja fazer?')
time.sleep(1)

print('1 - Cadastrar Unidade')
print('2 - Cadastrar Membros')
print('3 - Listar Unidades')
print('4 - Listar Membros')
print('5 - Sair')
time.sleep(1)

opcao = int(input('Digite a opção desejada: '))

if opcao == 1:
    print('Cadastrar Unidade')
    import CadastroUnidades
elif opcao == 2:
    print('Cadastrar Membros')
    import CadastroMembros
elif opcao == 3:
    print('Listar Unidades')
    import ListarUnidades
elif opcao == 4:
    print('Listar Membros')
    import ListarMembros
elif opcao == 5:
    print('Sair')
    exit()
else:
    print('Opção inválida')