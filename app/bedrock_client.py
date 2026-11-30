"""Cliente de Amazon Bedrock (API Converse)."""
import boto3

from app.config import Settings


class BedrockChat:
    def __init__(self, settings: Settings, system_prompt: str):
        self._settings = settings
        self._system_prompt = system_prompt
        self._client = boto3.client("bedrock-runtime", region_name=settings.aws_region)

    def reply(self, history: list[dict]) -> str:
        """Recibe el historial [{'role', 'content'}] y devuelve la respuesta."""
        messages = [
            {"role": m["role"], "content": [{"text": m["content"]}]} for m in history
        ]
        response = self._client.converse(
            modelId=self._settings.model_id,
            system=[{"text": self._system_prompt}],
            messages=messages,
            inferenceConfig={
                "maxTokens": self._settings.max_tokens,
                "temperature": self._settings.temperature,
            },
        )
        return response["output"]["message"]["content"][0]["text"]
