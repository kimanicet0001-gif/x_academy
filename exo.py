# class animal:
#     def __init__(self,nom):
#         self.nom=nom
# class chat(animal):
#     def __init__(self,nom):
#         super().__init__(nom)
#         print(f"je suis un animal appelé {self.nom}")
# a=chat("chat")


# class personne:
#     def __init__(self,nom,age):
#         self.nom=nom
#         self.age=age

# class prof(personne):
#     def __init__(self,nom,age,matiere):
#         super(). __init__(nom,age)
#         self.matiere=matiere
#         print(f"je m'appelle {self.nom} j'ai {self.age}ans et j'enseigne {self.matiere} ")
# p=prof("kim",21,"programmation")


#protéger les données d’un objet pour éviter les erreurs
# class Cours :
#     def __init__(self, hours):
#         self.__hours = hours  # caché

#     def set_hours(self, h):
#         if h > 0:
#             self.__hours = h
#         else:
#             print("Erreur !")

#     def get_hours(self):
#         return self.__hours
    


from decimal import Decimal
from datetime import datetime
class UserPayment:
    
    currency = [
        "bif","usd","cdf"
    ]
    def __init__(self,date,description):
        self.__amount = None
        self.date = date
        self.description = description

    def validate_payment(self,amount,currency):
        if type(amount) == Decimal:
            self.__amount = amount
            print("payment validated")
        else:
            print("Payment amount must be on decimal type ")

        if amount > 0:
            print("Invalide amount given")

        if not currency in self.currencies:
            print("Invalid currency given")

    @property
    def get_amount(self):
        return f"{self.__amount} {self.currency}"
    
payment = UserPayment(datetime.now().date() , "module fees")
payment.__amount =UserPayment("300")
print(payment.__amount)
# print(vars(payment))


