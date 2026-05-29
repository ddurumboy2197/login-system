class LoginTizimi:
    def __init__(self):
        self.users = {}

    def qosh(self, username, password):
        if username in self.users:
            print("Bunday foydalanuvchi mavjud.")
        else:
            self.users[username] = password
            print("Foydalanuvchi muvaffaqiyatli qo'shildi.")

    def kirish(self, username, password):
        if username in self.users and self.users[username] == password:
            print("Muvaffaqiyatli kirish.")
            return True
        else:
            print("Xatolik: Foydalanuvchi yoki parol noto'g'ri.")
            return False

login_tizimi = LoginTizimi()

while True:
    print("1. Foydalanuvchi qo'shish")
    print("2. Kirish")
    print("3. Chiqish")
    print("4. Tizimni tozalash")
    print("5. Chiqish")
    tanlov = input("Tanlovni tanlang: ")

    if tanlov == "1":
        username = input("Foydalanuvchi nomini kiriting: ")
        password = input("Parolni kiriting: ")
        login_tizimi.qosh(username, password)
    elif tanlov == "2":
        username = input("Foydalanuvchi nomini kiriting: ")
        password = input("Parolni kiriting: ")
        login_tizimi.kirish(username, password)
    elif tanlov == "3":
        break
    elif tanlov == "4":
        login_tizimi.users = {}
    elif tanlov == "5":
        break
    else:
        print("Xatolik: To'g'ri tanlovni tanlang.")
```

Bunda, biz `LoginTizimi` klassini yaratdik, unda `qosh` va `kirish` metodlari mavjud. `qosh` metodida, biz foydalanuvchi nomini va parolini qo'shadi, lekin agar foydalanuvchi nomi mavjud bo'lsa, biz xatolikni e'lon qilamiz. `kirish` metodida, biz foydalanuvchi nomini va parolini tekshiramiz, agar to'g'ri bo'lsa, biz muvaffaqiyatni e'lon qilamiz, aks holda, xatolikni e'lon qilamiz.

Keyin, biz `while` tsikliga tushib, biz foydalanuvchidan tanlovni so'rayamiz. Agar tanlov 1 bo'lsa, biz foydalanuvchi nomini va parolini qo'shamiz. Agar tanlov 2 bo'lsa, biz foydalanuvchi nomini va parolini tekshiramiz. Agar tanlov 3 bo'lsa, biz tsikldan chiqamiz. Agar tanlov 4 bo'lsa, biz tizimni tozalaymiz. Agar tanlov 5 bo'lsa, biz tsikldan chiqamiz. Boshqa tanlovlar uchun, biz xatolikni e'lon qilamiz.
