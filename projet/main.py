# import random
# import time

# class VirtualPet:
#     def __init__(self, name):
#         self.name = name
#         self.hunger = 50
#         self.happiness = 50
#         self.health = 100

#     def status(self):
#         print("\nMengambil status...")
#         time.sleep(1)
#         print(f"\n=== Status {self.name} ===")
#         print(f"Lapar     : {self.hunger}")
#         print(f"Senang    : {self.happiness}")
#         print(f"Sehat     : {self.health}")

#     def eat(self):
#         print("\nSedang memberi makan...")
#         time.sleep(1)
#         self.hunger -= 20
#         self.happiness += 5
#         print(f"{self.name} makan dan terlihat lebih kenyang!")
#         self._normalize()

#     def play(self):
#         print("\nAjak hewan bermain...")
#         time.sleep(1)
#         self._mini_game()
#         self.happiness += 10
#         self.hunger += 10
#         self._normalize()

#     def _mini_game(self):
#         print("\n=== Mini Game: Tebak Angka (1-5) ===")
#         answer = random.randint(1, 5)

#         while True:
#             try:
#                 guess = int(input("Tebak angka: "))
#                 break
#             except ValueError:
#                 print("Masukkan angka!")

#         print("Memeriksa hasil...")
#         time.sleep(1)

#         if guess == answer:
#             print("Benar! Hewanmu sangat senang!")
#             self.happiness += 10
#         else:
#             print(f"Salah! Jawabannya {answer}")

#     def _normalize(self):
#         # mencegah nilai negatif atau >100
#         self.hunger = max(0, min(100, self.hunger))
#         self.happiness = max(0, min(100, self.happiness))
#         self.health = max(0, min(100, self.health))


# # =============================================
# # PROGRAM UTAMA
# # =============================================

# print("=== VIRTUAL PET CONSOLE ===")
# name = input("Beri nama hewan peliharaanmu: ")

# pet = VirtualPet(name)

# while True:
#     print("\n--- MENU ---")
#     print("1. Lihat Status")
#     print("2. Beri Makan")
#     print("3. Ajak Bermain")
#     print("4. Keluar")

#     choice = input("Pilih menu (1-4): ")

#     if choice == "1":
#         pet.status()

#     elif choice == "2":
#         pet.eat()

#     elif choice == "3":
#         pet.play()

#     elif choice == "4":
#         print("\nKeluar dari game...")
#         time.sleep(1)
#         print("Sampai jumpa!")
#         break

#     else:
#         print("Input tidak valid, coba lagi!")


# # Nama hewan peliharaanmu: Koko

# # === Menu ===
# # 1. Lihat Status
# # 2. Beri Makan
# # 3. Main
# # 4. Keluar
# # Pilih: 1

# # === Status Koko ===
# # Lapar     : 50
# # Senang    : 50
# # Sehat     : 100


# # === Menu ===
# # 1. Lihat Status
# # 2. Beri Makan
# # 3. Main
# # 4. Keluar
# # Pilih: 2
# # Koko makan dan terlihat lebih kenyang!


# # === Menu ===
# # 1. Lihat Status
# # 2. Beri Makan
# # 3. Main
# # 4. Keluar
# # Pilih: 3
# # Ajak hewan bermain...

# # Mini Game: Tebak Angka (1-5)
# # Tebak angka: 3
# # Salah! Jawabannya 1
