from tools.system_tools import cpu_usage, memory_usage, disk_usage

print("CPU:", cpu_usage(), "%")
print("Memory:", memory_usage(), "%")
print("Disk:", disk_usage(), "%")