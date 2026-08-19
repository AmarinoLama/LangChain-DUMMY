import requests

BASE_URL = "http://127.0.0.1:4096"

# Crear sesión
session_response = requests.post(
    f"{BASE_URL}/session",
    json={}
)

session = session_response.json()
session_id = session["id"]

print("Sesión:", session_id)

# Enviar mensaje
message_response = requests.post(
    f"{BASE_URL}/session/{session_id}/message",
    json={
        "parts": [
            {
                "type": "text",
                "text": "¿Quién es Ibai Llanos? Responde en una frase."
            }
        ]
    }
)

print("STATUS:", message_response.status_code)
print(message_response.text)