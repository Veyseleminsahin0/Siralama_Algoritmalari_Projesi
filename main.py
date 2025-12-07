import time

def bubble_sort(liste):
    steps = 0
    n = len(liste)
    for i in range(n - 1):
        for j in range(n - i - 1):
            steps += 1
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
                steps += 1
    return steps

def selection_sort(liste):
    steps = 0
    n = len(liste)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            steps += 1
            if liste[j] < liste[min_index]:
                min_index = j
        liste[i], liste[min_index] = liste[min_index], liste[i]
        steps += 1
    return steps

def main():
    dosya_adi = input("Sayi listesinin bulundugu dosya adini girin: ")

    try:
        with open(dosya_adi, "r") as dosya:
            sayilar = [int(x) for x in dosya.read().split()]
    except FileNotFoundError:
        print("Dosya bulunamadi!")
        return

    bubble_list = sayilar.copy()
    selection_list = sayilar.copy()

    start = time.perf_counter()
    bubble_steps = bubble_sort(bubble_list)
    bubble_time = time.perf_counter() - start

    start = time.perf_counter()
    selection_steps = selection_sort(selection_list)
    selection_time = time.perf_counter() - start

    with open("rapor.txt", "w") as rapor:
        rapor.write(f"Toplam Eleman Sayisi: {len(sayilar)}\n\n")

        rapor.write("BUBBLE SORT\n")
        rapor.write(f"Adim Sayisi: {bubble_steps}\n")
        rapor.write(f"Islem Suresi: {bubble_time:.8f} saniye\n\n")

        rapor.write("SELECTION SORT\n")
        rapor.write(f"Adim Sayisi: {selection_steps}\n")
        rapor.write(f"Islem Suresi: {selection_time:.8f} saniye\n\n")

        rapor.write("KARSILASTIRMA\n")
        
        if selection_steps < bubble_steps:
         rapor.write("Selection Sort daha az adim kullanmistir.\n")
        elif selection_steps > bubble_steps:
         rapor.write("Bubble Sort daha az adim kullanmistir.\n")
        else:
         rapor.write("Her iki algoritma da eşit adim kullanmistir.\n")

        if selection_time < bubble_time:
         rapor.write("Selection Sort daha hizlidir.\n")
        elif selection_time > bubble_time:
         rapor.write("Bubble Sort daha hizlidir.\n")
        else:
         rapor.write("Her iki algoritma da eşit sürede calismistir.\n")


    print("Rapor oluşturuldu → rapor.txt")

main()
