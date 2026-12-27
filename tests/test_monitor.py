from monitor import SystemMonitor

def test_check_cpu():
    monitor = SystemMonitor()

    cpu = monitor.check_cpu()

    assert isinstance(cpu,(int,float))
    assert 0 <= cpu <= 100

def test_check_memory():
    monitor = SystemMonitor()

    memory = monitor.check_memory()

    assert isinstance(memory, (int, float))
    assert 0 <= memory <= 100

def test_check_disk():
    monitor = SystemMonitor()

    disk = monitor.check_disk()

    assert isinstance(disk, (int, float))
    assert 0 <= disk <= 100

def test_check_network():
    monitor = SystemMonitor()

    download, upload = monitor.check_network()

    assert isinstance(download, (int, float))
    assert isinstance(upload, (int, float))
    assert download >= 0
    assert upload >= 0

def test_gen_report():
    monitor = SystemMonitor()

    monitor.gen_report(50, 60, 70, 10.5, 5.5)

    with open("reports/health_report.txt", "r") as file:
        content = file.read()

    assert "Generated At:" in content
    assert "CPU Usage: 50%" in content
    assert "Memory Usage: 60%" in content
    assert "Disk Usage: 70%" in content
    assert "Download Speed: 10.50 KB/s" in content
    assert "Upload Speed: 5.50 KB/s" in content