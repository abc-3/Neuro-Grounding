"""FastAPI application entry point."""

from fastapi import FastAPI

app = FastAPI(title="Neuro-Grounding API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    """Report that the API process is responsive."""
    return {"status": "ok"}
