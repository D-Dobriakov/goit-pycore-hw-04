from pathlib import Path

def get_cats_info(path: str) -> list:
    """
    Аналізує файл із інформацією про котів і повертає словник з їхніми даними.
    """
    cats_info = []

    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                cleaned_line = line.strip()

                if cleaned_line:
                    try:
                        cat_id, name, age = line.strip().split(',')
                        cat_dict = {
                            'id': cat_id,
                            'name': name,
                            'age': age
                        }
                        cats_info.append(cat_dict)
                    
                    except ValueError:
                        print(f"Помилка у рядку: {line.strip()}. Пропускаємо цей рядок.")
                        continue
        
        return cats_info
    
    except FileNotFoundError:
        print(f"Файл за шляхом {path} не знайдено.")
        return {}
    
    except Exception as e:
        print(f"Виникла помилка: {e}")
        return {}
    
if __name__ == "__main__":
    
    test_file = "cats_test.txt"

    content = (
        "60b90c1c13067a15887e1ae1,Tayson,3\n"
        "60b90c2413067a15887e1ae2,Vika,1\n"
        "60b90c2e13067a15887e1ae3,Barsik,2\n"
        "60b90c3b13067a15887e1ae4,Simon,12\n"
        "60b90c4613067a15887e1ae5,Tessi,5"
    )

    with open(test_file, 'w', encoding='utf-8') as f:
        f.write(content)

    cats = get_cats_info(test_file)

    print("Інформація про котів:")

    for cat in cats:
        print(cat)
    
    