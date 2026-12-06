import copy
import pytest
import json
from vectores import vectores
from escena import (
    ErrorEscena, leer_escena, estructura_valida, numero_positivo, numero_no_negativo, validar_tripleta, validar_color, validar_campos, validar_imagen, validar_camara, validar_fondo, validar_luz_ambiental, validar_luces, validar_esfera, validar_plano, validar_objetos, validar_escena, a_vector, construir_imagen, construir_camara, construir_luces, construir_objetos, construir_escena, cargar_escena
)

ESCENA_BASE = {
"imagen": { "ancho": 400, "alto": 225 },
"camara": { "posicion": [0, 1, 3], "mira_a": [0, 0, -3], "fov": 60 },
"fondo": [0.6, 0.8, 1.0],
"luz_ambiental": 0.1,
"luces": [
{ "posicion": [5, 5, 0], "intensidad": 1.0 }
],
"objetos": [
{ "tipo": "esfera", "centro": [0, 0, -3], "radio": 1,
"color": [0.9, 0.3, 0.2] },
{ "tipo": "plano", "punto": [0, -1, 0], "normal": [0, 1, 0],
"color": [0.8, 0.8, 0.8] }
]
}


@pytest.mark.parametrize("ejemplos, esperado", [
    ('{"prueba": 1}', {"prueba": 1}),
    ('{}', {}),
    ('{"lista": [1, 2, 3]}', {"lista": [1, 2, 3]}),
])
def test_leer_escena_valida(tmp_path, ejemplos, esperado):
    ruta = tmp_path / "escena.json"
    ruta.write_text(ejemplos)
    r = leer_escena(ruta)
    assert esperado == r

@pytest.mark.parametrize("ejemplos", ['{"prueba": 1', '', 'a', '{"prueba": }'])
def test_leer_escena_json_roto(tmp_path, ejemplos):
    ruta = tmp_path / "escena.json"
    ruta.write_text(ejemplos)
    with pytest.raises(ErrorEscena):
        leer_escena(ruta)

def test_leer_escena_no_existe(tmp_path):
    ruta = tmp_path / "escena.json"
    with pytest.raises(ErrorEscena):
        leer_escena(ruta)

def test_leer_escena_carpeta(tmp_path):
    with pytest.raises(ErrorEscena):
        leer_escena(tmp_path)

def test_estructura_valida():
    estructura_valida(ESCENA_BASE)

@pytest.mark.parametrize("campo", ["imagen", "camara", "fondo", "luz_ambiental", "luces", "objetos"])
def test_estructura_falta_campo(campo):
    escena = copy.deepcopy(ESCENA_BASE)
    del escena[campo]
    with pytest.raises(ErrorEscena):
        estructura_valida(escena)

@pytest.mark.parametrize("numeros", [-12, -3, 0, "a", True, None])
def test_numero_positivo(numeros):
    with pytest.raises(ErrorEscena):
        numero_positivo(numeros)

@pytest.mark.parametrize("numeros", [-4, -45, False, "b", None])
def test_numero_no_negativo(numeros):
    with pytest.raises(ErrorEscena):
        numero_no_negativo(numeros)

@pytest.mark.parametrize("numeros", [3, 9.1, 48])
def test_numero_positivo_pasa(numeros):
    numero_positivo(numeros)

@pytest.mark.parametrize("numeros", [4.3, 97, 0])
def test_numero_no_negativo_pasa(numeros):
    numero_no_negativo(numeros)

@pytest.mark.parametrize("tripleta", [[1,2,3], [4,5,6], [7,8,9]])
def test_validar_tripleta(tripleta):
    validar_tripleta(tripleta)
    
@pytest.mark.parametrize("tripleta", [[1,2], [4,5,6,7], [True, False, None]])
def test_validar_tripleta_no_pasa(tripleta):
    with pytest.raises(ErrorEscena):
        validar_tripleta(tripleta)

@pytest.mark.parametrize("color", [[1,1,1], [0,0,0], [0.7,0.8,0.9]])
def test_validar_color(color):
    validar_color(color)

@pytest.mark.parametrize("color", [[0,-0.2,0.4], [1.1,0.5,0.7], [2,0,9]])
def test_validar_color_no_pasa(color):
    with pytest.raises(ErrorEscena):
        validar_color(color)

@pytest.mark.parametrize("ancho, alto", [
    (29,38),
    (9,7),
    (6,5),
])
def test_validar_imagen(ancho, alto):
    seccion = {"ancho": ancho, "alto": alto}
    validar_imagen(seccion)
    
@pytest.mark.parametrize("ancho, alto", [
    (5.9,3.6),
    (True, 0),
    ("g", 8),
])
def test_validar_imagen_no_pasa(ancho, alto):
    seccion = {"ancho": ancho, "alto": alto}
    with pytest.raises(ErrorEscena):
        validar_imagen(seccion)

@pytest.mark.parametrize("posicion, mira_a, fov", [
    ([1,2,3],[4,5,6],24),
    ([23,54,86],[12,72,49],77),
])
def test_validar_camara(posicion, mira_a, fov):
    seccion = {"posicion": posicion, "mira_a": mira_a, "fov": fov}
    validar_camara(seccion)

@pytest.mark.parametrize("posicion, mira_a, fov", [
    ([1,2,3],[1,2,3],56),
    ([1,2,3],[4,5,6],181),
])
def test_validar_camara_no_pasa(posicion, mira_a, fov):
    seccion = {"posicion": posicion, "mira_a": mira_a, "fov": fov}
    with pytest.raises(ErrorEscena):
        validar_camara(seccion)

@pytest.mark.parametrize("fondo", [[0.5,0.8,0.6], [1,1,0]])
def test_validar_fondo(fondo):
    seccion = {"fondo": fondo}
    validar_fondo(seccion)

@pytest.mark.parametrize("fondo", [[2.5,1.8,3.6], [False,1,0]])
def test_validar_fondo_no_pasa(fondo):
    seccion = {"fondo": fondo}
    with pytest.raises(ErrorEscena):
        validar_fondo(seccion)
    
@pytest.mark.parametrize("luz_ambiental", [0, 45.7, 121])
def test_validar_luz_ambiental(luz_ambiental):
    seccion = {"luz_ambiental": luz_ambiental}
    validar_luz_ambiental(seccion)

@pytest.mark.parametrize("luz_ambiental", [True, None, -223])
def test_validar_luz_ambiental_no_pasa(luz_ambiental):
    seccion = {"luz_ambiental": luz_ambiental}
    with pytest.raises(ErrorEscena):
        validar_luz_ambiental(seccion)

def test_validar_esfera():
    validar_esfera(ESCENA_BASE["objetos"][0])

@pytest.mark.parametrize("campo, valor", [
    ("radio", 0),
    ("radio", -1),
    ("centro", [0, 0]),
    ("color", [2, 5, 0]),
])
def test_validar_esfera_no_pasa(campo, valor):
    esfera = copy.deepcopy(ESCENA_BASE["objetos"][0])
    esfera[campo] = valor
    with pytest.raises(ErrorEscena):
        validar_esfera(esfera)

def test_validar_plano():
    validar_plano(ESCENA_BASE["objetos"][1])

@pytest.mark.parametrize("campo, valor",[
    ("punto", 32),
    ("normal", [0,0,0]),
    ("color", [3,0,5]),
])
def test_validar_plano_no_pasa(campo, valor):
    plano = copy.deepcopy(ESCENA_BASE["objetos"][1])
    plano[campo] = valor
    with pytest.raises(ErrorEscena):
        validar_plano(plano)

def test_validar_objetos_esfera():
    validar_objetos([ESCENA_BASE["objetos"][0]])

def test_validar_objetos_plano():
    validar_objetos([ESCENA_BASE["objetos"][1]])

@pytest.mark.parametrize("objetos", [
    [],
    5,
    [5],
    [{"radio": 1}],
    [{"tipo": "cubo"}],
])
def test_validar_objetos_no_pasa(objetos):
    with pytest.raises(ErrorEscena):
        validar_objetos(objetos)
            
def test_validar_escena():
    validar_escena(ESCENA_BASE)

def test_validar_escena_radio_cero():
    escena = copy.deepcopy(ESCENA_BASE)
    escena["objetos"][0]["radio"] = 0
    with pytest.raises(ErrorEscena):
        validar_escena(escena)

def test_validar_escena_normal_cero():
    escena = copy.deepcopy(ESCENA_BASE)
    escena["objetos"][1]["normal"] = [0,0,0]
    with pytest.raises(ErrorEscena):
        validar_escena(escena)

def test_validar_escena_luces_vacia():
    escena = copy.deepcopy(ESCENA_BASE)
    escena["luces"] = []
    with pytest.raises(ErrorEscena):
        validar_escena(escena)

def test_validar_escena_objetos_vacia():
    escena = copy.deepcopy(ESCENA_BASE)
    escena["objetos"] = []
    with pytest.raises(ErrorEscena):
        validar_escena(escena)

def test_validar_escena_tipo_desconocido():
    escena = copy.deepcopy(ESCENA_BASE)
    escena["objetos"][0]["tipo"] = "cubo"
    with pytest.raises(ErrorEscena):
        validar_escena(escena)

def test_validar_escena_fov_cero():
    escena = copy.deepcopy(ESCENA_BASE)
    escena["camara"]["fov"] = 0
    with pytest.raises(ErrorEscena):
        validar_escena(escena)

def test_construir_objetos():
    objetos = construir_objetos(ESCENA_BASE["objetos"])
    assert len(objetos.figuras) == 2
    assert objetos.figuras[0].radio == 1
    assert objetos.figuras[0].color == vectores(0.9, 0.3, 0.2)
    assert objetos.figuras[1].normal == vectores(0, 1, 0)

def test_construir_objetos_invalido():
    with pytest.raises(ErrorEscena):
        construir_objetos([{"tipo": "cubo"}])
        
def test_construir_escena():
    c = construir_escena(ESCENA_BASE)
    assert c["luz_ambiental"] == 0.1
    assert len(c["luces"]) == 1
    assert len(c["objetos"].figuras) == 2

def test_cargar_escena(tmp_path):
    ruta = tmp_path / "escena.json"
    ruta.write_text(json.dumps(ESCENA_BASE))
    escena = cargar_escena(ruta)
    assert escena["luz_ambiental"] == 0.1
    assert len(escena["luces"]) == 1
    assert len(escena["objetos"].figuras) == 2

def test_cargar_escena_no_pasa(tmp_path):
    escena = copy.deepcopy(ESCENA_BASE)
    del escena["luces"]
    ruta = tmp_path / "escena.json"
    ruta.write_text(json.dumps(escena))
    with pytest.raises(ErrorEscena):
        cargar_escena(ruta)
        
