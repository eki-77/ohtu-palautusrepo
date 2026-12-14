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
    def test_peli_jatkuu_3_2_tilanteesta_ja_loppuu_4_2_tilanteessa(self):
        peli = KPSPelaajaVsPelaaja()
        syotteet = [
            "k", "s",
            "p", "s",
            "p", "k",
            "k", "p",
            "k", "s",
            "p", "k",
        ]
        tuloste = io.StringIO()

        with patch("builtins.input", side_effect=syotteet) as syote, redirect_stdout(tuloste):
            peli.pelaa()

        self.assertEqual(syote.call_count, 12)
        self.assertIn("Pelitilanne: 3 - 2", tuloste.getvalue())
        self.assertIn("Pelitilanne: 4 - 2", tuloste.getvalue())
