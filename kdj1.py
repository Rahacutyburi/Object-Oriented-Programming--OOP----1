class peizon:
    species ="bird"
    def __init__(self,name,age):
        self.name = name
        self.age = age
banarzie = peizon("banarzie", 10)
mipi= peizon("mipi",15)
print("Banarzie is a {}".format(banarzie.species))
print("mipi is also a {}".format(mipi.species))
print("{} is {} years old".format(banarzie.name, banarzie.age))
print("{} is {} years old".format(mipi.name, mipi.age))

    