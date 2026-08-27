import getpass
import platform
import socket
import psutil
from datetime import datetime


def get_hostname():
    return socket.gethostname()


def get_username():
    return getpass.getuser()


def get_os_info():
    return {
        "system": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "architecture": platform.machine()
    }


def get_local_ip():
    try:
        hostname = socket.gethostname()
        return socket.gethostbyname(hostname)
    except Exception:
        return "Unavailable"


def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


def get_ram_info():
    memory = psutil.virtual_memory()

    return {
        "total_gb": round(memory.total / (1024 ** 3), 2),
        "used_gb": round(memory.used / (1024 ** 3), 2),
        "usage_percent": memory.percent
    }


def get_boot_time():
    boot_timestamp = psutil.boot_time()

    return datetime.fromtimestamp(
        boot_timestamp
    ).strftime("%Y-%m-%d %H:%M:%S")


def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def collect_system_info():

    data = {}

    try:
        data["hostname"] = get_hostname()
    except Exception:
        data["hostname"] = "Unavailable"

    try:
        data["username"] = get_username()
    except Exception:
        data["username"] = "Unavailable"

    try:
        data["operating_system"] = get_os_info()
    except Exception:
        data["operating_system"] = {}

    try:
        data["local_ip"] = get_local_ip()
    except Exception:
        data["local_ip"] = "Unavailable"

    try:
        data["cpu_usage_percent"] = get_cpu_usage()
    except Exception:
        data["cpu_usage_percent"] = 0

    try:
        data["ram"] = get_ram_info()
    except Exception:
        data["ram"] = {}

    try:
        data["boot_time"] = get_boot_time()
    except Exception:
        data["boot_time"] = "Unavailable"

    data["timestamp"] = get_current_time()

    return data