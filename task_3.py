import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)

def visualize_directory_structure(path: Path, indent: str = "") -> None:
    """
    Візуалізує структуру директорії у вигляді дерева.
    """
    try:
        items = sorted(path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))

        for i, item in enumerate(items):
            is_last = i == len(items) - 1
            if is_last == True:
                char = "└── " 
            else:
                char = "├── "

            if item.is_dir():
                print(f"{indent}{char}{Fore.BLUE}{item.name}{Style.RESET_ALL}/")
                new_indent = indent + ("    " if is_last else "│   ")
                visualize_directory_structure(item, new_indent)
            else:
                print(f"{indent}{char}{Fore.GREEN}{item.name}{Style.RESET_ALL}")

    except PermissionError:
        print(Fore.RED + f"Відмовлено у доступі до {path}.") 
   
    except FileNotFoundError:
        print(Fore.RED + f"Директорія за шляхом {path} не знайдена.")
    
    except Exception as e:
        print(Fore.RED + f"Виникла помилка: {e}")
    
       

def main():
    if len(sys.argv) != 2:
        print(Fore.YELLOW + "Використання: python task_3.py <шлях_до_директорії>")
        return

    directory_path = Path(sys.argv[1])

    if not directory_path.is_dir():
        print(Fore.RED + f"Шлях {directory_path} не є директорією.{Style.RESET_ALL}")
        return

    print(Fore.CYAN + f"Структура директорії: {directory_path.absolute()}\n{Style.RESET_ALL}")
    visualize_directory_structure(directory_path)

if __name__ == "__main__":
    main()