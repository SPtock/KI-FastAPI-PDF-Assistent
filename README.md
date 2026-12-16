# AI Document Assistant API (Work in Progress)

Eine moderne REST-API auf Basis von **Python** und **FastAPI**, die PDF-Dokumente automatisiert ausliest und mithilfe von Large Language Models (LLMs) durchsuchbar macht sowie Fragen zum Inhalt beantwortet.

> **Hinweis:** Dieses Projekt befindet sich aktuell aktiv im Aufbau als praktisches Lern- und Portfolio-Projekt parallel zu meiner IT-Umschulung.

## Geplanter Tech-Stack

- **Backend:** Python 3, FastAPI, Uvicorn, Pydantic
- **Dokumentenverarbeitung:** pypdf
- **KI & Vektordatenbank:** LLM-API (Gemini / OpenAI), ChromaDB

## Aktueller Stand & Roadmap

- [x] Projekt-Setup & Grundstruktur (FastAPI)
- [x] Erster Upload-Endpunkt für PDF-Dateien (`POST /upload-pdf`)
- [ ] Text-Extraktion aus hochgeladenen PDFs implementieren
- [ ] Anbindung einer LLM-API für Zusammenfassungen & Q&A
- [ ] Speicherung der Dokumenten-Embeddings in einer Vektordatenbank
- [ ] Automatisierte Unit-Tests mit `pytest`

## Lokale Installation

1. Repository klonen:

   ```bash
   git clone https://github.com
   cd DEIN-REPO-NAME
   ```

2. Virtuelle Umgebung erstellen und aktivieren:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Abhängigkeiten installieren:

   ```bash
   pip install -r requirements.txt
   ```

4. Server starten:
   ```bash
   uvicorn main:app --reload
   ```
   Die interaktive API-Dokumentation ist anschließend unter `http://127.0.0` erreichbar.
