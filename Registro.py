from aupabase import create_client, create_client

# 1. Credenciales de conexión (Sustituir con las de tu proyecto)
URL = "https://ralpeqbbrnrcqyntafbg.supabase.co/rest/v1/"
KEY = "sb_publishable_IEM86hkWwmkwRtqQyqbKbQ_qoFNV3rr"

supabase: Client = create_client(URL, KEY)

print("=== SISTEMA DE REGISTRO DE USUARIOS ===")
correo = input("Ingresa tu correo electrónico:")
contrasena = input("Crea una contraseña (mínimo 6 caracteres):")

#2. Registro y envío automático de correo de verificación
try:
    respuesta = supabase.auth.sign_up({

    "email": correo,
     "password": contrasena
     })
     print("\n¡Registro exitoso!")
     print("Se ha enviado un correo de verificación a:", correo)
     print("Revisa tu bandeja de entrada o carpeta de spam.")
     except Exception as error:
        print("\nOcurrió un error al registrar:", error)

        
        