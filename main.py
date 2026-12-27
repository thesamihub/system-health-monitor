import logging
from monitor import SystemMonitor

logging.basicConfig(
    filename="logs/monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",)

   
monitor = SystemMonitor()
monitor.run_checks()