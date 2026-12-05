# class A:
#     a=45
# class B(A):
#     b=88
# class C(B):
#     c=98
# obj=C()
# print(obj.a)
# print(obj.b)
# print(obj.c)

class Animal:
    def speak(self):
        print("Animal speaks")
class Dog(Animal):
    def speak(self):
        print ("Dog barks")
dog=Dog()
dog.speak()