import getpass
from crypto import derive_key, generate_password
from database import *

def print_vault(entries):
    if not entries:
        print('\n No entries found \n')
        return

    current_category = None
    for entry_id, category, website, username, password in entries:
        if category != current_category:
            if current_category is not None:
                print()
            print(f'\n [{category}]')
            print(' ' + '-' * 30)
            current_category = category
        print(f'    ID: {entry_id}')
        print(f'    Website: {website}')
        print(f'    Username: {username}')
        print(f'    Password: {password}')
        print()


def main():
    init_db()
    print('\n Password Manager')
    print('='*30)
    master = getpass.getpass('Enter master password: ')
    key = derive_key(master)

    entries = get_entries(key)
    if entries and entries[0][4] == '[decryption failed]':
        print('\n Wrong password. Exiting...')
        return

    while True:
        print('\n Options:')
        print('1. View all passwords')
        print('2. Add new entry')
        print('3. Delete entry')
        print('4. Search by website')
        print('5. Exit')


        choice = input('\nEnter option: ').strip()

        if choice == '1':
            entries = get_entries(key)
            print_vault(entries)

        elif choice == '2':
            print('\nSelect a category:')
            print('  1. School')
            print('  2. Business')
            print('  3. Personal')
            print('  4. Create new category')

            cat_choice = input('\nChoose: ').strip()

            if cat_choice == '1':
                category = 'School'
            elif cat_choice == '2':
                category = 'Business'
            elif cat_choice == '3':
                category = 'Personal'
            elif cat_choice == '4':
                category = input('Enter category name: ').strip()
            else:
                print('Invalid option, defaulting to Personal.')
                category = 'Personal'

            website = input('Website: ').strip()
            username = input('Username: ').strip()

            gen = input('Generate password? (y/n): ').strip().lower()
            if gen == 'y':
                length = input('Length (default 16): ').strip()
                length = int(length) if length.isdigit() else 16
                password = generate_password(length)
                print(f'  Generated: {password}')

            else:
                password = getpass.getpass('Password: ')

            add_entry(category, website, username, password, key)
            print('Entry added.')

        elif choice == '3':
            entries = get_entries(key)
            print_vault(entries)
            entry_id = input('\nEnter ID to delete: ').strip()
            delete_entry(entry_id)
            print('Entry deleted.')


        elif choice == '4':

            keyword = input('Search website name: ').strip()
            results = search_entries(keyword, key)
            print_vault(results)

        elif choice == '5':
            print('Exiting...')
            break

        else:
            print('Invalid option. Try again.')


if __name__ == '__main__':
    main()