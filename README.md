# Stop Lively Wallpaper

A Python script that automatically terminates **Lively Wallpaper** when your system runs low on RAM.

## How It Works
The script continuously monitors your system's memory usage. Once RAM usage exceeds a critical threshold (set to **90%** by default), the program automatically closes Lively Wallpaper to free up resources.

## Customization
You can easily customize the script by editing the source code:
* **Change the RAM threshold:** Adjust the memory percentage limit (default is `90%`) to fit your needs.
* **Add other programs:** You can specify additional applications to close when RAM gets full. Simply add the exact process name as it appears in the **Windows Task Manager** (e.g., `chrome.exe`, `discord.exe`).

## Installation & Usage

1. Make sure you have **Python 3** installed on your system.
2. Install the required `psutil` library via terminal or command prompt:
   ```bash
   pip install psutil
   ```
3. Run the script:
   ```bash
   python stop_lively.py
   ```



# Stop Lively Wallpaper

Скрипт на языке Python, который автоматически закрывает приложение **Lively Wallpaper**, когда в системе начинает заканчиваться оперативная память.

## Как это работает
Программа постоянно отслеживает уровень загрузки оперативной памяти. Как только заполненность ОЗУ превышает критическое значение (по умолчанию установлено **90%**), скрипт автоматически завершает работу Lively Wallpaper, чтобы освободить ресурсы системы.

## Настройка и возможности
Вы можете легко адаптировать скрипт под свои задачи, изменив параметры прямо в коде:
* **Изменение порога ОЗУ:** вы можете задать свой критический процент заполнения памяти вместо стандартных `90%`.
* **Добавление других программ:** в список закрываемых приложений можно добавить любые другие программы. Для этого достаточно указать точное имя процесса так, как оно отображается в **Диспетчере задач Windows** (например, `chrome.exe`, `discord.exe`).

## Установка и запуск

1. Убедитесь, что на вашем компьютере установлен **Python 3**.
2. Установите необходимую библиотеку `psutil` через терминал или командную строку:
   ```bash
   pip install psutil
   ```
3. Запустите скрипт:
   ```bash
   python stop_lively.py
   ```
