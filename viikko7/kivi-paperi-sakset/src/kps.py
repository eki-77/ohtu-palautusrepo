from tuomari import Tuomari
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu

class KiviSaksetPaperi:
    def pelaa(self):
        tuomari = Tuomari()
        #self.tekoaly = Tekoaly()
        #self.parempitekoaly = TekoalyParannettu(10)
        
        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            if tuomari.onko_peli_loppunut():
                break

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    # tämän metodin toteutus vaihtelee eri pelityypeissä
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise Exception("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"

    @staticmethod
    def luo_tekoalypeli(tekoaly):
        if tekoaly == "kaksinpeli":
            return KPSPelaajaVsPelaaja()
        else: 
            return KPSTekoaly(tekoaly)

    

class KPSPelaajaVsPelaaja(KiviSaksetPaperi):
    def _toisen_siirto(self, ensimmaisen_siirto):
        return input("Toisen pelaajan siirto: ")

class KPSTekoaly(KiviSaksetPaperi):
    def __init__(self, tekoaly):
        self.tekoaly2 = tekoaly
    def _toisen_siirto(self, ensimmaisen_siirto):
        tokan_siirto = self.tekoaly2.anna_siirto()
        print(f"Tietokone valitsi: {tokan_siirto}")
        self.tekoaly2.aseta_siirto(ensimmaisen_siirto)
        return tokan_siirto

