import psutil
import logging
import config
from datetime import datetime

class SystemMonitor:
    def check_cpu(self):
        cpu = psutil.cpu_percent(interval=1)

        print(f"CPU Usage: {cpu}%")

        if cpu > config.CPU_THRESHOLD:
            logging.warning("High CPU usage!")
        else:
            logging.info("CPU Usage is normal.")

        return cpu

    def check_memory(self):
        memory = psutil.virtual_memory().percent

        print(f"Memory Usage: {memory}%")
            
        if memory > config.MEMORY_THRESHOLD:
            logging.warning("High memory usage!")
        else:
            logging.info("Memory Usage is normal.")

        return memory

    def check_disk(self):
        disk = psutil.disk_usage("/").percent

        print(f"disk Usage: {disk}%")

        if disk > config.DISK_THRESHOLD:
            logging.warning("High disk usage!")
        else:
            logging.info("Disk Usage is normal.")

        return disk
    
    def check_network(self):
        import time

        first = psutil.net_io_counters()

        time.sleep(1)

        second = psutil.net_io_counters()

        download_speed = second.bytes_recv - first.bytes_recv
        upload_speed = second.bytes_sent - first.bytes_sent

        download_kb = download_speed / 1024
        upload_kb = upload_speed / 1024

        print(f"Download Speed: {download_kb} KB/s")
        print(f"Upload Speed: {upload_kb} KB/s")

        return download_kb, upload_kb

    def gen_report(self,cpu,memory,disk,download,upload):
        current_time = datetime.now().isoformat(sep=" " , timespec="seconds")
        with open("reports/health_report.txt","w") as file:

            file.write("==========System Health Report============\n")
            file.write(f"Generated At: {current_time}\n")

            file.write(f"CPU Usage: {cpu}%\n")
            file.write(f"Memory Usage: {memory}%\n")
            file.write(f"Disk Usage: {disk}%\n")

            file.write(f"Download Speed: {download:.2f} KB/s\n")
            file.write(f"Upload Speed: {upload:.2f} KB/s\n")
        print("Health Report Generated Successfully!")

    def run_checks(self):
        try:
            print("=======SYSTEM HEALTH========")

            cpu = self.check_cpu()
            memory = self.check_memory()
            disk = self.check_disk()
            download,upload = self.check_network()
            self.gen_report(
                cpu,
                memory,
                disk,
                download,
                upload
            )

        except Exception as e:
            logging.error(f"Monitoring failed: {e}")

        finally:
            print("Monitoring Check Finished.")
 