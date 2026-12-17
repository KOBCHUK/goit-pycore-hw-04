def calculate_salary_stats(file_path):
    total = 0.0
    count = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                _, salary_str = line.split(",")
                total += float(salary_str)
                count += 1
    except FileNotFoundError:
        print(f"Помилка: файл '{file_path}' не знайдено.")
        return (0, 0)
    except UnicodeDecodeError:
        print(f"Помилка: не вдалося прочитати файл '{file_path}' у кодуванні UTF-8.")
        return (0, 0)
    except ValueError:
        print(f"Помилка: некоректний формат даних у файлі '{file_path}'.")
        return (0, 0)

    if count == 0:
        return (0, 0)

    average = total / count
    return (total, average)


if __name__ == "__main__":
    # Перевірка на валідному файлі
    total, average = calculate_salary_stats("salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")

    # Перевірка на неіснуючому файлі
    total_err, avg_err = calculate_salary_stats("non_existent.txt")
    print(f"Неіснуючий файл -> total: {total_err}, average: {avg_err}")