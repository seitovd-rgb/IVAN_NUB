flags = {
    'ru': {'red blue', 'white'},
    'kg': {"red yellow", 'red'},
    'ua': {"red blue", 'red', 'blue'},
    'uk': {"yellow", "blue"},
    'kz': {'blue yellow', 'blue'}
}
flags['us'] = {'red', 'white', 'blue'}
flags['de'] = {'black', 'red', 'yellow'}
flags['fr'] = {'blue', 'white', 'red'}
while True:
    user_input = input("Введите цвета флагов через пробел (или 'exit' для выхода): ")
    if user_input == 'exit':
        print("Выход из программы.")
        break
    input_colors = set(user_input.split())

    matching_domains = []
    for domain, colors in flags.items():
        flat_colors = set()
        for color in colors:
            flat_colors.update(color.split())

    if input_colors.issubset(flat_colors):
            matching_domains.append(domain)

    if matching_domains:
        print("Подходящие домены:")
        for domain in matching_domains:
            print(domain)
    else:
        print("Нет подходящих доменов.")
    