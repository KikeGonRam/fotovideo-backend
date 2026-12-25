"""Recorrido de una persona: sube, revisa y borra sus archivos."""

from pathlib import Path

from tests.muestras import JPEG, MP4, subir


def test_subir_consultar_y_borrar(client):
    foto = subir(client, JPEG, name="vacaciones.jpg", declared="image/jpeg").json()
    video = subir(client, MP4, name="vacaciones.mp4", declared="video/mp4").json()

    # Se equivoca de archivo y el servidor lo rechaza sin guardar nada.
    assert subir(client, b"%PDF-1.7", name="foto.jpg", declared="image/jpeg").status_code == 415
    assert [m["id"] for m in client.get("/api/v1/media").json()] == [video["id"], foto["id"]]

    # Borra la foto dos veces: la segunda ya no existe y el video sigue intacto.
    assert client.delete(f"/api/v1/media/{foto['id']}").status_code == 200
    assert client.delete(f"/api/v1/media/{foto['id']}").status_code == 404
    assert [m["id"] for m in client.get("/api/v1/media").json()] == [video["id"]]
    assert not Path(foto["path"]).exists()
    assert Path(video["path"]).exists()


def test_subir_dos_veces_el_mismo_archivo_guarda_dos_copias(client):
    primera, segunda = (subir(client, JPEG).json() for _ in range(2))
    assert primera["id"] != segunda["id"]
    assert primera["path"] != segunda["path"]
