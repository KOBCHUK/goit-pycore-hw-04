def get_cats_info(path):
    cats = []
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                cat_id, name, age = line.split(',')
                cats.append({
                    'id': cat_id,
                    'name': name,
                    'age': age
                })
    except FileNotFoundError:
        print(f"Помилка: файл '{path}' не знайдено.")
        return []
    except UnicodeDecodeError:
        print(f"Помилка: не вдалося декодувати файл '{path}'. Перевірте кодування файлу.")
        return []
    except ValueError:
        print(f"Помилка: некоректний формат даних у файлі '{path}'. Очікується формат: id,name,age.")
        return []
    
    return cats

if __name__ == "__main__":
    # Перевірка на валідному файлі
    cats_info = get_cats_info("cats_file.txt")
    print(cats_info)

    # Перевірка на неіснуючому файлі
    print("Неіснуючий файл:", get_cats_info("non_existent.txt"))
