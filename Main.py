import time
from Listar import ListMembros, ListUnidades, ListClass, ListEspec

print('Bem-Vindo ao Sistema de Gerenciamento de Clubes')
print('O que você deseja fazer?')
time.sleep(1)

print('1 - Cadastrar Unidade')
print('2 - Listar Unidades')
print('3 - Cadastrar Membros')
print('4 - Listar Membros')
print('5 - Cadastrar Classe')
print('6 - Listar Classe')
print('7 - Cadastrar Especialidade')
print('8 - Listar Especialidade')
print('9 - Sair')
time.sleep(1)

opcao = int(input('Digite a opção desejada: '))

if opcao == 1:
    print('Cadastrar Unidade')
    import CadastroUnidades
elif opcao == 2:
    print('Listar Unidades')
    ListUnidades()
elif opcao == 3:
    print('Cadastrar Membros')
    import CadastroMembros
elif opcao == 4:
    print('Listar Membros')
    ListMembros()
elif opcao == 5:
    print('Cadastrar Classe')
    import CadClass
elif opcao == 6:
    print('Listar Classe')
    ListClass()
elif opcao == 7:
    print('Cadastrar Especialidade')
    import CadEsp
elif opcao == 8:
    print('Listar Especialidade')
    ListEspec()
elif opcao == 9:
    print('Sair')
    exit()
else:
    print('Opção inválida')