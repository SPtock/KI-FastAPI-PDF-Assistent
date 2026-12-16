from fastapi import FastAPI, File, UploadFile

app = FastAPI(
    title="KI Dokumenten Assistent API",
    description="REST API zur automatisierten Analyse und Zusammenfassung von PDF-Dokumenten.",
    version="0.1.0"
)

# Hier checken wir ganz simpel ob der Code sauber gestartet ist
@app.get("/")
def server_status():
    return{"status":"online", "message":"KI Dokumenten API läuft"}

# Die Funktion um Dateien hochzuladen
@app.post("/upload pdf")
async def upload_pdf(file: UploadFile = File(...)):
    return{
        "filename": file.filename,
        "content_type": file.content_type,
        "status": "Datei erfolgreich empfangen, KI Verarbeitung folgt"

    }

