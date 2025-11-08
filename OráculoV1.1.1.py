import os
import speech_recognition as sr
import pyttsx3  

# Configurar el motor de voz
engine = pyttsx3.init()
engine.setProperty("rate", 150)  
engine.setProperty("volume", 1)  

# Carpeta base donde están las aplicaciones y archivos
BASE_FOLDER = r"C:\Users\Álvaro\Desktop\ASISTENTE VIRTUAL"

def hablar(mensaje):
    """Convierte texto en voz y lo reproduce."""
    print(f"🔊 Oráculo: {mensaje}")
    engine.say(mensaje)
    engine.runAndWait()

def listar_archivos():
    """Lista los archivos y carpetas dentro de la carpeta base."""
    try:
        return {archivo.lower(): os.path.join(BASE_FOLDER, archivo) for archivo in os.listdir(BASE_FOLDER)}
    except FileNotFoundError:
        hablar("No encontré la carpeta base de aplicaciones.")
        return {}

def abrir_aplicacion(comando):
    """Busca y abre un archivo o carpeta si coincide con el comando."""
    archivos_disponibles = listar_archivos()
    
    for nombre, ruta in archivos_disponibles.items():
        if comando in nombre:  # Buscar coincidencia parcial
            os.startfile(ruta)
            hablar(f"Abriendo {nombre}")
            return
    
    hablar("No encontré ese archivo o aplicación.")

def escuchar_comando():
    """Escucha un comando después de detectar 'Oráculo'."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:  
        try:
            audio = recognizer.listen(source, timeout=5)
            comando = recognizer.recognize_google(audio, language="es-ES").lower()
            
            if "desconexión" in comando:
                hablar("Oráculo apagándose. Hasta pronto.")
                exit()  
            
            abrir_aplicacion(comando)

        except sr.UnknownValueError:
            hablar("No entendí el comando.")
        except sr.RequestError:
            hablar("Error en el servicio de reconocimiento.")
        except sr.WaitTimeoutError:
            hablar("No detecté ningún comando.")

def reconocer_voz():
    """Escucha continuamente hasta que se diga 'Oráculo'."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:  
        recognizer.adjust_for_ambient_noise(source)
        hablar("Oráculo activado.")

        while True:
            try:
                print("🟢 Escuchando palabra clave...")
                audio = recognizer.listen(source)
                texto = recognizer.recognize_google(audio, language="es-ES").lower()

                if "oráculo" in texto:
                    hablar("Dime el comando.")
                    escuchar_comando()
                elif "desconexión" in texto:
                    hablar("Oráculo desconectado")
                    break  

            except sr.UnknownValueError:
                pass  
            except sr.RequestError:
                hablar("Error con el servicio de reconocimiento.")

if __name__ == "__main__":
    reconocer_voz()
