import random
import time

class VirtualPet:
    def __init__(self, name):
        self.name = name
        self.hunger = 50  # 0 = kenyang, 100 = sangat lapar
        self.happiness = 50 # 0 = sedih, 100 = sangat senang
        self.health = 100   # 0 = sakit/lemah, 100 = sehat
        self.is_alive = True # Status hidup/mati pet

    def _normalize_stats(self):
        # Memastikan semua statistik berada dalam rentang 0-100
        self.hunger = max(0, min(100, self.hunger))
        self.happiness = max(0, min(100, self.happiness))
        self.health = max(0, min(100, self.health))
        
        # Cek kondisi mati
        if self.health <= 0 or (self.hunger >= 100 and self.happiness <= 0):
            self.is_alive = False

    def show_status(self):
        self._normalize_stats() # Pastikan status normal sebelum ditampilkan
        print(f"\n--- Status {self.name} ---")
        print(f"Lapar    : {self.hunger}/100 {'(Sangat Lapar!)' if self.hunger >= 80 else ''}")
        print(f"Senang   : {self.happiness}/100 {'(Sedih sekali!)' if self.happiness <= 20 else ''}")
        print(f"Sehat    : {self.health}/100 {'(Sakit!)' if self.health <= 30 else ''}")
        print("------------------------")
        time.sleep(1) 

    def feed(self):
        print(f"\nAnda memberi makan {self.name}...")
        time.sleep(1)
        self.hunger -= 25 # Kurangi lapar cukup banyak
        self.happiness += 10 # Tambah senang
        self.health += 5 # Sedikit tambah kesehatan
        self._normalize_stats()
        print(f"{self.name} makan dengan lahap dan terlihat lebih kenyang dan senang!")
        time.sleep(1.5)

    def play_game(self):
        print(f"\nAnda mengajak {self.name} bermain!")
        time.sleep(1)
        print("--- Mini Game: Tebak Angka (1-3) ---")
        secret_number = random.randint(1, 3)
        attempts = 0
        max_attempts = 2
        game_won = False

        while attempts < max_attempts:
            try:
                guess_str = input(f"Tebak angka antara 1 dan 3 (Percobaan {attempts+1}/{max_attempts}): ").strip()
                if not guess_str.isdigit():
                    print("Input tidak valid. Masukkan angka.")
                    continue
                    
                guess = int(guess_str)

                if 1 <= guess <= 3:
                    if guess == secret_number:
                        print(f"Benar! Anda hebat dan {self.name} sangat senang!")
                        self.happiness += 25 # Banyak tambah senang
                        game_won = True
                        break
                    else:
                        print("Salah! Coba lagi.")
                        self.happiness -= 5 # Sedikit kurangi senang jika salah
                        attempts += 1
                else:
                    print("Angka di luar rentang. Masukkan angka 1, 2, atau 3.")
            except ValueError:
                # Seharusnya sudah ditangani `isdigit()`, tapi jaga-jaga
                print("Terjadi kesalahan input. Masukkan angka.")
            time.sleep(0.8)

        if not game_won:
            print(f"Anda kehabisan percobaan. Angka rahasianya adalah {secret_number}.")
            self.happiness -= 15 # Kurangi senang jika kalah lebih banyak

        # Bermain membuat pet lapar dan sedikit lelah
        self.hunger += 20
        self.health -= 10
        self._normalize_stats()
        print(f"Setelah bermain, {self.name} merasa...")
        self.show_status()
        time.sleep(2)

def main():
    print("=== Selamat Datang di Virtual Pet Console ===")
    print("Pelihara hewan virtual Anda dengan memberinya makan dan bermain!")
    
    pet_name = ""
    while not pet_name:
        pet_name = input("Beri nama hewan peliharaan Anda: ").strip()
        if not pet_name:
            print("Nama tidak boleh kosong. Silakan masukkan nama.")
        time.sleep(0.5)

    pet = VirtualPet(pet_name)
    print(f"\nHore! Selamat datang {pet.name}!")
    pet.show_status()

    while pet.is_alive: # Loop utama game berjalan selama pet masih hidup
        print("\n--- Menu Interaksi ---")
        print("1. Lihat Status")
        print("2. Beri Makan")
        print("3. Ajak Bermain")
        print("4. Keluar")

        choice = input("Pilih tindakan (1-4): ").strip()

        if choice == '1':
            pet.show_status()
        elif choice == '2':
            pet.feed()
        elif choice == '3':
            pet.play_game()
        elif choice == '4':
            print(f"\nSampai jumpa lagi, {pet.name}! Terima kasih sudah bermain.")
            time.sleep(1)
            break # Keluar dari loop game
        else:
            print("Pilihan tidak valid. Silakan pilih 1, 2, 3, atau 4.")
        
        # Update Otomatis Status Pet (Simulasi Waktu Berlalu)
        # Pet akan menjadi lebih lapar, kurang senang, dan berpotensi sakit jika diabaikan
        pet.hunger = min(100, pet.hunger + random.randint(3, 7))
        pet.happiness = max(0, pet.happiness - random.randint(2, 5))
        
        if pet.hunger >= 90 or pet.happiness <= 10: # Kondisi untuk menurunkan kesehatan secara drastis
            pet.health = max(0, pet.health - random.randint(5, 15))
            print(f"Oh tidak! {pet.name} terlihat sangat tidak sehat!")
        elif pet.hunger >= 70 or pet.happiness <= 30: # Kondisi untuk menurunkan kesehatan ringan
            pet.health = max(0, pet.health - random.randint(1, 3))
        
        pet._normalize_stats() # Cek dan normalisasi status setelah update otomatis
        
        if not pet.is_alive:
            print(f"\nOh tidak! {pet.name} telah meninggal dunia karena diabaikan.")
            print("Game Over.")
            break # Keluar dari loop jika pet mati

        time.sleep(1) # Jeda antar giliran di menu utama

    print("\n-------------------------")
    print("Terima kasih telah bermain Virtual Pet Console!")
    print("-------------------------")

if __name__ == "__main__":
    main()


