import threading
import time
from datetime import datetime

def scan_plat_nomor(plat):
    print(f"[Tugas 1 - Kamera] Memindai dan memproses plat nomor {plat}...")
    time.sleep(2) 
    print(f"[Tugas 1 - Kamera] Selesai : plat nomor {plat} berhasil dikenali.")


def cek_database_member(plat):
    print(f"[Tugas 2 - Database] Mengecek status kendaraan {plat} di server pusat...")
    time.sleep(3)
    print(f"[Tugas 2 - Database] Selesai : kendaraan {plat} berstatus Berlangganan.")

def cetak_karcis():
    print("[Tugas 3 - Printer] Menyiapkan dan mencetak karcis masuk...")
    time.sleep(1) 
    print("[Tugas 3 - Printer] Selesai : karcis berhasil dicetak!")


def buka_palang_pintu():
    print("[Tugas 4 - Hardware] Mengirim sinyal motor untuk membuka palang pintu...")
    time.sleep(2) 
    print("[Tugas 4 - Hardware] Selesai : palang pintu terbuka penuh, silakan masuk.")


def catat_waktu_masuk_keluar():
    print("[Tugas 5 - Sistem Waktu] Sinkronisasi server untuk mencatat waktu parkir...")
    time.sleep(1) 
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[Tugas 5 - Sistem Waktu] Selesai : waktu masuk tercatat pada [{waktu_sekarang}]. Status waktu keluar: [PENDING].")

def main():
    nomor_kendaraan = "D 6686 VDV" 
    print("=== Sistem E-Parking Gate Kampus Itenas (NRP: 019) ===\n")
    print(f"Kendaraan {nomor_kendaraan} tiba di gerbang masuk. Memulai proses paralel...\n")
    
    t_kamera = threading.Thread(target=scan_plat_nomor, args=(nomor_kendaraan,))
    t_database = threading.Thread(target=cek_database_member, args=(nomor_kendaraan,))
    t_printer = threading.Thread(target=cetak_karcis)
    t_palang = threading.Thread(target=buka_palang_pintu)
    t_waktu = threading.Thread(target=catat_waktu_masuk_keluar)

    t_kamera.start()
    t_database.start()
    t_printer.start()
    t_palang.start()
    t_waktu.start()
   
    t_kamera.join()
    t_database.join()
    t_printer.join()
    t_palang.join()
    t_waktu.join()
    print("\n=== Proses E-Parking Selesai. Selamat Belajar di Itenas! ===")

if __name__ == '__main__':
    main()