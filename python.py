class Admin:
    def __init__(self,id,password):
        self.id=id
        self.password=password

class Chief(Admin):
    def __init__(self,id,password,dept):
        super(). __init__(id,password)
        self.dept=dept
        print(f" that is my full informations than chief of department : my id: {self.id} my password: {self.password}; department:{self.dept}")
d1=Chief( 1234600,"AAA1422","EGA")

class Delegate(Chief):
    def __init__(self,id,password,dept,promo,group):
        super(). __init__(id,password,dept)
        self.promo=promo
        self.group=group
        print(f" that is my full informations than delegate: my id: {self.id} my password: {self.password}; department:{self.dept} promotion {self.promo} group: {self.group}")

        def __change__(self,id,password,dept,newid,newpass):
           super(). __init__(id,password,dept)
           self.id=newid
           self.password=newpass

        def __other_info__(self,name,full_name,phone_number,adress):
            self.name=name
            self.full_name=full_name
            self.phone_number=phone_number
            self.adress=adress
d1=Delegate( 1230,"AAA10000","GGT",2024,"A")
