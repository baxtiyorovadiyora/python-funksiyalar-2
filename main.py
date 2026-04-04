# for i in range(12):
#     print(i)
# car = ["Gentra","Coblt","Malibu","Treker","Matiz","Damas","BYD","BMW","Mercides","Tico","Nexia"]
# n=0
# for car in car:
#     n=n+1
#     print(f"{n}-car \"{car.title()}")


                              # Def funksiyasi
# def salom_ber(ism):
#     """Salom beruvchi Funksiyasi  Ziyoda va maftuna uchun"""
#     print(f"Assalomu alaykum, {ism}")

# # Funksiya chaqirilsihi 1-marta
# salom_ber("Diyora")

# # funksiya chaqirilsihi 2-marta
# salom_ber("Maftuna")

# print(salom_ber.__doc__)



 # DOCSTRING

# def salom_ber(ism):
#     """Foydalanuvchi ismini qabul qilip, unga salom beruvchi funksiya"""
#     print(f"Assalomu alaykum,hurmatli {ism .title()}")

# salom_ber("Diyora")
# salom_ber("Maftuna")

 # # Togri tartipda uzatish

# def toliq_ism_yasa(ism,familiya):
#     """Foydalanuvchi ismi va familiyasini jamlab chiqaruvchi funksiya."""
#     print(f"Foydalanuvchi ismi: {ism.title()} {familiya.title()}")
  
  
# toliq_ism_yasa("Diyora","Baxtiyorova")        

# def yosh_hisobla(ism,tugilgan_yil):
#     """Foydalanuvchi yoshini hisoblaydigan funksiya"""
#     print(f"{ism.title()} {2011-tugilgan_yil} yoshda")


# yosh_hisobla("Diyora",1997)

# Kalit sozlar bln uzatish

# def yosh_hisobla(tugilgan_yil, joriy_yil=2026):
#     """Foydalanuvchi tug'ilgan yildan uning yoshini hisoblaydi"""
#     yosh = joriy_yil - tugilgan_yil
#     print(f"Siz {yosh} yoshdasiz")


# yosh_hisobla(1997, joriy_yil=2026)
# yosh_hisobla(1993)



# Standart qiymat

# def yosh_hisobla(tugilgan_yil, joriy_yil=2026):
#     """Foydalanuvchi tug'ilgan yildan uning yoshini hisoblaydi"""
#     print(f"Siz {joriy_yil - tugilgan_yil} yoshdasiz")
#     yosh_hisobla(1995,2020)
     
# fgunksiya murojat qilishda xatolik

# 1
# def yosh_hisobla(tugilgan_yil, joriy_yil=2020):
#     """Foydalanuvchi tug'ilgan yilidan uning yoshini hisoblaydi"""
#     print(f"Siz {joriy_yil-tugilgan_yil} yoshdasiz")
    
# tyil = input("Tug'ilgan yilingizni kiriting: ")
# yosh_hisobla(tyil)

# 2
# def yosh_hisobla(tugilgan_yil, joriy_yil):
#     """Foydalanuvchi tug'ilgan yilidan uning yoshini hisoblaydi"""
#     print(f"Siz {joriy_yil-tugilgan_yil} yoshdasiz")

# yosh_hisobla(1993)

# 3

# def salom_ber():
    # """Salom beruvchi funksiya"""
    # print("Assalomu alaykum!")

# salom_ber('Diyora')

