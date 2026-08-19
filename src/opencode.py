import requests

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatGeneration, ChatResult


class OpenCodeChatModel(BaseChatModel):

    # Info de donde corre "opencode serve"
    base_url: str = "http://127.0.0.1:4096"
    model: str = "big-pickle"

    # Inicializamos el LLM para q LangChain sepa como identificarlo
    @property
    def _llm_type(self) -> str:
        return "opencode"

    # Método que recibe mensajes y se los manda al LLM
    def _generate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager=None,
        **kwargs
    ) -> ChatResult:

        # 1. Crear una sesión de OpenCode
        session_response = requests.post(
            f"{self.base_url}/session",
            json={}
        )

        session_response.raise_for_status()

        session_id = session_response.json()["id"]

        # 2. Convertir los mensajes de LangChain a texto
        prompt = "\n".join(
            f"{message.type}: {message.content}"
            for message in messages
        )

        # 3. Enviar el mensaje a OpenCode
        response = requests.post(
            f"{self.base_url}/session/{session_id}/message",
            json={
                "parts": [
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            },
            timeout=60
        )

        response.raise_for_status()

        data = response.json()

        # 4. Buscar la respuesta de texto
        text = ""

        for part in data.get("parts", []):
            if part.get("type") == "text":
                text += part.get("text", "")

        # 5. Convertir la respuesta de OpenCode
        #    en un objeto que LangChain entiende
        message = AIMessage(content=text)

        generation = ChatGeneration(
            message=message
        )

        return ChatResult(
            generations=[generation]
        )