import time
from Listar import ListMembros, ListUnidades, ListClass, ListEspec
from Cadastros import CadastroMembros, CadastroUnidades, CadastroClass, CadastroEsp

print('Bem-Vindo ao Sistema de Gerenciamento de Clubes')
while True:
    print('O que você deseja fazer?')
    time.sleep(1)

    # Teste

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
        CadastroUnidades()
    elif opcao == 2:
        print('Listar Unidades')
        ListUnidades()
    elif opcao == 3:
        print('Cadastrar Membros')
        CadastroMembros()
    elif opcao == 4:
        print('Listar Membros')
        ListMembros()
    elif opcao == 5:
        print('Cadastrar Classe')
        CadastroClass()
    elif opcao == 6:
        print('Listar Classe')
        ListClass()
    elif opcao == 7:
        print('Cadastrar Especialidade')
        CadastroEsp()
    elif opcao == 8:
        print('Listar Especialidade')
        ListEspec()
    elif opcao == 9:
        print('Sair')
        break
    else:
        print('Opção inválida')