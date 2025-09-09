books_retrieved_filepath = 'books_retrieved.txt'
books_available_filepath = 'books_available.txt'
books_remaining_filepath = 'books_remaining.txt'

with open(books_retrieved_filepath, 'r', encoding='utf-8') as retrieved_file:
    retrieved_list = retrieved_file.readlines()

with open(books_available_filepath, 'r', encoding='utf-8') as available_file:
    available_list = available_file.readlines()

remaining_list = list(set(retrieved_list) - set(available_list))

with open(books_remaining_filepath, 'w', encoding='utf-8') as remaining_file:
    remaining_file.writelines(sorted(remaining_list))