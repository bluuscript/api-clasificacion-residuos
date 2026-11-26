import io
import numpy as np
import onnxruntime as ort

from pathlib import Path
from fastapi import FastAPI, File, UploadFile
from PIL import Image, ImageOps

app = FastAPI(title="API Clasificación de Residuos")

ruta_modelo = Path(__file__).parent / "modelo_residuos.onnx"

sesion = ort.InferenceSession(
    str(ruta_modelo),
    providers=["CPUExecutionProvider"]
)

CLASES = [
    "Baterías",
    "Orgánicos",
    "Vidrio café",
    "Cartón",
    "Ropa",
    "Vidrio verde",
    "Metal",
    "Papel",
    "Plástico",
    "Calzado",
    "Basura general",
    "Vidrio transparente"
]

@app.get("/")
def inicio():
    return {"mensaje": "API de clasificación de residuos"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    contenido = await file.read()

    imagen = Image.open(io.BytesIO(contenido))
    imagen = ImageOps.exif_transpose(imagen).convert("RGB")

    imagen = ImageOps.pad(
        imagen,
        (128, 128),
        method=Image.Resampling.BILINEAR,
        color=(0, 0, 0)
    )

    entrada = np.array(imagen, dtype=np.float32) / 255.0
    entrada = np.expand_dims(entrada, axis=0)

    nombre_entrada = sesion.get_inputs()[0].name

    resultado = sesion.run(
        None,
        {nombre_entrada: entrada}
    )[0][0]

    indice = int(np.argmax(resultado))

    return {
        "clase": CLASES[indice],
        "probabilidad": float(resultado[indice]),
        "confianza": round(float(resultado[indice]) * 100, 2)
    }