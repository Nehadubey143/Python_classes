# Polymorphism:-


# # Polymorphism is a greek word => POLY & MORPH , 

# # Poly => Many 
# # Morph => Forms

# # Polymorphism => Many Forms 

# # => There are 2 types of Polymorphism 
# # a. Method Overriding / Runtime Polymorphism
# # b. Method Overloading / Compile time Polymorphism

# # NOte: Python does not support Method Overloading 

# # a. Method Overriding / Runtime Polymorphism
# # => it can be achieved by Method Overriding.
# ____________________________________________ 

# # Example :-

# # class Dog():
# #                     def sound(self):
# #                         print("Dog Voice")

# # class Cat():
# #                     def sound(self):
# #                         print("Cat Voice")

# # dog_obj = Dog()
# # dog_obj.sound()

# # ------------------------------------------------------ 


# # class Neha():
# #                     def Ankit_info(self):
# #                         print("He is my Bro")

# # class Vivek():
# #                     def Ankit_info(self):
# #                         print("He is my frnd")

# # Neha_obj = Neha()
# # Neha_obj.Ankit_info()

# # Vivek_obj = Vivek()
# # Vivek_obj.Ankit_info()

# # Note : Function or Method both are same thing.
# _____________________________________

# Abstraction:-

# # => it is used for security purpose.

# Abstract class :-
# => it is necessary to exist at least one abstract method in the Abstract class.

# Abstract Method :-
# => it has no definition , the definition of abstract method is defined in another class.

# ## pass => Do nothing

# # Example :- 

# from abc import ABC, abstractmethod

# class Ankit_bank_info():

#                     @abstractmethod
#                     def payment_method(self):
#                                         pass

# class Ankit_pay_functionality(Ankit_bank_info):

#                     def payment_method(self):
#                         print("He is using Paytm")

# Ankit_obj = Ankit_pay_functionality()
# Ankit_obj.payment_method()
