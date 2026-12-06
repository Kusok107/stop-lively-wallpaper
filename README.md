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
2. Clone the repository or download the source code:
   ```bash
   git clone https://github.com
   cd stop-lively-wallpaper
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the script:
   ```bash
   python stop_lively.py
   ```
