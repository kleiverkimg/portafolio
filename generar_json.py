import json
import os

# Configuración de tus carpetas y categorías
CATEGORIAS = [
    {"id": "certificados", "titulo": "Certificados Académicos", "carpeta": "certificados"},
    {"id": "cintas", "titulo": "Cintas y Reconocimientos", "carpeta": "cintas"},
    {"id": "felicitaciones", "titulo": "Felicitaciones", "carpeta": "felicitaciones"}
]
CARPETA_MINIATURAS = "miniaturas"
EXTENSIONES_VALIDAS = ('.pdf', '.png', '.jpg', '.jpeg', '.webp')

def buscar_miniatura(nombre_base, carpeta_origen):
    """Busca una miniatura con el mismo nombre base en /miniaturas o usa la misma imagen si no es PDF."""
    for ext in ('.png', '.jpg', '.jpeg', '.webp'):
        ruta_mini = os.path.join(CARPETA_MINIATURAS, nombre_base + ext)
        if os.path.exists(ruta_mini):
            return ruta_mini.replace("\\", "/")
    # Si no hay miniatura aparte y el archivo original es imagen, úsalo como miniatura
    for ext in ('.png', '.jpg', '.jpeg', '.webp'):
        ruta_orig = os.path.join(carpeta_origen, nombre_base + ext)
        if os.path.exists(ruta_orig):
            return ruta_orig.replace("\\", "/")
    return "https://via.placeholder.com/150?text=PDF"

datos = []

for cat in CATEGORIAS:
    items = []
    carpeta = cat["carpeta"]
    if os.path.exists(carpeta):
        for archivo in sorted(os.listdir(carpeta)):
            if archivo.lower().endswith(EXTENSIONES_VALIDAS):
                nombre_base, ext = os.path.splitext(archivo)
                ruta_archivo = f"{carpeta}/{archivo}"
                ruta_miniatura = buscar_miniatura(nombre_base, carpeta)
                items.append({
                    "titulo": nombre_base.replace("-", " ").replace("_", " "),
                    "archivo": ruta_archivo,
                    "miniatura": ruta_miniatura,
                    "tipo": "pdf" if ext.lower() == ".pdf" else "imagen"
                })
    datos.append({
        "id": cat["id"],
        "titulo": cat["titulo"],
        "items": items
    })

with open("datos.json", "w", encoding="utf-8") as f:
    json.dump(datos, f, indent=2, ensure_ascii=False)

print(f"datos.json generado con éxito. Total categorías: {len(datos)}")
