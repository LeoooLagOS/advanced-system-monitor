import psutil
import time 
import os

def clear_screen():
    #cross-platform
    os.system('cls' if os.name == 'nt' else 'clear')

def get_metrics():
    #get raw data 
    cpu_percent = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()

    #convert bytes to GB
    mem_used_gb = memory.used / (1024 ** 3)
    mem_total_gb = memory.total / (1024 ** 3)

    return cpu_percent, mem_used_gb, mem_total_gb

if __name__ == "__main__":
    print("Starting Sentinel Core...")
    try:
        while True:
            cpu, mem_used, mem_total = get_metrics()

            clear_screen()
            print("----ADVANCED SYSTEM MONITOR (V0.1)----")
            print(f"CPU Usage: {cpu}%")
            print(f"RAM Usage: {mem_used: .2f} GB / {mem_total:.2f}GB")
            print(f"Memory Pct: {psutil.virtual_memory().percent}%")
            print("======================================")
            print("Press 'Ctrl + C to exit")

            #update every 1 second(handled by interval=1 in cpu_percent)
    except KeyboardInterrupt:
        print("\nStopping...")
