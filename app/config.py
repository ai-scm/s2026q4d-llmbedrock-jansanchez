"""Configuracion de la aplicacion a partir de variables de entorno."""
import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    aws_region: str
    model_id: str
    max_tokens: int
    temperature: float


def get_settings() -> Settings:
    """Lee la configuracion; las credenciales las toma boto3 del entorno."""
    model_id = os.getenv("MODEL_ID", "").strip()
    if not model_id:
        raise RuntimeError("Falta la variable de entorno MODEL_ID (ver .env.example).")
    return Settings(
        aws_region=os.getenv("AWS_REGION", "us-east-1"),
        model_id=model_id,
        max_tokens=int(os.getenv("MAX_TOKENS", "1024")),
        temperature=float(os.getenv("TEMPERATURE", "0.3")),
    )
