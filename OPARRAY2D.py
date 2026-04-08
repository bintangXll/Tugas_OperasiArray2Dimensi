# Program Operasi Matriks Sederhana

while True:
    print("\n=== MENU ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1" or pilih == "2":
        baris = int(input("Masukkan jumlah baris: "))
        kolom = int(input("Masukkan jumlah kolom: "))

        print("Input Matriks A")
        A = []
        for i in range(baris):
            row = []
            for j in range(kolom):
                row.append(int(input(f"A[{i}][{j}] = ")))
            A.append(row)

        print("Input Matriks B")
        B = []
        for i in range(baris):
            row = []
            for j in range(kolom):
                row.append(int(input(f"B[{i}][{j}] = ")))
            B.append(row)

        hasil = []
        for i in range(baris):
            row = []
            for j in range(kolom):
                if pilih == "1":
                    row.append(A[i][j] + B[i][j])
                else:
                    row.append(A[i][j] - B[i][j])
            hasil.append(row)

        print("Hasil:")
        for r in hasil:
            print(r)

    elif pilih == "3":
        b1 = int(input("Baris A: "))
        k1 = int(input("Kolom A: "))
        b2 = int(input("Baris B: "))
        k2 = int(input("Kolom B: "))

        if k1 != b2:
            print("Tidak bisa dikalikan!")
        else:
            print("Input Matriks A")
            A = []
            for i in range(b1):
                row = []
                for j in range(k1):
                    row.append(int(input(f"A[{i}][{j}] = ")))
                A.append(row)

            print("Input Matriks B")
            B = []
            for i in range(b2):
                row = []
                for j in range(k2):
                    row.append(int(input(f"B[{i}][{j}] = ")))
                B.append(row)

            hasil = []
            for i in range(b1):
                row = []
                for j in range(k2):
                    total = 0
                    for k in range(k1):
                        total += A[i][k] * B[k][j]
                    row.append(total)
                hasil.append(row)

            print("Hasil Perkalian:")
            for r in hasil:
                print(r)

    elif pilih == "4":
        print("Terima kasih 👍")
        break

    else:
        print("Pilihan salah!")