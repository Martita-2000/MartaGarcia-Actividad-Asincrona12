import tkinter as tk

#......Crear ventana.......
ventana = tk.Tk()
ventana.title("Actividad Asincrona 12 (Marta Garcia)")

#..........Tamaño de ventana.......
ancho = 400
alto = 300

#.......Obtener tamaño de pantalla........
pantalla_ancho = ventana.winfo_screenwidth()
pantalla_alto = ventana.winfo_screenheight()

#......Calcular posición para centrar........
x = int((pantalla_ancho / 2) - (ancho / 2))
y = int((pantalla_alto / 2) - (alto / 2))

#.........Aplicar tamaño y posición.........
ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

#.....Color de fondo.......
ventana.configure(bg="pink")

#.......Texto......
mensaje = tk.Label(
    ventana,
    text="Hola Mundo",
    font=("Arial", 22),
    bg="pink",
    fg="red"
)

mensaje.pack(pady=80)

#.......Botón salir...........
boton_salir = tk.Button(
    ventana,
    text="Salir",
    font=("Arial", 14),
    bg="red",
    fg="white",
    command=ventana.destroy
)

boton_salir.pack(pady=5)

#........Mostrar ventana........
ventana.mainloop()