def dictionary(First,Second):
    Dict[First] = Second

def main():
    print(Dict)
    num = int(input('How many entries do you want to add :'))

    for i in range(0, num):
        first = input('\nWhats the name of the person :')
        second = input('Whats the value of that parson :')

        dictionary(first, second)

    main_out()

def remover():
    print(Dict)
    num_remove = int(input('\nHow many do u want to remove :'))

    for o in range(0,num_remove):
        to_remove = input ('What do u want to remove :')
        del Dict[to_remove]

    main_out()

def main_out():
    ques = input('\nDo u want to make any changes[Yes or No]? : ')
    if ques.capitalize() == 'Yes':
        ques = input('\nDo u want to [Add] or [Remove] data :')

        if ques.capitalize() == 'Add':
            main()

        elif ques.capitalize() == 'Remove':
            remover()

        else:
            print('Re-reun the programm with the correct info.')

    elif ques.capitalize() == 'No':
        print('\nThank you for using the program')

    else:
        print('\nRe-run the program with the correct info.')

Dict = {}

main()

print(f'''\nThank you for using my program
the curent dictionary has {Dict}''')
