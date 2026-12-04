from pathlib import Path
import pytest

from camara import camara, imagen
from ppm import escribir_ppm
from render import render
from vectores import vectores

from Figuras.esfera import esfera
from hit import hit_lista
from iluminacion import iluminador, luz_puntual
from Figuras.plano import plano 

class _IluminadorDummy:
    """Iluminador ligero para pruebas unitarias del pipeline de render"""
    
    def __init__(self, tono_z = 0.5):
        self.tono_z = tono_z
            
    def trazar_rayo(self, rayo_camara):
        dir_norm = rayo_camara.direccion.normalizar_vector()
        #Devuelve un color determinista según la dirección del rayo
        return vectores(
            abs(dir_norm.x),
            abs(dir_norm.y),
            self.tono_z,
        )
        
def test_render_secuencial_y_paralelo_coinciden():
        img = imagen(4, 6) # altura 4 y ancho 6
        cam = camara(vectores(0, 0 , 5), vectores(0, 0, 0), 90)
        ilum = _IluminadorDummy(tono_z=0.3)
        
        pixeles_1 = render(img, cam, ilum, trabajadores=1).render()
        pixeles_2 = render(img, cam, ilum, trabajadores=2).render()
        
        assert len(pixeles_1) == img.ancho * img.altura
        assert len(pixeles_2) == img.ancho * img.altura
        assert pixeles_1 == pixeles_2
        
def test_render_y_escribir_ppm_integracion(tmp_path: Path):
        img = imagen(3, 4)  # altura=3, ancho=4
        cam = camara(vectores(0, 0, 5), vectores(0, 0, 0), 90)
        ilum = _IluminadorDummy(tono_z=0.75)

        pixeles = render(img, cam, ilum, trabajadores=2).render()
        archivo_ppm = tmp_path / "salida.ppm"

        escribir_ppm(str(archivo_ppm), img.ancho, img.altura, pixeles)

        assert archivo_ppm.exists()
        lineas = archivo_ppm.read_text(encoding="utf-8").splitlines()
        assert lineas[0] == "P3"
        assert lineas[1] == f"{img.ancho} {img.altura}"
        assert lineas[2] == "255"
    
def test_render_falla_si_no_se_calculo_viewport_en_camara_directa():
        img = imagen(2,2)
        cam = camara(vectores(0, 0, 5), vectores(0, 0, 0), 90)
        ilum = _IluminadorDummy()
            
        #Si se llama a obtener_obtener antes de calcular_viewport directamente:
        with pytest.raises(RuntimeError):
            cam.obtener_rayo(0,0)
            
        #render.render() sí llama a calcular_viewport internamente y funciona:
        salida = render(img, cam, ilum, trabajadores=1).render()
        assert len(salida) == 4

def test_render_con_iluminador_real_secuencial_y_paralelo():
    img = imagen(6, 8) #altura 6 y ancho 8
    cam= camara(vectores(0, 0, 5), vectores(0,0,0), 90)
    
    escena = hit_lista()
    escena.agregar(esfera(vectores(0,0,0), 1.0, vectores(0.8, 0.2, 0.2)))
    escena.agregar(plano(vectores(0, -1-0, 0), vectores(0, 1, 0), vectores(0.7, 0.7, 0.7)))
    
    luces = [luz_puntual(vectores(3, 4, 5), 1.0)]
    ilum = iluminador(
        objetos=escena,
        luces=luces,
        luz_ambiental=0.15,
        color_fondo=vectores(0.1, 0.1, 0.2),
    )
    
    pixeles_1 = render(img, cam, ilum, trabajadores=1).render()
    pixeles_2 = render(img, cam, ilum, trabajadores=2).render()
    
    assert len(pixeles_1) == img.ancho * img.altura
    assert len(pixeles_2) == img.ancho * img.altura
    assert pixeles_1 == pixeles_2
    
    for px in pixeles_1:
        assert 0.0 <= px.x <= 1.0
        assert 0.0 <= px.y <= 1.0
        assert 0.0 <= px.z <= 1.0
        
    colores_unicos = {(round(p.x, 4), round(p.y, 4), round(p.z, 4)) for p in pixeles_1}
    assert len(colores_unicos) > 1