import psutil
import time

def monitor_system():
    print("System Monitoring Started...\n")
    while True:
        cpu = psutil.cpu_percent(2)
        memory = psutil.virtual_memory().percent
        print(f"CPU Usage: {cpu}% | Memory Usage: {memory}%")
        if cpu > 80 or memory > 80:
            print("⚠ High resource usage detected!")
        time.sleep(5)

if __name__ == "__main__":
    monitor_system()