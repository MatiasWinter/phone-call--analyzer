import speech_recognition as sr

# Inicializa el reconocedor
r = sr.Recognizer()

def transcribir(path_audio: str) -> str:
    #Toma la ruta a un archivo .wav y devuelve la transcripción en texto.
   
    with sr.AudioFile(path_audio) as source:
        # Ajusta ruido ambiente para mejorar la precisión
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.record(source)
    try:
        # Usa el recognizer de Google
        return r.recognize_google(audio, language="es-419")
    except sr.UnknownValueError:
        return "[Incomprensible]"
    except sr.RequestError as e:
        return f"[Error servicio: {e}]"

#QA
if __name__ == "__main__":
    ejemplo = "audio/llamada1.wav"
    print(f"Transcripción de {ejemplo}:")
    print(transcribir(ejemplo))
