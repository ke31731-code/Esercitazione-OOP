from abc import ABC,abstractmethod

class Conto(ABC):


    def __init__(self, Intestatario, saldo_iniziale = 0):
        self._Intestatario = Intestatario
        self._saldo_iniziale = saldo_iniziale

    @property
    def saldo(self):
        return self._saldo
    
    @staticmethod
    def valida_importo(importo):
        return importo > 0
    
    @abstractmethod
    def deposita(self, importo):
        pass

    def preleva(self,importo):
        pass

    def __str__(self):
        return f"Conto di{self._Intestatario} - Saldo: {self._saldo:.2f}$"
    

class Conto_Corrente(Conto):
    Commissione = 1.5

    def deposita(self, importo):
        if self.valida_importo(importo):
            self._saldo += importo
        else:
            print("Importo non valido per il deposito")

    def preleva(self, importo):
        totale = importo + Conto_Corrente.Commissione
        if self.valida_importo(importo) and self._saldo >= totale:
            self._saldo -= totale
        else:
            print("Saldo insufficiente o importo non valido")
    
    def __add__(self, altro):
        nuovo_saldo = self._saldo + altro._saldo
        return Conto_Corrente(f"{self._Intestatario} & {altro._Intestatario}", {nuovo_saldo})
    



if __name__ == "__main__":
    cc1 = Conto_Corrente("Gerardo", 1000)
    cc2 = Conto_Corrente("Giulia", 500)

#Test
cc1.deposita(200)
cc1.preleva(50)
print(cc1)

#Fusione conti
conto_unico = cc1 + cc2
print(conto_unico)

    

    

