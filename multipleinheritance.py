# class parent1:
#     def p1method(self):
#         print("i am parent1")
# class parent2:
#     def p2method(self):
#         print("i am parant2")
# class child(parent2,parent1):
#     def cmethod(self):
#         print("i am child")
#         super().p2method()
#         super().p1method()

# obj1=child()
# obj1.cmethod()


# class SeniorActor:
#     def __init__(self,name,pworth):
#         self.pname=name
#         self.pworth=pworth
#         print(f"{self.pname} is the parent")
#     def passets(self):
#         print(f"{self.pname} assets are {self.pworth} cr")
# class JuniorActor(SeniorActor):
#     def __init__(self, cname, pname,pworth):
#         super().__init__(pname, pworth)
#         self.cname=cname
#         print(f"{self.cname} from son of  {self.pname}")
#     def cassets(self,worth):
#         self.cworth=worth
#         print(f"{self.cname} is having worth of {self.cworth}")
#     def totalworth(self):
#         print(f"total assets of {self.cname} is {self.pworth+self.cworth}")
# ramcharan=JuniorActor("ramcharan","chiranjeevi",100)
# ramcharan.cassets(75)
# ramcharan.totalworth()

 

class Dad:
    def __init__(self,name,age,profession):
        self.name=name
        self.age=age
        self.profession=profession
    def d_assets(self):
        self.d_worth=100
        self.c_brand_value=20
        print(f"{self.name} ({self.profession},age {self.age}) has assets worth{self.d_worth} cr and brand value {self.c_brand_value} cr")
class son(Dad):
    def __init__(self, name, age, profession,sname,sage,sindustry):
        super().__init__(name, age, profession)
        self.sname=sname
        self.sage=sage
        self.sindustry=sindustry
    def sassets(self):
        self.s_worth=50
        self.s_brand_value=35
        print(f"{self.sname} ({self.sindustry}, age {self.sage})has assets worth {self.s_worth} cr and brand value {self.s_brand_value} cr")
    def total_assets(self):
        super().d_assets()
        total=self.d_worth+self.s_worth
        print(f"combined worth of {self.name} and {self.sname} is {total} cr")
class s_son(son):
    def __init__(self, name, age, profession, sname, sage, sindustry, s_name,s_age,s_school):
        super().__init__(name, age, profession, sname, sage, sindustry)
        self.s_name=s_name
        self.s_age=s_age
        self.s_school=s_school
    def s_assets(self):
        self.sworth=20
        self.sbrand_value=5
        print(f"{self.s_name} (age {self.s_age},school:{self.s_school}) has future estimated assets worth {self.sworth}cr and brand value {self.sbrand_value}cr")
    def total_family_assets(self):
        self.s_assets()
        self.d_assets()
        total={self.d_worth+self.s_worth+self.sworth}
        print(f"tatal family worth:{total} cr")

        
sson=s_son(name="chirangeevi",age="68",profession="hero",
           sname="ramcharan",sage=38,sindustry="tollywood",
           s_name="kid",s_age=7,s_school="public school")
sson.s_assets()
sson.total_family_assets()


        










