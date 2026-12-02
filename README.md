# API de Clasificacion de Residuos

API en FastAPI que clasifica una imagen de residuo mediante un modelo ONNX.
La imagen enviada se transforma a RGB, se ajusta a `128 x 128` pixeles y se
normaliza a valores entre `0` y `1` antes de pasarla al modelo.

## Requisitos

- Python 3.12 recomendado
- pip

## Instalacion

Desde la raiz del proyecto:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si PowerShell bloquea la activacion del entorno virtual, habilitala solo para
la sesion actual con:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## Ejecutar la API

```powershell
uvicorn app:app --reload
```

La API quedara disponible en `http://127.0.0.1:8000`.

## Probar desde la documentacion interactiva

1. Abre `http://127.0.0.1:8000/docs`.
2. Expande `POST /predict`.
3. Pulsa **Try it out**.
4. En el campo `file`, selecciona una imagen de residuo desde tu equipo.
5. Pulsa **Execute**.
6. Revisa la respuesta en la seccion **Response**.

La entrada correspondiente a este modelo es una **imagen**. Se debe enviar como
archivo multipart/form-data en el campo `file`. Formatos habituales como JPG,
JPEG y PNG son aceptados por Pillow.

## Endpoints

### `GET /`

Comprueba que la API esta activa y devuelve un mensaje.

Respuesta:

```json
{
  "mensaje": "API de clasificacion de residuos"
}
```

### `GET /health`

Comprueba el estado del servicio.

Respuesta:

```json
{
  "status": "ok"
}
```

### `POST /predict`

Clasifica una imagen recibida en el archivo `file`.

Ejemplo con un archivo local llamado `residuo.jpg`:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict" -F "file=@residuo.jpg"
```

Ejemplo de respuesta:

```json
{
  "clase": "Vidrio verde",
  "probabilidad": 0.6980644464492798,
  "confianza": 69.81
}
```

- `clase`: nombre de la clase con mayor puntaje.
- `probabilidad`: puntaje de la clase ganadora en el resultado del modelo.
- `confianza`: la misma probabilidad expresada como porcentaje.

## Como funciona

1. El cliente envia una imagen al endpoint `/predict`.
2. FastAPI recibe el archivo en el campo multipart `file`.
3. Pillow lee la imagen y corrige su orientacion EXIF.
4. La imagen se convierte a RGB y se ajusta, con relleno negro, a `128 x 128`.
5. Los pixeles se convierten a `float32` y se normalizan dividiendo por `255`.
6. ONNX Runtime ejecuta `modelo_residuos.onnx` con CPU.
7. La API selecciona el indice con mayor puntaje y devuelve su clase.

## Clases disponibles

- Baterías
- Orgánicos
- Vidrio café
- Carton
- Ropa
- Vidrio verde
- Metal
- Papel
- Plástico
- Calzado
- Basura general
- Vidrio transparente