import tkinter as tk 
from tkinter import scrolledtext
import wikipedia


wikipedia.set_lang("es")


def responder_con_wikipedia():
    pregunta = entrada_pregunta.get()
    if pregunta.strip() == "":
        mostrar_respuesta("Por favor, escribe algo para buscar")
        return
    
    try:
        resultados = wikipedia.search(pregunta)
        if not resultados:
            mostrar_respuesta("No se encontró nada en Wikipedia :(")
            return 
        
        resumen = wikipedia.summary(resultados[0], sentences=3)
        mostrar_respuesta(resumen)
    
    except wikipedia.exceptions.DisambiguationsError as e:
        return f"La pregunta es ambigua.Ejemplos: {e.options[:5]}"
    except wikipedia.exceptions.PageError:
        return "No encontré una página en Wikipedia"
    except Exception as e:
        return f"Error: {str(e)}"
    
    

def mostrar_respuesta(texto):
    area_respuesta.config(state=tk.NORMAL)
    area_respuesta.delete(1.0, tk.END)
    area_respuesta.insert(tk.END, texto)
    area_respuesta.config(state=tk.DISABLED)

ventana = tk.Tk()
ventana.title("Asistente Wikipedia")
ventana.geometry("500x400")


tk.Label(ventana, text="Escribre: ", font=("Arial", 12)).pack(pady=5)


entrada_pregunta = tk.Entry(ventana, width=50, font=("Arial",12))
entrada_pregunta.pack(pady=5)


btn_buscar = tk.Button(ventana, text="Buscar", command=responder_con_wikipedia, font=("Arial", 10))
btn_buscar.pack(pady=5)


area_respuesta = scrolledtext.ScrolledText(ventana, wrap=tk.WORD, width=60, height=15, font=("Arial",10))
area_respuesta.pack(pady=5)
area_respuesta.config(state=tk.DISABLED)

ventana.mainloop()
