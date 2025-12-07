# Объем дискеты в Мб
floppy_size_mb = 1.44

# Параметры книги
pages = 100
lines_per_page = 50
chars_per_line = 25
bytes_per_char = 4

# Вычисляем объем одной книги в байтах
chars_per_book = pages * lines_per_page * chars_per_line
book_size_bytes = chars_per_book * bytes_per_char

# Переводим объем дискеты в байты (1 Мб = 1024 Кб, 1 Кб = 1024 байт)
floppy_size_bytes = floppy_size_mb * 1024 * 1024

# Рассчитываем количество книг
num_books = int(floppy_size_bytes // book_size_bytes)

print("Количество книг, помещающихся на дискету:", num_books)
