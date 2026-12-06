import psutil
import time

def stop_lively_wallpaper():
    # Ищем процесс Lively Wallpaper
    for proc in psutil.process_iter(['pid', 'name']):
        if proc.info['name'] == 'Lively.exe':
            print("Приложение Lively Wallpaper найдено. Прерываю процесс...")
            proc.terminate()  # Прерываем процесс
            time.sleep(1)  # Даем процессу время завершиться
            print("процесы успешно прерваны")
            break
    else:
        print("Приложение Lively Wallpaper не найдено.")

def get_memory_usage():
    # Получаем информацию о памяти
    memory_info = psutil.virtual_memory()
    return memory_info.percent

def main():
    while True:
        memory_usage = get_memory_usage()
        if memory_usage > 90:
            stop_lively_wallpaper()

        # Проверяем уровень заполнения оперативной памяти каждые 10 секунд
        time.sleep(10)

if __name__ == "__main__":
    main()