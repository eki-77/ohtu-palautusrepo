import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from kps import KPSPelaajaVsPelaaja


class KiviSaksetPaperiTest(unittest.TestCase):
    def test_peli_loppuu_kun_ensimmainen_pelaaja_saa_viisi_voittoa(self):
        peli = KPSPelaajaVsPelaaja()
        syotteet = ["k", "s"] * 5
        tuloste = io.StringIO()

        with patch("builtins.input", side_effect=syotteet) as syote, redirect_stdout(tuloste):
            peli.pelaa()

        self.assertEqual(syote.call_count, 10)
        self.assertIn("Pelitilanne: 5 - 0", tuloste.getvalue())
