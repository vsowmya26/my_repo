class Server:
    def __init__(self, name, cpu, memory, disk):
        self.name = name
        self.cpu = cpu
        self.memory = memory
        self.disk = disk

    
  
    @property
    def cpu(self):
        return self._cpu

    @cpu.setter
    def cpu(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Metric must be numeric")
        
        if 0 <= value <= 100:
            self._cpu = value
        else:
            raise ValueError("CPU utilization must be between 0 and 100")


    @property
    def memory(self):
        return self._memory

    @memory.setter
    def memory(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Metric must be numeric")
        
        if 0 <= value <= 100:
            self._memory = value
        else:
            raise ValueError("Memory utilization must be between 0 and 100")

    @property
    def disk(self):
        return self._disk

    @disk.setter
    def disk(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Metric must be numeric")
        
        if 0 <= value <= 100:
            self._disk = value
        else:
            raise ValueError("Disk utilization must be between 0 and 100")

    def check_cpu(self):
        if self.cpu > 90:
            return "CRITICAL"
        elif self.cpu > 80:
            return "WARNING"
        else:
            return "HEALTHY"

    def check_memory(self):
        if self.memory > 95:
            return "CRITICAL"
        elif self.memory > 85:
            return "WARNING"
        else:
            return "HEALTHY"
        
    def check_disk(self):
        if self.disk > 90:
            return "CRITICAL"
        elif self.disk > 80:
            return "WARNING"
        else:
            return "HEALTHY"

    def check_overall_health(self):
        cpu_state = self.check_cpu()
        memory_state = self.check_memory()
        disk_state = self.check_disk()
        if  "CRITICAL" in [cpu_state, memory_state, disk_state]:
            return "CRITICAL"
        elif  "WARNING" in [cpu_state, memory_state, disk_state] :
            return "WARNING"
        else:
            return "HEALTHY"
    

server1 = Server("web-01", 50, 60, 50)
server2 = Server("app-01", 85, 90, 70)
server3 = Server("db-01", 95, 95, 96)
server4 = Server("payment-01", 45, 98, 95)


print(f"Server Name: {server1.name}, CPU-State: {server1.check_cpu()}, Memory-State: {server1.check_memory()}, Disk-State: {server1.check_disk()}, Overall-Health-state of server: {server1.check_overall_health()}")
print(f"Server Name: {server2.name}, CPU-State: {server2.check_cpu()}, Memory-State: {server2.check_memory()}, Disk-State: {server2.check_disk()}, Overall-Health-state of server: {server2.check_overall_health()}")
print(f"Server Name: {server3.name}, CPU-State: {server3.check_cpu()}, Memory-State: {server3.check_memory()}, Disk-State: {server3.check_disk()}, Overall-Health-state of server: {server3.check_overall_health()}")
print(f"Server Name: {server4.name}, CPU-State: {server4.check_cpu()}, Memory-State: {server4.check_memory()}, Disk-State: {server4.check_disk()}, Overall-Health-state of server: {server4.check_overall_health()}")

# class Server:
#     def __init__(self, name, cpu):
#         self.name = name
#         self.cpu = cpu

#     @property
#     def cpu(self):
#         return self._cpu

#     @cpu.setter
#     def cpu(self, value):
#         if 0 <= value <= 100:
#             self._cpu = value
#         else:
#             raise ValueError("CPU utilization must be between 0 and 100")

# server1 = Server("paymenet-01", 75)
# print(server1.name, server1.cpu)

# server1.cpu = 150

# class Server:
#     def __init__(self, cpu):
#         self.__cpu = cpu

# server1 = Server(75)

# print(server1._Server__cpu)