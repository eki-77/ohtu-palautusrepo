import sys
import unittest
from pathlib import Path


SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

import web


class WebPeliTest(unittest.TestCase):
    def setUp(self):
        web._pelitilat.clear()
        web.app.config["TESTING"] = True
        self.client = web.app.test_client()

    def aloita(self, moodi):
        return self.client.post("/peli", data={"moodi": moodi}, follow_redirects=True)

    def test_etusivu_nayttaa_pelitilat(self):
        vastaus = self.client.get("/")

        self.assertEqual(vastaus.status_code, 200)
        self.assertIn("Ihminen vs. ihminen".encode(), vastaus.data)
        self.assertIn("Tavallinen tekoaly".encode(), vastaus.data)
        self.assertIn("Parannettu tekoaly".encode(), vastaus.data)

    def test_tavallista_tekoalya_vastaan_paivittaa_pisteen(self):
        self.aloita("tekoaly")

        vastaus = self.client.post("/siirto", data={"siirto": "k"}, follow_redirects=True)

        self.assertEqual(vastaus.status_code, 200)
        self.assertIn("Pelitilanne: 0 - 1".encode(), vastaus.data)
        self.assertIn("Toinen pelaaja voitti".encode(), vastaus.data)

    def test_pelaaja_voittaa_ja_tuloksen_naytetaan(self):
        self.aloita("tekoaly")

        vastaus = self.client.post("/siirto", data={"siirto": "s"}, follow_redirects=True)

        self.assertIn("Ensimmäinen pelaaja voitti".encode(), vastaus.data)

    def test_parannettu_tekoaly_aloittaa_kivella(self):
        self.aloita("parannettu_tekoaly")

        vastaus = self.client.post("/siirto", data={"siirto": "k"}, follow_redirects=True)

        self.assertEqual(vastaus.status_code, 200)
        self.assertIn("Tasapelit: 1".encode(), vastaus.data)
        self.assertIn("Tasapeli".encode(), vastaus.data)

    def test_kaksinpeli_odottaa_toisen_pelaajan_siirtoa(self):
        self.aloita("kaksinpeli")

        ensimmainen = self.client.post(
            "/siirto", data={"siirto": "k"}, follow_redirects=True
        )
        toinen = self.client.post(
            "/siirto", data={"siirto": "s"}, follow_redirects=True
        )

        self.assertIn("Toisen pelaajan vuoro".encode(), ensimmainen.data)
        self.assertIn("Pelitilanne: 1 - 0".encode(), toinen.data)

    def test_virheellinen_siirto_ei_paivita_pistetta(self):
        self.aloita("tekoaly")

        vastaus = self.client.post("/siirto", data={"siirto": "x"})

        self.assertEqual(vastaus.status_code, 400)
        self.assertIn("Valitse kivi, paperi tai sakset.".encode(), vastaus.data)

    def test_pelin_lopetus_poistaa_pelitilan(self):
        self.aloita("tekoaly")

        vastaus = self.client.post("/lopeta", follow_redirects=True)

        self.assertEqual(vastaus.status_code, 200)
        self.assertEqual(len(web._pelitilat), 0)
        self.assertIn("Valitse pelitila".encode(), vastaus.data)

if __name__ == "__main__":
    unittest.main()
