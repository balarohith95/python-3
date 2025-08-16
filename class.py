# # class person:
# #     name="rohith"
# #     age=22
# #     gender="male"


# # obj1=person()
# # obj2=person()
# # print(obj1)
# # print(obj2) 
# # print(obj1.name)
# # print(obj2.name)

# # obj1.name="rohith reddy"
# # print(obj2.name)
# # print(obj1.name)
# # print(person().name)

# # class person:
# #     def __init__(self,name,gender,age):
# #         self.name=name
# #         self.gender=gender
# #         self.age=age

# # obj_rohith=person("rohith","male",22)
# # obj_arun=person("arun","male",22)

# # print(obj_rohith.age)
# # print(obj_arun.gender)





# # class app:
# #     def __init__(app,name,category,logo_colour):
# #         app.name=name
# #         app.category=category
# #         app.logo_colour=logo_colour
    
# #     def purpose(self):
# #         print("social media purpose")

# # instgram=app("instagram","social media","red")
# # instgram.purpose()
# # youtube=app("youtube","entertainment","red")
# # swiggy=app("swiggy","food delivery","orange")



# # print(instgram.name,instgram.purpose,instgram.logo_colour)
# # print(youtube.name,youtube.purpose,youtube.logo_colour)
# # print(swiggy.name,swiggy.purpose,swiggy.logo_colour)




# class app:
#     def __init__(app,name,category,logo_colour):
#         app.name=name
#         app.category=category
#         app.logo_colour=logo_colour
    
#     def purpose(self,app_name,purpose):
#         print(f"{app_name} is used for {purpose}")

# instgram=app("instagram","social media","red")
# youtube=app("youtube","entertainment","red")
# swiggy=app("swiggy","food delivery","orange")



# instgram.purpose(instgram.name,instgram.category)
# youtube.purpose(youtube.name,youtube.category)
# swiggy.purpose(swiggy.name,swiggy.category)





# class BankAccount:
#     def __init__(account,name,email,ph,balance):
#         account.name=name
#         account.email=email
#         account.ph=ph
#         account.balance=balance
#     def deposit(account,d_amount):
#         account.balance+=d_amount
#     def withdrawl(account,w_amount):
#         account.balance-=w_amount
#     def checkBalance(account):
#         print(account.balance)
# rohith_account=BankAccount("rohith","rohith896@gmail.com",9550965290,2900)
# rohith_account.checkBalance()
# rohith_account.deposit(5000)


# class Parent:
#     def Pmethod(self):
#         print("I am a method from parent")
#     def Pmethod1(self):
#         print("I am a second method from parent")
    
# class Child(Parent):
#     def Cmethod(self):
#         print("i am a method from child")
#         super().Pmethod1() #calling method from super class using super()

# obj1=Child()
# obj1.Cmethod()
# obj1.Pmethod()
# obj1.Pmethod1()


# class user:
#     def __init__(self,name,email):
#         self.name=name
#         self.email=email
# class student(user):
#     def __init__(self, name, email,enrolledCourses):
#         super().__init__(name, email)
#         self.enrolledCourses=enrolledCourses
#     def getcourses(self):
#         print(f"{self.name} is learning {self.enrolledCourses}")
    
# class instrutcor(user):
#     def __init__(self, name, email,training):
#         super().__init__(name, email)
#         self.training=training
#     def getcourses(self):
#         print(f"{self.name} is teaching {self.training}")

# studentobj=student("rohtih","rohtih896@gmail.com",["html","css","python","js"])
# studentobj.getcourses()
# instrutcorobj=instrutcor("harish","harish@gmail.com",["frontend","backend"])
# instrutcorobj.getcourses()



class user:
    def __init__(self,name,email):
        self.name=name
        self.email=email
class student(user):
    def __init__(self, name, email,enrolledCourses):
        super().__init__(name, email)
        self.enrolledCourses=enrolledCourses
    def getcourses(self):
        print(f"{self.name} is learning {self.enrolledCourses}")
    def removecourses(self,course):
        self.enrolledCourses.remove(course)
        self.getcourses()
    def addcourses(self,course):
        self.enrolledCourses.append(course)
        self.getcourses()
    
class instrutcor(user):
    def __init__(self, name, email,training):
        super().__init__(name, email)
        self.training=training
    def getcourses(self):
        print(f"{self.name} is teaching {self.training}")

studentobj=student("rohtih","rohtih896@gmail.com",["html","css","python","js"])
# studentobj.getcourses()
# instrutcorobj=instrutcor("harish","harish@gmail.com",["frontend","backend"])
# instrutcorobj.getcourses()
studentobj.removecourses("html")
studentobj.addcourses("django")









