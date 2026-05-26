import tkinter as tk
from langdetect import detect

IDIOMAS = {
    'es': 'Español',
    'en': 'Inglés',
    'fr': 'Francés',
    'de': 'Alemán',
    'pt': 'Portugués',
    'it': 'Italiano',
    'ja': 'Japonés',
    'zh-cn': 'Chino',
    'ar': 'Árabe',
    'ru': 'Ruso'
}

def detectar_idioma():
    texto = entrada.get("1.0", tk.END).strip()
    if not texto:
        resultado.config(text="Escribí algún texto primero.")
        return
    codigo = detect(texto)
    idioma = IDIOMAS.get(codigo, f"Idioma desconocido ({codigo})")
    resultado.config(text=f"Idioma detectado: {idioma}")

ventana = tk.Tk()
ventana.title("Detector de Idioma")
ventana.geometry("400x300")

tk.Label(ventana, text="Ingresá tu texto:").pack(pady=10)
entrada = tk.Text(ventana, height=6, width=45)
entrada.pack()

tk.Button(ventana, text="Detectar idioma", command=detectar_idioma).pack(pady=10)
resultado = tk.Label(ventana, text="", font=("Arial", 12))
resultado.pack()

ventana.mainloop()