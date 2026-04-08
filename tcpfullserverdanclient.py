import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65437


def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Listening on {HOST}:{PORT}...")

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Connected by {addr}")
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                pesan = data.decode()
                print(f"[SERVER] Diterima: {pesan}")

                if pesan.lower() == 'exit':
                    conn.sendall(b"[SERVER] Koneksi ditutup. Sampai jumpa!")
                    print("[SERVER] Client mengirim 'exit'. Menutup koneksi...")
                    break

                conn.sendall(b"Pesan Diterima dari server!")

        print("[SERVER] Server berhenti.")


def run_client():
    # Tunggu sebentar sampai server siap
    time.sleep(0.5)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(f"[CLIENT] Terhubung ke {HOST}:{PORT}")
        print("[CLIENT] Ketik pesan dan tekan Enter. Ketik 'exit' untuk keluar.\n")

        while True:
            pesan = input("[CLIENT] Kirim pesan: ")

            s.sendall(pesan.encode())
            data = s.recv(1024)
            print(f"[CLIENT] Diterima: {data.decode()}")

            if pesan.lower() == 'exit':
                print("[CLIENT] Keluar dari program.")
                break

    print("[CLIENT] Koneksi ditutup.")


if __name__ == "__main__":
    # Jalankan server di background thread
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    # Jalankan client di main thread
    run_client()