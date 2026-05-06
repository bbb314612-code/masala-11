# Masalalar uchun umumiy ma'lumotlar kiritish
n = int(input("n elementlar sonini kiriting (juft/toq masalaga qarab): "))
a = list(range(n))  # 0 dan n-1 gacha bo'lgan test massivi
print(f"Asl massiv: {a}\n")

# --- Array11 ---
k = int(input("K sonini kiriting (Array11 uchun): "))
print("Array11 (K ga karrali indekslar):", end=" ")
for i in range(k, n, k):
    print(a[i], end=" ")
print("\n" + "-"*30)

# --- Array12 ---
print("Array12 (Juft indekslar: 0, 2, 4...):", end=" ")
for i in range(0, n, 2):
    print(a[i], end=" ")
print("\n" + "-"*30)

# --- Array13 ---
print("Array13 (Toq indekslar kamayishda: n-1, n-3...):", end=" ")
# Agar n-1 juft bo'lsa, range(n-2, 0, -2) bo'ladi, 
# lekin shartda A[n-1] dan boshlansin deyilgan
for i in range(n-1, 0, -2):
    print(a[i], end=" ")
print("\n" + "-"*30)

# --- Array14 ---
print("Array14 (Avval juft, keyin toq indekslar):")
print("Juftlar:", end=" ")
for i in range(0, n, 2):
    print(a[i], end=" ")
print("\nToqlar: ", end=" ")
for i in range(1, n, 2):
    print(a[i], end=" ")
print("\n" + "-"*30)

# --- Array15 ---
print("Array15 (Toq o'sishda, keyin juft kamayishda):")
print("Natija: ", end=" ")
# Toqlar o'sish tartibida
for i in range(1, n, 2):
    print(a[i], end=" ")
# Juftlar kamayish tartibida
start_juft = n - 1 if (n - 1) % 2 == 0 else n - 2
for i in range(start_juft, -1, -2):
    print(a[i], end=" ")
print("\n" + "-"*30)