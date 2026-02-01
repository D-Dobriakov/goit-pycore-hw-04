from pathlib import Path

def total_salary(path: str) -> tuple:
    """
    Аналізує файл із зарплатами співробітників і повертає загальну та середню зарплату.
    """
    total = 0
    count = 0

    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                try:
                    name, salary =line.strip().split(',')
                    total += int(salary)
                    count += 1
                
                except ValueError:
                    print(f"Помилка у рядку: {line.strip()}. Пропускаємо цей рядок.")
                    continue
        
        if count > 0: 
            avarage = int(total / count)
        else:
            avarage = 0

        return total, avarage
    
    except FileNotFoundError:
        print(f"Файл за шляхом {path} не знайдено.")
        return 0, 0
    
    except Exception as e:
        print(f"Виникла помилка: {e}")
        return 0, 0

if __name__ == "__main__":

    test_file = "salary_test.txt"
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write("Alex Korp,3000\nNikita Borisenko,2000\nSitarama Raju,1000")
    
    total, average = total_salary(test_file)

    print(f"Загальна сумма заробітної плата: {total}, Середня сумма заробітної плата: {average}")