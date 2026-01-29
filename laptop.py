class Kitob:
    def init(self, sarlavha, muallifi, yili):
        self.sarlavha = sarlavha
        self.muallifi = muallifi
        self.yili = yili

    def malumot(self):
        return f" {self.sarlavha}:({self.muallifi}) - {self.yili} "



# Kitob1 = Kitob("Xitob", "Aiman Artum", 2023)
# print(Kitob1.malumot())

# 2. kitob ustida amal bajarish uchun class yaratib olamiz unda
#    kitob qo'shish, barcha kitoblarni ko'rish, kitob qidirsh, 
#    kitob o'chirish funksiyalari bo'lishi kerak

class Kutubxona:
    def init(self):
        self.kitoblar = [] # kitob javoni

    def kitob_qoshish(self, kitob):
        self.kitoblar.append(kitob)
        # print( f"{kitob.sarlavha()} qo'shildi")

    def hamma_kitoblar(self):
        if not self.kitoblar: # not self.books
            print("kutubxona bo'sh")
        else:
            for b in self.kitoblar:
                print(b.malumot()) # sarlavha, muallif, yili

    def kitob_qidirish(self, sarlavha):
        for b in self.kitoblar:
            if b.sarlavha.lower() == sarlavha.lower():
                return b
            return None
            

    # def kitob_olib_tashlash(self,kitob):
    #     self.kitoblar.remove(kitob)

    

# 4. terminalda ishlash uchun funksiya yaratib olamiz:

def asosiy():
    lib = Kutubxona()

    while True:
        print("dastur ishga tushdi")
        print("1. kitob qo'shish")
        print("2. hamma kitoblarni ko'rish")
        print("3. kitob qidirish")
        print("4. kitob o'chirish")
        print("5. chiqish")

        tanlov = input("tanlash (1-5)")

        if tanlov == "1":
            print("Yangi kitob qo'shishingiz mumkin")
            sarlavha = input("kitob nomi: ")
            muallifi = input("kitob muallifi: ")
            yili = input("kitob chiqarilgan yili: ")
            lib.kitob_qoshish(Kitob(sarlavha, muallifi, yili))

        elif tanlov == "2":
            print("Kutubxonadagi barcha kitoblar")
            lib.hamma_kitoblar()

        elif tanlov == "3":
            sarlavha = input("qaysi kitob")
            kitob = lib.self.kitoblar(sarlavha)
            if kitob:
                print(sarlavha, "topildi")
            else:
                print(sarlavha, "topilmadi")
            lib.kitob_qidirish()

        elif tanlov == "5":
            print("dastur tugadi")
            break

        else:
            print("ish yakunlandi")

if name == 'main':
    asosiy()


# RAM 
# Qattiq disk - hdd or ssd - bit, bayt, kb, mb, gb, tb


# 1 kitob qo'shish
# 2 barcha kitoblar;
# 3 kidob qidirish
# 4 kitob o'chirish
# 5 dasturdan chiqish