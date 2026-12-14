import os
import uuid
from dataclasses import dataclass
from typing import Optional

from flask import Flask, make_response, redirect, render_template, request

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


@dataclass
class Pelitila:
    moodi: str
    tuomari: Tuomari
    tekoaly: Optional[object] = None
    pending_ekan_siirto: Optional[str] = None
    viimeisin_tulos: Optional[str] = None
    viimeinen_ekan_siirto: Optional[str] = None
    viimeinen_tokan_siirto: Optional[str] = None


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "kehityksen-paikallinen-avain")

_pelitilat: dict[str, Pelitila] = {}

MOODIT = {
    "kaksinpeli": "Ihminen vs. ihminen",
    "tekoaly": "Tavallinen tekoaly",
    "parannettu_tekoaly": "Parannettu tekoaly",
}

SIIRTOT = {
    "k": "Kivi",
    "p": "Paperi",
    "s": "Sakset",
}


def _hae_pelitila():
    pelitila_id = request.cookies.get("pelitila_id")
    return pelitila_id, _pelitilat.get(pelitila_id)


def _tallenna_siirrot(pelitila, eka, toka):
    pelitila.tuomari.kirjaa_siirto(eka, toka)
    pelitila.viimeinen_ekan_siirto = eka
    pelitila.viimeinen_tokan_siirto = toka
    if pelitila.tuomari._tasapeli(eka, toka):
        pelitila.viimeisin_tulos = "tasapeli"
    elif pelitila.tuomari._eka_voittaa(eka, toka):
        pelitila.viimeisin_tulos = "eka"
    else:
        pelitila.viimeisin_tulos = "toka"


@app.route("/")
def etusivu():
    _, pelitila = _hae_pelitila()
    return render_template(
        "peli.html",
        moodit=MOODIT,
        siirtot=SIIRTOT,
        pelitila=pelitila,
    )


@app.route("/peli", methods=["POST"])
def aloita_peli():
    moodi = request.form.get("moodi")
    if moodi not in MOODIT:
        return render_template(
            "peli.html",
            moodit=MOODIT,
            siirtot=SIIRTOT,
            pelitila=None,
            virhe="Tuntematon pelitila.",
        ), 400

    tekoaly = None
    if moodi == "tekoaly":
        tekoaly = Tekoaly()
    elif moodi == "parannettu_tekoaly":
        tekoaly = TekoalyParannettu(10)

    pelitila_id = uuid.uuid4().hex
    _pelitilat[pelitila_id] = Pelitila(
        moodi=moodi,
        tuomari=Tuomari(),
        tekoaly=tekoaly,
    )

    vastaus = make_response(redirect("/"))
    vastaus.set_cookie("pelitila_id", pelitila_id, httponly=True, samesite="Lax")
    return vastaus


@app.route("/siirto", methods=["POST"])
def tee_siirto():
    pelitila_id, pelitila = _hae_pelitila()
    siirto = request.form.get("siirto")

    if pelitila is None:
        return render_template(
            "peli.html",
            moodit=MOODIT,
            siirtot=SIIRTOT,
            pelitila=None,
            virhe="Aloita peli ensin.",
        ), 400
    if pelitila.tuomari.onko_peli_loppunut():
        return render_template(
            "peli.html",
            moodit=MOODIT,
            siirtot=SIIRTOT,
            pelitila=pelitila,
            virhe="Peli on jo päättynyt. Aloita uusi peli.",
        ), 400
    if siirto not in SIIRTOT:
        return render_template(
            "peli.html",
            moodit=MOODIT,
            siirtot=SIIRTOT,
            pelitila=pelitila,
            virhe="Valitse kivi, paperi tai sakset.",
        ), 400

    if pelitila.moodi == "kaksinpeli":
        if pelitila.pending_ekan_siirto is None:
            pelitila.pending_ekan_siirto = siirto
            pelitila.viimeisin_tulos = None
        else:
            _tallenna_siirrot(
                pelitila,
                pelitila.pending_ekan_siirto,
                siirto,
            )
            pelitila.pending_ekan_siirto = None
    else:
        tokan_siirto = pelitila.tekoaly.anna_siirto()
        _tallenna_siirrot(pelitila, siirto, tokan_siirto)
        pelitila.tekoaly.aseta_siirto(siirto)

    return redirect("/")


@app.route("/lopeta", methods=["POST"])
def lopeta_peli():
    pelitila_id, _ = _hae_pelitila()
    if pelitila_id in _pelitilat:
        del _pelitilat[pelitila_id]

    vastaus = make_response(redirect("/"))
    vastaus.delete_cookie("pelitila_id")
    return vastaus


if __name__ == "__main__":
    app.run(debug=True)
