import psutil
from datetime import datetime

def get_metrics():

    cpu = psutil.cpu_percent(interval=0.2)
    ram = psutil.virtual_memory().percent

    return {
        "cpu": cpu,
        "ram": ram,
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }