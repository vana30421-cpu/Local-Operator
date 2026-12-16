from __future__ import annotations
import platform, psutil, shutil

def snapshot() -> dict:
    vm = psutil.virtual_memory()
    disk = shutil.disk_usage("/")
    return {
        "os": platform.platform(),
        "cpu": platform.processor() or platform.machine(),
        "cpu_percent": psutil.cpu_percent(interval=0.2),
        "ram_total_gb": round(vm.total / 1024**3, 2),
        "ram_used_gb": round(vm.used / 1024**3, 2),
        "ram_percent": vm.percent,
        "disk_total_gb": round(disk.total / 1024**3, 2),
        "disk_free_gb": round(disk.free / 1024**3, 2),
    }
