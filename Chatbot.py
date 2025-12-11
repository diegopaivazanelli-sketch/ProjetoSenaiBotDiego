import os
from dotenv import load_dotenv
from openai import AzureOpenAI
import azure.cognitiveservices.speech as speech_sdk

# Carrega variáveis do .env
load_dotenv()

# ===============================
# CONFIGURAÇÃO DO CLIENTE OPENAI
# ===============================
def configurar_cliente_openai():
    try:
        return AzureOpenAI(
            azure_endpoint=os.getenv("AZURE_OAI_ENDPOINT"),
            api_key=os.getenv("AZURE_OAI_KEY"),
            api_version="2025-01-01-preview"
        )
    except Exception as e:
        print(f"Erro ao configurar OpenAI: {e}")
        return None

# ===============================
# FUNÇÃO DE RESPOSTA DA IA
# ===============================
def obter_resposta_ia(mensagens_historico):
    client = configurar_cliente_openai()
    if not client:
        return "Erro de conexão com a IA."

    try:
        response = client.chat.completions.create(
            model=os.getenv("AZURE_OAI_DEPLOYMENT"),
            messages=mensagens_historico,
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Erro técnico: {str(e)}"

# ===============================
# FUNÇÃO DE RECONHECIMENTO DE FALA
# ===============================
def reconhecer_fala():
    """Captura áudio do microfone e retorna texto em pt-BR."""
    try:
        speech_key = os.getenv("AZURE_SPEECH_KEY")
        speech_region = os.getenv("AZURE_SPEECH_REGION")

        speech_config = speech_sdk.SpeechConfig(subscription=speech_key, region=speech_region)
        speech_config.speech_recognition_language = "pt-BR"

        audio_config = speech_sdk.audio.AudioConfig(use_default_microphone=True)
        recognizer = speech_sdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

        result = recognizer.recognize_once()

        if result.reason == speech_sdk.ResultReason.RecognizedSpeech:
            return result.text
        else:
            return None
    except Exception as e:
        print(f"Erro ao reconhecer fala: {e}")
        return None

# ===============================
# FUNÇÃO DE SÍNTESE DE FALA
# ===============================
def falar_texto(texto):
    try:
        speech_key = os.getenv("AZURE_SPEECH_KEY")
        speech_region = os.getenv("AZURE_SPEECH_REGION")

        speech_config = speech_sdk.SpeechConfig(subscription=speech_key, region=speech_region)
        speech_config.speech_synthesis_voice_name = "pt-BR-FranciscaNeural"

        audio_config = speech_sdk.audio.AudioOutputConfig(use_default_speaker=True)
        synthesizer = speech_sdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)

        result = synthesizer.speak_text_async(texto).get()
        return result.reason == speech_sdk.ResultReason.SynthesizingAudioCompleted
    except Exception as e:
        print(f"Erro ao falar: {e}")
        return False
