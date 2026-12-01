from abc import ABC,abstractmethod


class staf(ABC):

    @abstractmethod
    def perfrom_duties(self):
        pass
    @abstractmethod
    def attend_metting(self):
        pass
class zookeeper(staf):
    def perfrom_duties(self):
        print("zookeer task care")
    def attend_metting(self):
        print("zookeeper attends staff metting")
class veterinarian(staf):
    def perfrom_duties(self):
        print("vterinarianr cheacks animal health")
    def attend_metting(self):
        print("veterinarian attends staff metting")

staf1 = zookeeper()
staf2 = veterinarian()

print("zookeeper duties")
staf1.perfrom_duties()
staf1.attend_metting()

print()

print("veterinarian duties")
staf2.perfrom_duties()
staf2.attend_metting()