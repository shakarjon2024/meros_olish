# 1
class Animal:
    def __init__(self, name):
        self.name = name


    def speak(self):
        print("...")


class Dog(Animal):
    def __init__(self, name, hususiyat):
        super().speak()
        self.hususiyat = hususiyat


    def speak(self):
        super().speak()
        print("vov, vov....")


d = Dog("Bobik", '4 oyoqli')
d.speak()




# 2
class Talaba:
    def __init__(self, ism, familiya, tyil):
        self.ism = ism
        self.familiya = familiya
        self.tyil = tyil


    def info(self):
        print(f"Talaba data lari: {self.ism} {self.familiya} {self.tyil}")


    def fullname(self):
        return f"{self.ism} {self.familiya}"


    def age(self):
        if self.tyil > 1906 and self.tyil <= 2026:
            return 2026  - self.tyil


talaba1  = Talaba("Husan", "Akbarov", 2003)
talaba1.info()


toliq_ism = talaba1.fullname()
print(f"Toliq ism: {toliq_ism}")

yosh = talaba1.age()
print(f"Yoshi: {yosh}")



# 3

class Talaba:
    def __init__(self, ism, familiya, tyil):
        self.ism = ism
        self.familiya = familiya
        self.tyil = tyil


    def info(self):
        print(f"Talaba data lari: {self.ism} {self.familiya} {self.tyil}")


talaba1  = Talaba("Alijon", "VAliyev", 2010)
talaba1.info()

talaba1  = Talaba("Olim", "Oripov", 2007)
talaba1.info()

talaba1  = Talaba("HAsan", "Akbarov", 2010)
talaba1.info()

talaba1  = Talaba("Husan", "Akbarov", 2003)
talaba1.info()



#4

class Talaba:
    def __init__(self, ism, familiya, tyil):
        self.ism = ism
        self.familiya = familiya
        self.tyil = tyil


talaba1 = Talaba('Alijon', 'Valiyev', 2000)

print(f"Talaba1 obj ning ism: {talaba1.ism}")
print(f"Talaba1 obj ning familya: {talaba1.familiya}")
print(f"Talaba1 obj ning tg_yili: {talaba1.tyil}")


print()

talaba1.ism = 'Abdulla'
print(f"Talaba1 obj ning ism: {talaba1.ism}")
print(f"Talaba1 obj ning familiya: {talaba1.familiya}")
print(f"Talaba1 obj ning tg_yil: {talaba1.tyil}")

print()


talaba1.tyil = 2020
print(f"Talaba1 obj ning ism: {talaba1.ism}")
print(f"Talaba1 obj ning familiya: {talaba1.familiya}")
print(f"Talaba1 obj ning tyil: {talaba1.tyil}")




#4
class Talaba:
    def __init__(self, ism, familiya, tyil):
        self.ism = ism
        self.familiya = familiya
        self.tyil = tyil


talaba1 = Talaba('Alijon', "Valiyev", 2000)

print(f'Talaba1 obj ning ism: {talaba1.ism}')
print(f'Talaba1 obj ning familiya: {talaba1.familiya}')
print(f'Talaba1 obj ning tg_yili: {talaba1.tyil}')




#4
class Click:
    def pul_yechish(self, pul):
        print(f"${pul}-Clickdan yechildi.")


class Xazna:
    def pul_yechish(self, pul):
        print(f"${pul}-Xaznadan yechildi.")


hizmatlar = [Click(), Xazna()]

hizmatlar[0].pul_yechish(100)
hizmatlar[1].pul_yechish(100)



















