# 1
def kassa_hisobla(narx, tolov):
    if narx < 0 or tolov < 0:
        print("Xato: Narx yoki to‘lov manfiy bo‘lishi mumkin emas")
    elif tolov >= narx:
        change = tolov - narx
        print(f"Qaytim: {change}")
    else:
        print(f"Yetishmayotgan summa: {narx - tolov}")

kassa_hisobla(150.5, 200)


# 2
def bmi_hisobla(boy, vazn):
    if boy <= 0 or vazn <= 0:
        print("Xato: Bo‘y yoki vazn 0 dan kichik yoki teng bo‘lishi mumkin emas")
    else:
        bmi = vazn / (boy * boy)
        bmi_rounded = round(bmi, 2)
        if bmi < 18.5:
            status = "Ozganlik"
        elif bmi < 25:
            status = "Normal"
        elif bmi < 30:
            status = "Ortiqcha vazn"
        else:
            status = "Semizlik"
        print(f"BMI = {bmi_rounded}, {status}")

bmi_hisobla(1.75, 70)


# 3
def fasl_aniqla(oy):
    oy_lower = oy.lower()
    bahor = ["mart", "aprel", "may"]
    yoz = ["iyun", "iyul", "avgust"]
    kuz = ["sentabr", "oktabr", "noyabr"]
    qish = ["dekabr", "yanvar", "fevral"]

    if oy_lower in bahor:
        print("Bahor")
    elif oy_lower in yoz:
        print("Yoz")
    elif oy_lower in kuz:
        print("Kuz")
    elif oy_lower in qish:
        print("Qish")
    else:
        print("Xato: Noto‘g‘ri oy nomi")

oy_input = input("Oy: ")
fasl_aniqla(oy_input)


# 4
def parol_tekshir(parol):
    xato = False
    if len(parol) < 8:
        print("Parol uzunligi 8 belgidan kam")
        xato = True
    if not any(char.isdigit() for char in parol):
        print("Parolda raqam bo‘lishi kerak")
        xato = True
    if not xato:
        print("Parol qabul qilindi")

parol_tekshir("salom123")
parol_tekshir("salom")


# 5
def transport_narxi(masofa, transport_turi):
    transport_turi_lower = transport_turi.lower()
    if masofa < 0:
        print("Masofa manfiy bo‘lishi mumkin emas")
        return
    if transport_turi_lower == "taksi":
        narx = 5000 + 2000 * masofa
    elif transport_turi_lower == "avtobus":
        narx = 3000 * masofa
    elif transport_turi_lower == "poezd":
        narx = 10000 + 1500 * masofa
    else:
        print("Xato: Noto‘g‘ri transport turi")
        return
    print(f"Narx: {narx} so‘m")

# Foydalanuvchidan input
masofa_input = float(input("Masofa (km): "))
transport_input = input("Transport: ")
transport_narxi(masofa_input, transport_input)
