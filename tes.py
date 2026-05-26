tasks = ["apapapapapaap", "ipipipipip"]

def display_menu():
    print("\nMenu TodoList:")
    print("1. Lihat seluruh tugas")
    print("2. Tambah tugas")
    print("3. Hapus tugas")
    print("4. Keluar")


def show_tasks():
    print("\nDaftar tugas:")
    if not tasks:
        print("Tidak ada tugas saat ini.")
        return

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def add_task():
    new_task = input("Masukkan tugas baru: ").strip()
    if not new_task:
        print("Tugas tidak boleh kosong.")
        return

    tasks.append(new_task)
    print(f"Tugas '{new_task}' berhasil ditambahkan.")


def delete_task():
    if not tasks:
        print("Tidak ada tugas untuk dihapus.")
        return

    show_tasks()
    try:
        number = int(input("Masukkan nomor tugas yang ingin dihapus: "))
    except ValueError:
        print("Masukkan angka yang valid.")
        return

    if number < 1 or number > len(tasks):
        print("Nomor tugas tidak valid.")
        return

    removed = tasks.pop(number - 1)
    print(f"Tugas '{removed}' berhasil dihapus.")


def main():
    while True:
        display_menu()
        try:
            pilihan = input("Pilih menu (1-4): ").strip()
        except EOFError:
            print("\nInput tidak tersedia. Keluar dari program.")
            break

        if pilihan == "1":
            show_tasks()
        elif pilihan == "2":
            add_task()
        elif pilihan == "3":
            delete_task()
        elif pilihan == "4":
            print("Keluar dari program. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak tersedia. Silakan pilih lagi.")


if __name__ == "__main__":
    main()
 