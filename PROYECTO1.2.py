import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
from tkinter import ttk
from tkinter import filedialog
from datetime import datetime
import os
cred = credentials.Certificate(r"D:\Javier4B\contraseñabasededatos.json")
if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

db = firestore.client()


USUARIO = "javier"

datos_cotizacion = {}
facturas = [
    {"numero": 1, "fecha": "01/01/2025", "monto": 450},
    {"numero": 2, "fecha": "05/01/2025", "monto": 600},
    {"numero": 3, "fecha": "10/01/2025", "monto": 300},
    {"numero": 4, "fecha": "15/01/2025", "monto": 900},
    {"numero": 5, "fecha": "20/01/2025", "monto": 750},
]

def cargar_imagen(ruta, tamaño):
    img = Image.open(ruta)
    img = img.resize(tamaño)
    return ImageTk.PhotoImage(img)

def crear_marco_superior(ventana):
    frame_superior = tk.Frame(ventana, bg="black")
    frame_superior.grid(row=0, column=0, columnspan=2, pady=10)

    img_logo = cargar_imagen("C:/Users/alema/Downloads/imagenesproyecto/LOGO.jpeg", (100, 100))
    label_img = tk.Label(frame_superior, image=img_logo, bg="black")
    label_img.image = img_logo
    label_img.grid(row=0, column=0, rowspan=2, padx=20)
  

    label_titulo = tk.Label(frame_superior, text="ZONA SPORT FIT GYM", font=("Impact", 20), bg="red")
    label_titulo.grid(row=0, column=1, sticky="w")

    label_subtitulo = tk.Label(frame_superior, text="SALUD Y FIGURA", font=("Impact", 14), bg="red")
    label_subtitulo.grid(row=1, column=1, sticky="w")

def crear_imagenes_inferiores(ventana):
    img_izq = cargar_imagen("C:/Users/alema/Downloads/imagenesproyecto/COPY.webp", (90, 90))
    label_izq = tk.Label(ventana, image=img_izq, bg="black")
    label_izq.image = img_izq
    label_izq.place(x=0, rely=1.0, anchor="sw")

    img_der = cargar_imagen("C:/Users/alema/Downloads/imagenesproyecto/LOGOS.png", (100, 60))
    label_der = tk.Label(ventana, image=img_der, bg="black")
    label_der.image = img_der
    label_der.place(relx=1.0, rely=1.0, anchor="se")

def limpiar_ventana(ventana):
    for widget in ventana.winfo_children():
        widget.destroy()

def crear_botones(ventana, botones_habilitados):
    frame_botones = tk.Frame(ventana)
    frame_botones.grid(row=2, column=0, columnspan=2)
    ventana.grid_columnconfigure(0, weight=1)
    ventana.grid_columnconfigure(1, weight=1)
    style = ttk.Style()
    style.theme_use("default")

    style.configure("BotonNegro.TButton",
                background="black",
                foreground="white",
                font=("Arial", 10, "bold"))

    style.map("BotonNegro.TButton",
                background=[("active", "#333333")])

    b1 = ttk.Button(frame_botones, text="Login", style="BotonNegro.TButton", command=lambda: mostrar_ventana1(ventana))
    b2 = ttk.Button(frame_botones, text="Inicio", style="BotonNegro.TButton", command=lambda: mostrar_ventana2(ventana))
    b3 = ttk.Button(frame_botones, text="Comentarios", style="BotonNegro.TButton", command=lambda: mostrar_ventana3(ventana))
    b4 = ttk.Button(frame_botones, text="Registro de usuarios", style="BotonNegro.TButton", command=lambda: mostrar_ventana4(ventana))
    b5 = ttk.Button(frame_botones, text="Registro de comidas de U.", style="BotonNegro.TButton", command=lambda: mostrar_ventana5(ventana))
    b6 = ttk.Button(frame_botones, text="Productos", style="BotonNegro.TButton", command=lambda: mostrar_ventana6(ventana))
    b7 = ttk.Button(frame_botones, text="Registro de maquinas", style="BotonNegro.TButton", command=lambda: mostrar_ventana7(ventana))
    b8 = ttk.Button(frame_botones, text="Registro de progreso de U.", style="BotonNegro.TButton", command=lambda: mostrar_ventana8(ventana))
    b9 = ttk.Button(frame_botones, text="Perfil", style="BotonNegro.TButton", command=lambda: mostrar_ventana9(ventana))

    b1.grid(row=0, column=0, padx=0)
    b2.grid(row=0, column=1, padx=0)
    b3.grid(row=0, column=2, padx=0)
    b4.grid(row=0, column=3, padx=0)
    b5.grid(row=0, column=4, padx=0)
    b6.grid(row=0, column=5, padx=0)
    b7.grid(row=0, column=6, padx=0)
    b8.grid(row=0, column=7, padx=0)
    b9.grid(row=0, column=8, padx=0)

    for i, habilitado in enumerate(botones_habilitados):
        if not habilitado:
            frame_botones.grid_slaves(row=0, column=i)[0].config(state="disabled")

    return [b1, b2, b3, b4, b5, b6, b7, b8]

def mostrar_ventana1(ventana=None):
    if ventana is None:
        ventana = tk.Tk()
        ventana.title("Ventana 1 - Login")
        ventana.state("zoomed")
        ventana.configure(bg="black")
        global CONTRASENA
        CONTRASENA = tk.StringVar(value="123")
    else:
        limpiar_ventana(ventana)

    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)

    botones = crear_botones(ventana, [True, False, False, False, False, False, False, False, False])
    frame_login = tk.Frame(ventana, bg="RED")
    frame_login.grid(row=3, column=0, columnspan=2, pady=20)

    tk.Label(frame_login, text="Usuario:", bg="red", font=("Impact" , 15)).grid(row=0, column=0, padx=5, pady=5)
    usuario_entry = ttk.Entry(frame_login)
    usuario_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(frame_login, text="Contraseña:", bg="red", font=("Impact" , 15)).grid(row=1, column=0, padx=5, pady=5)
    contrasena_entry = ttk.Entry(frame_login, show="*")
    contrasena_entry.grid(row=1, column=1, padx=5, pady=5)

    def validar_login():
        usuario_input = usuario_entry.get().strip()
        contrasena_input = contrasena_entry.get().strip()

        doc_ref = db.collection("CONTRASEÑA").document("contraseña")
        doc = doc_ref.get()

        if not doc.exists:
            messagebox.showerror("Error", "No existe el documento en la base de datos")
            return

        data = doc.to_dict()

        usuario_db = data.get("usuario")
        contrasena_db = data.get("contraseña")

        if usuario_input == usuario_db and contrasena_input == contrasena_db:
            messagebox.showinfo("Éxito", "Login correcto")
            for b in botones:
                b.config(state="normal")
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    tk.Button(frame_login, text="Iniciar sesión", command=validar_login, bg="YELLOW").grid(row=2, column=0, columnspan=2, pady=10)

    label_olvido = tk.Label(frame_login, text="¿Olvidaste tu contraseña?", font=("Impact", 15), bg="red")
    label_olvido.grid(row=3, column=0, columnspan=2, pady=5)

    def recuperar_contrasena():
        messagebox.showinfo("Recuperar contraseña", "Por favor contacta al administrador para restablecer tu contraseña al numero: 2213753278")
    tk.Button(frame_login, text="Recuperar", command=recuperar_contrasena, bg="YELLOW").grid(row=4, column=0, columnspan=2, pady=5)
    ventana.mainloop()

def mostrar_ventana2(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True, True, True, True, True, True, True, True, True])

    tk.Label(ventana, text="Inicio", font=("Impact", 20), bg="black", fg="white").grid(row=4, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="Visión:", font=("Impact", 12), bg="black", fg="white").grid(row=5, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="Ayudar a mas personas a mejorar su fisico y lograr mejorar tanto su salud como su bolsillo", font=("Impact", 12), bg="black", fg="white").grid(row=6, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="Misión:", font=("Impact", 12), bg="black", fg="white").grid(row=7, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="Crear en ti una fuerza tanto mental como fisica para que puedas lograr todos tus objetivos", font=("Impact", 12), bg="black", fg="white").grid(row=8, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="Ubicación: Calle tepetitlan, Lomas del sur, Puebla", font=("Impact", 12), bg="black", fg="white").grid(row=9, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="Logros de la empresa:", font=("Impact", 12), bg="black", fg="white").grid(row=10, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="-Ser de los mejores gimnasios de la zona", font=("Impact", 12), bg="black", fg="white").grid(row=11, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="-Buenas criticas hacia el gimnasio", font=("Impact", 12), bg="black", fg="white").grid(row=12, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="-Contar con una buena cantidad de equipos", font=("Impact", 12), bg="black", fg="white").grid(row=13, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="-Evitar un gasto fuerte al bolsillo de los clientes", font=("Impact", 12), bg="black", fg="white").grid(row=14, column=0, columnspan=3, padx=50, pady=10)


def mostrar_ventana3(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True]*9)

    frame = tk.Frame(ventana, bg="black")
    frame.grid(row=3, column=0, columnspan=2, pady=20)

    tk.Label(frame, text="Formulario de Contacto",
             font=("Impact", 12),
             bg="black", fg="white").grid(row=0, column=0, columnspan=2, pady=10)


    tk.Label(frame, text="Comentario:",
             font=("Impact", 12),
             bg="black", fg="white").grid(row=1, column=0, sticky="w")

    caja_texto = tk.Text(frame, width=50, height=8,
                         font=("Impact", 12))
    caja_texto.grid(row=2, column=0, columnspan=2, pady=10)

    
    ruta_imagen = {"ruta": ""}

    def seleccionar_imagen():
        archivo = filedialog.askopenfilename(
            filetypes=[("Imagenes", "*.png *.jpg *.jpeg *.webp")]
        )
        if archivo:
            ruta_imagen["ruta"] = archivo
            label_imagen.config(text="Imagen seleccionada ✔")
            img = Image.open(archivo)
            img = img.resize((150, 150))  # tamaño preview
            img_tk = ImageTk.PhotoImage(img)
            label_preview.config(image=img_tk)
            label_preview.image = img_tk 

    tk.Button(frame, text="Subir imagen",
              font=("Impact", 12),
              bg="yellow",
              command=seleccionar_imagen).grid(row=3, column=0, pady=10)

    label_imagen = tk.Label(frame, text="Ninguna imagen",
                            font=("Impact", 12),
                            bg="black", fg="white")
    label_imagen.grid(row=3, column=1)

    # 🚀 Guardar en Firebase
    def enviar():
        comentario = caja_texto.get("1.0", "end").strip()

        if comentario == "":
            messagebox.showerror("Error", "Escribe un comentario")
            return

        db.collection("COMENTARIOS").add({
            "comentario": comentario,
            "imagen": ruta_imagen["ruta"],
            "fecha": datetime.now()
        })

        messagebox.showinfo("Éxito", "Comentario enviado")

        caja_texto.delete("1.0", "end")
        label_imagen.config(text="Ninguna imagen")
        ruta_imagen["ruta"] = ""

    tk.Button(frame, text="Enviar",
              font=("Impact", 12),
              bg="red", fg="white",
              command=enviar).grid(row=4, column=0, columnspan=2, pady=10)
    label_preview = tk.Label(frame, bg="black")
    label_preview.grid(row=5, column=0, columnspan=2, pady=10)


    

def mostrar_ventana4(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True, True, True, True, True, True, True, True, True])

    ruta_imagen = {"ruta": ""}

    # ======================================================
    # FRAME PRINCIPAL
    # ======================================================

    frame = tk.Frame(ventana, bg="black", width=1200,
    height=500)
    frame.grid(row=3, column=0, columnspan=2, pady=5)

    tk.Label(frame,
             text="REGISTRO DE USUARIOS",
             font=("Impact", 18),
             bg="black",
             fg="white").grid(row=0, column=0, columnspan=6, pady=10)

    # ======================================================
    # CAMPOS
    # ======================================================

    tk.Label(frame, text="Nombre:",
             font=("Impact", 12),
             bg="black",
             fg="white").grid(row=1, column=0, padx=5, pady=5)

    caja_nombre = tk.Entry(frame, width=18)
    caja_nombre.grid(row=1, column=1)

    tk.Label(frame, text="Telefono:",
             font=("Impact", 12),
             bg="black",
             fg="white").grid(row=1, column=2, padx=5)

    caja_telefono = tk.Entry(frame, width=18)
    caja_telefono.grid(row=1, column=3)

    tk.Label(frame, text="Edad:",
             font=("Impact", 12),
             bg="black",
             fg="white").grid(row=2, column=0, padx=5)

    caja_edad = tk.Entry(frame, width=18)
    caja_edad.grid(row=2, column=1)

    tk.Label(frame, text="Fecha:",
             font=("Impact", 12),
             bg="black",
             fg="white").grid(row=2, column=2, padx=5)

    caja_fecha = tk.Entry(frame, width=18)
    caja_fecha.grid(row=2, column=3)

    caja_fecha.insert(0, datetime.now().strftime("%d/%m/%Y"))

    # ======================================================
    # IMAGEN
    # ======================================================

    label_imagen = tk.Label(frame, bg="black")
    label_imagen.grid(row=1, column=4, rowspan=3, padx=10)

    def seleccionar_imagen():

        archivo = filedialog.askopenfilename(
            filetypes=[("Imagenes", "*.png *.jpg *.jpeg *.webp")]
        )

        if archivo:

            ruta_imagen["ruta"] = archivo

            img = Image.open(archivo)
            img = img.resize((90, 90))

            img_tk = ImageTk.PhotoImage(img)

            label_imagen.config(image=img_tk)
            label_imagen.image = img_tk

    # ======================================================
    # GENERAR MATRICULA
    # ======================================================

    def generar_matricula():

        docs = db.collection("USUARIOS_GYM").stream()

        numeros = []

        for doc in docs:

            data = doc.to_dict()

            matricula = data.get("matricula", "")

            if matricula.startswith("USER-"):

                try:
                    numero = int(matricula.split("-")[1])
                    numeros.append(numero)

                except:
                    pass

        siguiente = 1 if len(numeros) == 0 else max(numeros) + 1

        return f"USER-{siguiente:03d}"

    # ======================================================
    # GUARDAR
    # ======================================================

    def guardar_usuario():

        nombre = caja_nombre.get().strip()
        telefono = caja_telefono.get().strip()
        edad_texto = caja_edad.get().strip()
        fecha = caja_fecha.get().strip()

        # ---------------- VALIDAR ----------------

        if nombre == "" or telefono == "" or edad_texto == "" or fecha == "":
            messagebox.showerror("Error", "Completa todos los campos")
            return

        if not telefono.isdigit():
            messagebox.showerror("Error", "Telefono invalido")
            return

        if len(telefono) != 10:
            messagebox.showerror("Error", "Telefono de 10 digitos")
            return

        try:
            edad = int(edad_texto)

        except:
            messagebox.showerror("Error", "Edad invalida")
            return

        if edad < 12:
            messagebox.showwarning(
                "Acceso denegado",
                "No se permiten menores de 12 años"
            )
            return

        # ---------------- TELEFONO DUPLICADO ----------------

        docs = db.collection("USUARIOS_GYM").stream()

        for doc in docs:

            data = doc.to_dict()

            if data.get("telefono") == telefono:

                messagebox.showerror(
                    "Error",
                    "Ese telefono ya existe"
                )
                return

        # ---------------- MATRICULA ----------------

        matricula = generar_matricula()

        datos = {
            "matricula": matricula,
            "nombre": nombre,
            "telefono": telefono,
            "edad": edad,
            "fecha_registro": fecha,
            "imagen": ruta_imagen["ruta"]
        }

        db.collection("USUARIOS_GYM").document(matricula).set(datos)

        messagebox.showinfo(
            "Exito",
            f"Usuario guardado\nMatricula: {matricula}"
        )

        # ---------------- LIMPIAR ----------------

        caja_nombre.delete(0, tk.END)
        caja_telefono.delete(0, tk.END)
        caja_edad.delete(0, tk.END)

        caja_fecha.delete(0, tk.END)
        caja_fecha.insert(0, datetime.now().strftime("%d/%m/%Y"))

        label_imagen.config(image="")

        ruta_imagen["ruta"] = ""

    # ======================================================
    # MOSTRAR
    # ======================================================

    def mostrar_usuarios():

        for widget in frame_resultados.winfo_children():
            widget.destroy()

        docs = db.collection("USUARIOS_GYM").stream()

        for doc in docs:

            data = doc.to_dict()

            contenedor = tk.Frame(frame_resultados,
                                  bg="#1a1a1a",
                                  bd=1,
                                  relief="solid")

            contenedor.pack(fill="x", padx=3, pady=3)

            ruta = data.get("imagen")

            if ruta and os.path.exists(ruta):

                img = Image.open(ruta)
                img = img.resize((150, 150))

                img_tk = ImageTk.PhotoImage(img)

                lbl_img = tk.Label(contenedor,
                                   image=img_tk,
                                   bg="#1a1a1a")

                lbl_img.image = img_tk

            else:

                lbl_img = tk.Label(contenedor,
                                   width=8,
                                   height=4,
                                   bg="#1a1a1a")

            lbl_img.pack(side="left", padx=5, pady=5)

            texto = (
                f"Matricula: {data.get('matricula')}     "
                f"Nombre: {data.get('nombre')}     "
                f"Telefono: {data.get('telefono')}     "
                f"Edad: {data.get('edad')}     "
                f"Fecha: {data.get('fecha_registro')}"
            )

            tk.Label(contenedor,
                     text=texto,
                     font=("Arial", 10),
                     bg="#1a1a1a",
                     fg="white").pack(side="left", padx=5)

    # ======================================================
    # BORRAR
    # ======================================================

    def borrar_usuario():

        matricula = caja_operaciones.get().strip()

        if matricula == "":
            messagebox.showerror(
                "Error",
                "Ingresa una matricula"
            )
            return

        doc_ref = db.collection("USUARIOS_GYM").document(matricula)

        if not doc_ref.get().exists:
            messagebox.showerror(
                "Error",
                "Usuario no encontrado"
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Deseas eliminar este usuario?"
        )

        if confirmar:

            doc_ref.delete()

            messagebox.showinfo(
                "Eliminado",
                "Usuario eliminado"
            )

            caja_operaciones.delete(0, tk.END)

    # ======================================================
    # MODIFICAR
    # ======================================================

    def modificar_usuario():

        matricula_original = caja_operaciones.get().strip()

        if matricula_original == "":
            messagebox.showerror(
                "Error",
                "Ingresa una matricula"
            )
            return

        doc_ref = db.collection("USUARIOS_GYM").document(matricula_original)

        doc = doc_ref.get()

        if not doc.exists:
            messagebox.showerror(
                "Error",
                "Usuario no encontrado"
            )
            return

        data = doc.to_dict()

        ventana_editar = tk.Toplevel(ventana)
        ventana_editar.title("Modificar Usuario")
        ventana_editar.geometry("400x450")
        ventana_editar.configure(bg="black")

        nueva_ruta = data.get("imagen", "")

        # ---------------- MATRICULA ----------------

        tk.Label(ventana_editar,
                 text=f"Matricula: {data.get('matricula')}",
                 font=("Impact", 14),
                 bg="black",
                 fg="yellow").pack(pady=5)

        # ---------------- NOMBRE ----------------

        tk.Label(ventana_editar,
                 text="Nombre",
                 bg="black",
                 fg="white").pack()

        entry_nombre = tk.Entry(ventana_editar, width=25)
        entry_nombre.pack()
        entry_nombre.insert(0, data.get("nombre"))

        # ---------------- TELEFONO ----------------

        tk.Label(ventana_editar,
                 text="Telefono",
                 bg="black",
                 fg="white").pack()

        entry_telefono = tk.Entry(ventana_editar, width=25)
        entry_telefono.pack()
        entry_telefono.insert(0, data.get("telefono"))

        # ---------------- EDAD ----------------

        tk.Label(ventana_editar,
                 text="Edad",
                 bg="black",
                 fg="white").pack()

        entry_edad = tk.Entry(ventana_editar, width=25)
        entry_edad.pack()
        entry_edad.insert(0, data.get("edad"))

        # ---------------- FECHA ----------------

        tk.Label(ventana_editar,
                 text="Fecha Registro",
                 bg="black",
                 fg="white").pack()

        entry_fecha = tk.Entry(ventana_editar, width=25)
        entry_fecha.pack()
        entry_fecha.insert(0, data.get("fecha_registro"))

        # ---------------- IMAGEN ----------------

        label_img_edit = tk.Label(ventana_editar, bg="black")
        label_img_edit.pack(pady=10)

        def mostrar_imagen(ruta):

            if ruta and os.path.exists(ruta):

                img = Image.open(ruta)
                img = img.resize((90, 90))

                img_tk = ImageTk.PhotoImage(img)

                label_img_edit.config(image=img_tk)
                label_img_edit.image = img_tk

        mostrar_imagen(nueva_ruta)

        # ======================================================
        # CAMBIAR IMAGEN
        # ======================================================

        def cambiar_imagen():

            nonlocal nueva_ruta

            ruta = filedialog.askopenfilename(
                parent=ventana_editar,
                filetypes=[("Imagenes", "*.png *.jpg *.jpeg *.webp")]
            )

            if ruta:

                nueva_ruta = ruta

                mostrar_imagen(nueva_ruta)

                ventana_editar.lift()
                ventana_editar.focus_force()

        tk.Button(ventana_editar,
                  text="Cambiar Imagen",
                  bg="yellow",
                  command=cambiar_imagen).pack(pady=5)

        # ======================================================
        # GUARDAR CAMBIOS
        # ======================================================

        def guardar_cambios():

            nuevo_nombre = entry_nombre.get().strip()
            nuevo_telefono = entry_telefono.get().strip()
            nueva_edad_texto = entry_edad.get().strip()
            nueva_fecha = entry_fecha.get().strip()

            if nuevo_nombre == "" or nuevo_telefono == "" or nueva_edad_texto == "":
                messagebox.showerror(
                    "Error",
                    "Completa todos los campos"
                )
                return

            if not nuevo_telefono.isdigit():
                messagebox.showerror(
                    "Error",
                    "Telefono invalido"
                )
                return

            try:
                nueva_edad = int(nueva_edad_texto)

            except:
                messagebox.showerror(
                    "Error",
                    "Edad invalida"
                )
                return

            if nueva_edad < 12:
                messagebox.showerror(
                    "Error",
                    "No se permiten menores de 12 años"
                )
                return

            # ---------------- VALIDAR TELEFONO DUPLICADO ----------------

            docs = db.collection("USUARIOS_GYM").stream()

            for usuario in docs:

                info = usuario.to_dict()

                if info.get("telefono") == nuevo_telefono and usuario.id != matricula_original:

                    messagebox.showerror(
                        "Error",
                        "Ese telefono ya existe"
                    )
                    return

            nuevos_datos = {
                "matricula": matricula_original,
                "nombre": nuevo_nombre,
                "telefono": nuevo_telefono,
                "edad": nueva_edad,
                "fecha_registro": nueva_fecha,
                "imagen": nueva_ruta
            }

            doc_ref.update(nuevos_datos)

            messagebox.showinfo(
                "Exito",
                "Usuario modificado correctamente"
            )

            ventana_editar.destroy()

        tk.Button(ventana_editar,
                  text="Guardar Cambios",
                  bg="green",
                  fg="white",
                  command=guardar_cambios).pack(pady=10)

    # ======================================================
    # BOTONES
    # ======================================================

    tk.Button(frame,
              text="Imagen",
              bg="yellow",
              command=seleccionar_imagen).grid(row=1, column=5)

    tk.Button(frame,
              text="Guardar",
              bg="green",
              fg="white",
              command=guardar_usuario).grid(row=3, column=1, pady=10)

    tk.Button(frame,
              text="Mostrar",
              bg="blue",
              fg="white",
              command=mostrar_usuarios).grid(row=3, column=2)

    # ======================================================
    # OPERACIONES
    # ======================================================

    tk.Label(frame,
             text="Matricula:",
             font=("Impact", 12),
             bg="black",
             fg="white").grid(row=4, column=0, pady=5)

    caja_operaciones = tk.Entry(frame, width=18)
    caja_operaciones.grid(row=4, column=1)

    tk.Button(frame,
              text="Modificar",
              bg="orange",
              command=modificar_usuario).grid(row=4, column=2)

    tk.Button(frame,
              text="Borrar",
              bg="red",
              fg="white",
              command=borrar_usuario).grid(row=4, column=3)

    # ======================================================
    # RESULTADOS
    # ======================================================

    frame_scroll = tk.Frame(ventana, bg="black")
    frame_scroll.grid(row=5, column=0, columnspan=2, pady=5)

    canvas = tk.Canvas(frame_scroll,
                       bg="black",
                       width=1000,
                       height=350,
                       highlightthickness=0)

    scrollbar = tk.Scrollbar(frame_scroll,
                             orient="vertical",
                             command=canvas.yview)

    frame_resultados = tk.Frame(canvas, bg="black")

    frame_resultados.bind(
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window((0, 0),
                         window=frame_resultados,
                         anchor="nw")

    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left")

    scrollbar.pack(side="right", fill="y")

def mostrar_ventana5(ventana):

    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True]*9)

    # ======================================================
    # FRAME PRINCIPAL
    # ======================================================

    frame = tk.Frame(ventana, bg="black")
    frame.grid(row=3, column=0, columnspan=2, pady=10)

    tk.Label(
        frame,
        text="REGISTRO DE COMIDAS",
        font=("Impact", 20),
        bg="black",
        fg="white"
    ).grid(row=0, column=0, columnspan=6, pady=10)

    # ======================================================
    # MATRICULA
    # ======================================================

    tk.Label(
        frame,
        text="Matricula:",
        font=("Impact", 13),
        bg="black",
        fg="white"
    ).grid(row=1, column=0, padx=8, pady=8)

    caja_matricula = tk.Entry(
        frame,
        width=18,
        font=("Arial", 11)
    )

    caja_matricula.grid(row=1, column=1)

    # ======================================================
    # COMIDAS POR DIA
    # ======================================================

    tk.Label(
        frame,
        text="Comidas por dia:",
        font=("Impact", 13),
        bg="black",
        fg="white"
    ).grid(row=1, column=2, padx=8)

    combo_comidas = ttk.Combobox(
        frame,
        values=["1", "2", "3", "4", "5"],
        width=15,
        font=("Arial", 11),
        state="readonly"
    )

    combo_comidas.grid(row=1, column=3)

    # ======================================================
    # CANTIDAD
    # ======================================================

    tk.Label(
        frame,
        text="Cantidad (g):",
        font=("Impact", 13),
        bg="black",
        fg="white"
    ).grid(row=2, column=0, padx=8, pady=8)

    caja_gramos = tk.Entry(
        frame,
        width=18,
        font=("Arial", 11)
    )

    caja_gramos.grid(row=2, column=1)

    # ======================================================
    # TIPO COMIDA
    # ======================================================

    tk.Label(
        frame,
        text="Tipo comida:",
        font=("Impact", 13),
        bg="black",
        fg="white"
    ).grid(row=2, column=2, padx=8)

    caja_tipo = tk.Entry(
        frame,
        width=18,
        font=("Arial", 11)
    )

    caja_tipo.grid(row=2, column=3)

    # ======================================================
    # HORAS
    # ======================================================

    tk.Label(
        frame,
        text="Cada cuantas horas:",
        font=("Impact", 13),
        bg="black",
        fg="white"
    ).grid(row=3, column=0, padx=8, pady=8)

    combo_horas = ttk.Combobox(
        frame,
        values=["1", "2", "3", "4", "5", "6", "7", "8"],
        width=15,
        font=("Arial", 11),
        state="readonly"
    )

    combo_horas.grid(row=3, column=1)

    # ======================================================
    # DIAS
    # ======================================================

    tk.Label(
        frame,
        text="Dias:",
        font=("Impact", 13),
        bg="black",
        fg="white"
    ).grid(row=1, column=4, padx=10)

    lista_dias = tk.Listbox(
        frame,
        selectmode="multiple",
        height=7,
        width=12,
        font=("Arial", 10),
        exportselection=False
    )

    dias = [
        "Lunes",
        "Martes",
        "Miercoles",
        "Jueves",
        "Viernes",
        "Sabado",
        "Domingo"
    ]

    for dia in dias:
        lista_dias.insert(tk.END, dia)

    lista_dias.grid(
        row=1,
        column=5,
        rowspan=4,
        padx=5,
        pady=5
    )

    # ======================================================
    # GUARDAR
    # ======================================================

    def guardar_comida():

        matricula = caja_matricula.get().strip()
        comidas_dia = combo_comidas.get()
        gramos = caja_gramos.get().strip()
        tipo = caja_tipo.get().strip()
        horas = combo_horas.get()

        seleccionados = lista_dias.curselection()

        if (matricula == "" or comidas_dia == "" or
            gramos == "" or tipo == "" or horas == ""):

            messagebox.showerror(
                "Error",
                "Completa todos los campos"
            )
            return

        if len(seleccionados) == 0:

            messagebox.showerror(
                "Error",
                "Selecciona minimo un dia"
            )
            return

        # ======================================================
        # VALIDAR MATRICULA
        # ======================================================

        usuario_ref = db.collection(
            "USUARIOS_GYM"
        ).document(matricula)

        if not usuario_ref.get().exists:

            messagebox.showerror(
                "Error",
                "La matricula no existe"
            )
            return

        # ======================================================
        # VALIDAR GRAMOS
        # ======================================================

        try:
            gramos_num = int(gramos)

        except:

            messagebox.showerror(
                "Error",
                "Cantidad invalida"
            )
            return

        if gramos_num <= 0:

            messagebox.showerror(
                "Error",
                "Los gramos deben ser mayores a 0"
            )
            return

        # ======================================================
        # DIAS
        # ======================================================

        dias_seleccionados = []

        for i in seleccionados:

            dias_seleccionados.append(
                lista_dias.get(i)
            )

        # ======================================================
        # DATOS
        # ======================================================

        datos = {
            "matricula": matricula,
            "comidas_dia": comidas_dia,
            "gramos": gramos_num,
            "tipo_comida": tipo,
            "cada_horas": horas,
            "dias": dias_seleccionados
        }

        db.collection(
            "COMIDAS_GYM"
        ).add(datos)

        messagebox.showinfo(
            "Exito",
            "Comida registrada"
        )

        caja_matricula.delete(0, tk.END)
        combo_comidas.set("")
        caja_gramos.delete(0, tk.END)
        caja_tipo.delete(0, tk.END)
        combo_horas.set("")

        lista_dias.selection_clear(0, tk.END)

    # ======================================================
    # MOSTRAR
    # ======================================================

    def mostrar_comidas():

        for widget in frame_resultados.winfo_children():
            widget.destroy()

        docs = db.collection(
            "COMIDAS_GYM"
        ).stream()

        for doc in docs:

            data = doc.to_dict()

            contenedor = tk.Frame(
                frame_resultados,
                bg="#1a1a1a",
                bd=1,
                relief="solid"
            )

            contenedor.pack(
                fill="x",
                padx=5,
                pady=5
            )

            # ======================================================
            # BUSCAR IMAGEN
            # ======================================================

            matricula = data.get("matricula")

            usuario_ref = db.collection(
                "USUARIOS_GYM"
            ).document(matricula).get()

            ruta_imagen = ""

            if usuario_ref.exists:

                datos_usuario = usuario_ref.to_dict()

                ruta_imagen = datos_usuario.get(
                    "imagen",
                    ""
                )

            # ======================================================
            # MOSTRAR IMAGEN
            # ======================================================

            if ruta_imagen and os.path.exists(ruta_imagen):

                img = Image.open(ruta_imagen)

                img = img.resize((80, 80))

                img_tk = ImageTk.PhotoImage(img)

                lbl_img = tk.Label(
                    contenedor,
                    image=img_tk,
                    bg="#1a1a1a"
                )

                lbl_img.image = img_tk

            else:

                lbl_img = tk.Label(
                    contenedor,
                    width=10,
                    height=5,
                    bg="#1a1a1a"
                )

            lbl_img.pack(
                side="left",
                padx=10,
                pady=10
            )

            # ======================================================
            # TEXTO
            # ======================================================

            texto = (
                f"Matricula: {data.get('matricula')}\n"
                f"Comidas por dia: {data.get('comidas_dia')}\n"
                f"Cantidad: {data.get('gramos')} gramos\n"
                f"Tipo: {data.get('tipo_comida')}\n"
                f"Cada: {data.get('cada_horas')} horas\n"
                f"Dias: {', '.join(data.get('dias', []))}"
            )

            tk.Label(
                contenedor,
                text=texto,
                font=("Arial", 11, "bold"),
                bg="#1a1a1a",
                fg="white",
                justify="left"
            ).pack(
                side="left",
                padx=10
            )

    # ======================================================
    # BORRAR
    # ======================================================

    def borrar_comida():

        matricula = caja_operaciones.get().strip()

        if matricula == "":

            messagebox.showerror(
                "Error",
                "Ingresa una matricula"
            )
            return

        docs = db.collection(
            "COMIDAS_GYM"
        ).stream()

        encontrado = False

        for doc in docs:

            data = doc.to_dict()

            if data.get("matricula") == matricula:

                encontrado = True

                db.collection(
                    "COMIDAS_GYM"
                ).document(doc.id).delete()

        if encontrado:

            messagebox.showinfo(
                "Eliminado",
                "Comidas eliminadas"
            )

        else:

            messagebox.showerror(
                "Error",
                "No se encontraron registros"
            )

    # ======================================================
    # MODIFICAR
    # ======================================================

    def modificar_comida():

        matricula = caja_operaciones.get().strip()

        if matricula == "":

            messagebox.showerror(
                "Error",
                "Ingresa una matricula"
            )
            return

        docs = db.collection(
            "COMIDAS_GYM"
        ).stream()

        documento = None
        datos = None

        for doc in docs:

            data = doc.to_dict()

            if data.get("matricula") == matricula:

                documento = doc.id
                datos = data
                break

        if datos is None:

            messagebox.showerror(
                "Error",
                "No existe registro"
            )
            return

        ventana_editar = tk.Toplevel(ventana)

        ventana_editar.title("Modificar comida")

        ventana_editar.geometry("450x500")

        ventana_editar.configure(bg="black")

        tk.Label(
            ventana_editar,
            text=f"Matricula: {datos.get('matricula')}",
            font=("Impact", 15),
            bg="black",
            fg="yellow"
        ).pack(pady=10)

        # ======================================================
        # COMIDAS
        # ======================================================

        tk.Label(
            ventana_editar,
            text="Comidas por dia",
            bg="black",
            fg="white"
        ).pack()

        entry_comidas = ttk.Combobox(
            ventana_editar,
            values=["1", "2", "3", "4", "5"],
            state="readonly"
        )

        entry_comidas.pack(pady=5)

        entry_comidas.set(
            datos.get("comidas_dia")
        )

        # ======================================================
        # GRAMOS
        # ======================================================

        tk.Label(
            ventana_editar,
            text="Cantidad gramos",
            bg="black",
            fg="white"
        ).pack()

        entry_gramos = tk.Entry(ventana_editar)

        entry_gramos.pack(pady=5)

        entry_gramos.insert(
            0,
            datos.get("gramos")
        )

        # ======================================================
        # TIPO
        # ======================================================

        tk.Label(
            ventana_editar,
            text="Tipo comida",
            bg="black",
            fg="white"
        ).pack()

        entry_tipo = tk.Entry(
            ventana_editar,
            width=25
        )

        entry_tipo.pack(pady=5)

        entry_tipo.insert(
            0,
            datos.get("tipo_comida")
        )

        # ======================================================
        # HORAS
        # ======================================================

        tk.Label(
            ventana_editar,
            text="Cada cuantas horas",
            bg="black",
            fg="white"
        ).pack()

        entry_horas = ttk.Combobox(
            ventana_editar,
            values=["1", "2", "3", "4", "5", "6", "7", "8"],
            state="readonly"
        )

        entry_horas.pack(pady=5)

        entry_horas.set(
            datos.get("cada_horas")
        )

        # ======================================================
        # DIAS
        # ======================================================

        tk.Label(
            ventana_editar,
            text="Dias",
            bg="black",
            fg="white"
        ).pack()

        lista_edit = tk.Listbox(
            ventana_editar,
            selectmode="multiple",
            height=7,
            width=15,
            exportselection=False
        )

        for dia in dias:
            lista_edit.insert(tk.END, dia)

        lista_edit.pack(pady=10)

        dias_guardados = datos.get(
            "dias",
            []
        )

        for i, dia in enumerate(dias):

            if dia in dias_guardados:
                lista_edit.selection_set(i)

        # ======================================================
        # GUARDAR CAMBIOS
        # ======================================================

        def guardar_cambios():

            seleccionados = lista_edit.curselection()

            if len(seleccionados) == 0:

                messagebox.showerror(
                    "Error",
                    "Selecciona minimo un dia"
                )
                return

            try:

                gramos_nuevo = int(
                    entry_gramos.get()
                )

            except:

                messagebox.showerror(
                    "Error",
                    "Cantidad invalida"
                )
                return

            dias_nuevos = []

            for i in seleccionados:

                dias_nuevos.append(
                    lista_edit.get(i)
                )

            nuevos_datos = {
                "matricula": matricula,
                "comidas_dia": entry_comidas.get(),
                "gramos": gramos_nuevo,
                "tipo_comida": entry_tipo.get(),
                "cada_horas": entry_horas.get(),
                "dias": dias_nuevos
            }

            db.collection(
                "COMIDAS_GYM"
            ).document(documento).update(
                nuevos_datos
            )

            messagebox.showinfo(
                "Exito",
                "Registro modificado"
            )

            ventana_editar.destroy()

        tk.Button(
            ventana_editar,
            text="Guardar Cambios",
            bg="green",
            fg="white",
            command=guardar_cambios
        ).pack(pady=15)

    # ======================================================
    # BOTONES
    # ======================================================

    tk.Button(
        frame,
        text="Guardar",
        bg="green",
        fg="white",
        width=12,
        command=guardar_comida
    ).grid(row=4, column=1, pady=15)

    tk.Button(
        frame,
        text="Mostrar",
        bg="blue",
        fg="white",
        width=12,
        command=mostrar_comidas
    ).grid(row=4, column=2)

    # ======================================================
    # OPERACIONES
    # ======================================================

    tk.Label(
        frame,
        text="Matricula:",
        font=("Impact", 13),
        bg="black",
        fg="white"
    ).grid(row=5, column=0, pady=10)

    caja_operaciones = tk.Entry(
        frame,
        width=18,
        font=("Arial", 11)
    )

    caja_operaciones.grid(row=5, column=1)

    tk.Button(
        frame,
        text="Modificar",
        bg="orange",
        width=12,
        command=modificar_comida
    ).grid(row=5, column=2)

    tk.Button(
        frame,
        text="Borrar",
        bg="red",
        fg="white",
        width=12,
        command=borrar_comida
    ).grid(row=5, column=3)

    # ======================================================
    # RESULTADOS
    # ======================================================

    frame_scroll = tk.Frame(
        ventana,
        bg="black"
    )

    frame_scroll.grid(
        row=6,
        column=0,
        columnspan=2,
        pady=10
    )

    canvas = tk.Canvas(
        frame_scroll,
        bg="black",
        width=1000,
        height=240,
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar( 
        frame_scroll,
        orient="vertical",
        command=canvas.yview
    )

    frame_resultados = tk.Frame(
        canvas,
        bg="black"
    )

    frame_resultados.bind(
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window(
        (0, 0),
        window=frame_resultados,
        anchor="nw"
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    canvas.pack(side="left")

    scrollbar.pack(
        side="right",
        fill="y"
    )
def mostrar_ventana6(ventana):

    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True]*9)
    

    ruta_imagen = {"ruta": ""}

    frame = tk.Frame(ventana, bg="black", width=1200, height=500)
    frame.grid(row=3, column=0, columnspan=2, pady=5)

    tk.Label(frame,
             text="REGISTRO DE PRODUCTOS",
             font=("Impact", 18),
             bg="black",
             fg="white").grid(row=0, column=0, columnspan=6, pady=10)

    tk.Label(frame, text="Categoría:", bg="black", fg="white").grid(row=1, column=0, padx=5, pady=5)
    combo_tipo = ttk.Combobox(frame, values=["Proteína", "Creatina", "Pre-entreno"],
                              state="readonly", width=18)
    combo_tipo.grid(row=1, column=1)

    tk.Label(frame, text="Marca:", bg="black", fg="white").grid(row=1, column=2, padx=5, pady=5)
    caja_marca = tk.Entry(frame, width=18)
    caja_marca.grid(row=1, column=3)

    tk.Label(frame, text="Peso (Kg):", bg="black", fg="white").grid(row=2, column=0, padx=5, pady=5)
    caja_peso = tk.Entry(frame, width=18)
    caja_peso.grid(row=2, column=1)

    tk.Label(frame, text="Servicios:", bg="black", fg="white").grid(row=2, column=2, padx=5, pady=5)
    caja_servicios = tk.Entry(frame, width=18)
    caja_servicios.grid(row=2, column=3)

    tk.Label(frame, text="Stock:", bg="black", fg="white").grid(row=3, column=0, padx=5, pady=5)
    caja_stock = tk.Entry(frame, width=18)
    caja_stock.grid(row=3, column=1)

    label_imagen = tk.Label(frame, bg="black")
    label_imagen.grid(row=1, column=4, rowspan=3, padx=10)

    def seleccionar_imagen():
        archivo = filedialog.askopenfilename(
            filetypes=[("Imagen", "*.png *.jpg *.jpeg *.webp")]
        )
        if archivo:
            ruta_imagen["ruta"] = archivo
            img = Image.open(archivo).resize((90, 90))
            img_tk = ImageTk.PhotoImage(img)
            label_imagen.config(image=img_tk)
            label_imagen.image = img_tk

    def generar_matricula():
        docs = db.collection("PRODUCTOS_GYM").stream()
        numeros = []
        for doc in docs:
            try:
                numeros.append(int(doc.id.replace("PROD-", "")))
            except:
                pass
        return f"PROD-{(max(numeros)+1 if numeros else 1):03d}"

    def validar_campos():
        if combo_tipo.get() == "" or caja_marca.get().strip() == "" \
           or caja_peso.get().strip() == "" or caja_servicios.get().strip() == "" \
           or caja_stock.get().strip() == "":
            messagebox.showerror("Error", "Completa todos los campos")
            return None

        try:
            peso = float(caja_peso.get())
            servicios = float(caja_servicios.get())
            stock = int(caja_stock.get())
        except:
            messagebox.showerror("Error", "Peso, servicios y stock deben ser numéricos")
            return None

        if peso <= 0 or servicios < 0 or stock < 0:
            messagebox.showerror("Error", "Valores inválidos (positivos o stock >= 0)")
            return None

        return peso, servicios, stock

    def guardar_producto():
        if ruta_imagen["ruta"] == "":
            messagebox.showerror("Error", "Debes seleccionar una imagen")
            return

        valid = validar_campos()
        if not valid:
            return

        peso, servicios, stock = valid
        matricula = generar_matricula()

        datos = {
            "matricula": matricula,
            "tipo_producto": combo_tipo.get(),
            "marca": caja_marca.get().strip(),
            "peso_kg": peso,
            "servicios": servicios,
            "stock": stock,
            "imagen": ruta_imagen["ruta"]
        }

        db.collection("PRODUCTOS_GYM").document(matricula).set(datos)
        messagebox.showinfo("Éxito", f"Guardado: {matricula}")

        combo_tipo.set("")
        caja_marca.delete(0, tk.END)
        caja_peso.delete(0, tk.END)
        caja_servicios.delete(0, tk.END)
        caja_stock.delete(0, tk.END)
        label_imagen.config(image="")
        ruta_imagen["ruta"] = ""

    def mostrar_productos():
        for w in frame_resultados.winfo_children():
            w.destroy()

        docs = db.collection("PRODUCTOS_GYM").stream()

        for doc in docs:
            data = doc.to_dict()

            cont = tk.Frame(frame_resultados, bg="#1a1a1a", bd=1, relief="solid")
            cont.pack(fill="x", padx=5, pady=4)

            ruta = data.get("imagen", "")

            if ruta and os.path.exists(ruta):
                img = Image.open(ruta).resize((80, 80))
                img_tk = ImageTk.PhotoImage(img)
                lbl_img = tk.Label(cont, image=img_tk, bg="#1a1a1a")
                lbl_img.image = img_tk
            else:
                lbl_img = tk.Label(cont, width=10, height=5, bg="#1a1a1a")

            lbl_img.pack(side="left", padx=10, pady=10)

            texto = (
                f"ID: {data.get('matricula')}\n"
                f"Categoría: {data.get('tipo_producto')}\n"
                f"Marca: {data.get('marca')}\n"
                f"Peso: {data.get('peso_kg')} Kg\n"
                f"Servicios: {data.get('servicios')}\n"
                f"Stock: {data.get('stock')}"
            )

            tk.Label(cont, text=texto, font=("Arial", 11, "bold"),
                     bg="#1a1a1a", fg="white", justify="left").pack(side="left", padx=10)

    tk.Label(frame, text="Matrícula:", bg="black", fg="white").grid(row=5, column=0, pady=5)
    caja_operaciones = tk.Entry(frame, width=18)
    caja_operaciones.grid(row=5, column=1)

    def borrar_producto():
        m = caja_operaciones.get().strip()
        if m == "":
            messagebox.showerror("Error", "Ingresa matrícula")
            return

        ref = db.collection("PRODUCTOS_GYM").document(m)
        doc = ref.get()

        if not doc.exists:
            messagebox.showerror("Error", "No existe")
            return

        if messagebox.askyesno("Confirmar", f"¿Eliminar producto {m}?"):
            ref.delete()
            messagebox.showinfo("OK", "Producto eliminado")
            caja_operaciones.delete(0, tk.END)

    def modificar_producto():
        m = caja_operaciones.get().strip()
        if m == "":
            messagebox.showerror("Error", "Ingresa matrícula")
            return

        ref = db.collection("PRODUCTOS_GYM").document(m)
        doc = ref.get()

        if not doc.exists:
            messagebox.showerror("Error", "No existe")
            return

        data = doc.to_dict()

        top = tk.Toplevel(ventana)
        top.title("Modificar producto")
        top.configure(bg="black")
        top.geometry("420x550")

        nueva_ruta = data.get("imagen", "")

        tk.Label(top, text=f"ID: {m}", bg="black", fg="yellow").pack()

        tipo = ttk.Combobox(top, values=["Proteína", "Creatina", "Pre-entreno"], state="readonly")
        tipo.pack()
        tipo.set(data["tipo_producto"])

        def campo(txt, val):
            tk.Label(top, text=txt, bg="black", fg="white").pack()
            e = tk.Entry(top)
            e.pack()
            e.insert(0, val)
            return e

        marca = campo("Marca", data["marca"])
        peso = campo("Peso (Kg)", data["peso_kg"])
        serv = campo("Servicios", data["servicios"])
        stock = campo("Stock", data["stock"])

        img = tk.Label(top, bg="black")
        img.pack()

        def ver(r):
            if r and os.path.exists(r):
                im = Image.open(r).resize((100, 100))
                ph = ImageTk.PhotoImage(im)
                img.config(image=ph)
                img.image = ph

        def cambiar():
            nonlocal nueva_ruta
            top.focus_force()
            ruta = filedialog.askopenfilename(
                parent=top,
                filetypes=[("Imagen", "*.png *.jpg *.jpeg *.webp")]
            )
            if ruta:
                nueva_ruta = ruta
                ver(ruta)
                top.lift()
                top.focus_force()

        def guardar():
            if nueva_ruta == "":
                messagebox.showerror("Error", "Debes seleccionar una imagen")
                return

            try:
                p = float(peso.get())
                s = float(serv.get())
                st = int(stock.get())
            except:
                messagebox.showerror("Error", "Datos inválidos")
                return

            if p <= 0 or s < 0 or st < 0:
                messagebox.showerror("Error", "Valores inválidos")
                return

            ref.update({
                "tipo_producto": tipo.get(),
                "marca": marca.get(),
                "peso_kg": p,
                "servicios": s,
                "stock": st,
                "imagen": nueva_ruta
            })

            messagebox.showinfo("OK", "Actualizado")
            top.destroy()

        tk.Button(top, text="Cambiar imagen", bg="yellow", command=cambiar).pack(pady=5)
        tk.Button(top, text="Guardar", bg="green", fg="white", command=guardar).pack(pady=10)

        ver(nueva_ruta)

    tk.Button(frame, text="Seleccionar Imagen", bg="yellow", command=seleccionar_imagen).grid(row=1, column=5)
    tk.Button(frame, text="Guardar", bg="green", fg="white", command=guardar_producto).grid(row=4, column=0, pady=10)
    tk.Button(frame, text="Mostrar", bg="blue", fg="white", command=mostrar_productos).grid(row=4, column=1)
    tk.Button(frame, text="Modificar", bg="orange", command=modificar_producto).grid(row=4, column=2)
    tk.Button(frame, text="Borrar", bg="red", fg="white", command=borrar_producto).grid(row=4, column=3)

    frame_scroll = tk.Frame(ventana, bg="black")
    frame_scroll.grid(row=6, column=0, columnspan=2, pady=10)

    canvas = tk.Canvas(frame_scroll, bg="black", width=1000, height=260, highlightthickness=0)
    scrollbar = tk.Scrollbar(frame_scroll, orient="vertical", command=canvas.yview)

    frame_resultados = tk.Frame(canvas, bg="black")

    frame_resultados.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=frame_resultados, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left")
    scrollbar.pack(side="right", fill="y")
    
    
    
    
    

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import os

def mostrar_ventana7(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True]*9)

    ruta_imagen = {"ruta": ""}

    frame_registro = tk.Frame(ventana, bg="black", width=1200, height=500)
    frame_registro.grid(row=3, column=0, columnspan=2, pady=5)

    tk.Label(frame_registro,
             text="SISTEMA DE REGISTRO DE MAQUINARIA",
             font=("Impact", 20),
             bg="black",
             fg="white").grid(row=0, column=0, columnspan=6, pady=10)

    # --- CAMPOS DE ENTRADA ---
    tk.Label(frame_registro, text="Marca:", bg="black", fg="white").grid(row=1, column=0, padx=5, pady=5)
    caja_marca = tk.Entry(frame_registro, width=18)
    caja_marca.grid(row=1, column=1)

    tk.Label(frame_registro, text="Estado:", bg="black", fg="white").grid(row=1, column=2, padx=5, pady=5)
    combo_estado = ttk.Combobox(frame_registro, values=["Bueno", "Malo"], state="readonly", width=18)
    combo_estado.grid(row=1, column=3)

    tk.Label(frame_registro, text="Grupo Muscular:", bg="black", fg="white").grid(row=2, column=0, padx=5, pady=5)
    caja_grupo = tk.Entry(frame_registro, width=18)
    caja_grupo.grid(row=2, column=1)

    tk.Label(frame_registro, text="Fecha Llegada:", bg="black", fg="white").grid(row=2, column=2, padx=5, pady=5)
    caja_fecha = tk.Entry(frame_registro, width=18)
    caja_fecha.grid(row=2, column=3)

    label_imagen = tk.Label(frame_registro, bg="black")
    label_imagen.grid(row=1, column=4, rowspan=3, padx=10)

    def seleccionar_imagen():
        archivo = filedialog.askopenfilename(filetypes=[("Imagen", "*.png *.jpg *.jpeg *.webp")])
        if archivo:
            ruta_imagen["ruta"] = archivo
            img = Image.open(archivo).resize((90, 90))
            img_tk = ImageTk.PhotoImage(img)
            label_imagen.config(image=img_tk)
            label_imagen.image = img_tk

    def generar_id(estado):
        coleccion = "MAQUINAS_BUENAS" if estado == "Bueno" else "MAQUINAS_MALAS"
        docs = db.collection(coleccion).stream()
        numeros = []
        prefijo = "MQB-" if estado == "Bueno" else "MQM-"
        for doc in docs:
            if prefijo in doc.id:
                numeros.append(int(doc.id.replace(prefijo, "")))
        return f"{prefijo}{(max(numeros)+1 if numeros else 1):03d}"

    def guardar_maquina():
        marca = caja_marca.get().strip()
        estado = combo_estado.get()
        grupo = caja_grupo.get().strip()
        fecha = caja_fecha.get().strip()

        if marca == "" or estado == "" or grupo == "" or fecha == "" or ruta_imagen["ruta"] == "":
            messagebox.showerror("Error", "Completa todos los campos y la imagen")
            return

        matricula = generar_id(estado)
        coleccion = "MAQUINAS_BUENAS" if estado == "Bueno" else "MAQUINAS_MALAS"

        datos = {
            "id": matricula,
            "marca": marca,
            "estado": estado,
            "grupo": grupo,
            "fecha": fecha,
            "imagen": ruta_imagen["ruta"]
        }

        db.collection(coleccion).document(matricula).set(datos)
        messagebox.showinfo("Éxito", f"Registrado en {coleccion}: {matricula}")
        
        # Limpiar
        caja_marca.delete(0, tk.END); caja_grupo.delete(0, tk.END); caja_fecha.delete(0, tk.END)
        combo_estado.set(""); label_imagen.config(image=""); ruta_imagen["ruta"] = ""

    def mostrar_maquinas():
        for w in frame_buenos.winfo_children(): w.destroy()
        for w in frame_malos.winfo_children(): w.destroy()

        # Cargar de ambas colecciones
        for col_name, frame_dest in [("MAQUINAS_BUENAS", frame_buenos), ("MAQUINAS_MALAS", frame_malos)]:
            docs = db.collection(col_name).stream()
            for doc in docs:
                data = doc.to_dict()
                cont = tk.Frame(frame_dest, bg="#1a1a1a", bd=1, relief="solid")
                cont.pack(fill="x", padx=5, pady=4)

                ruta = data.get("imagen", "")
                if ruta and os.path.exists(ruta):
                    img = Image.open(ruta).resize((65, 65))
                    img_tk = ImageTk.PhotoImage(img)
                    lbl_img = tk.Label(cont, image=img_tk, bg="#1a1a1a")
                    lbl_img.image = img_tk
                    lbl_img.pack(side="left", padx=5)

                texto = f"ID: {data.get('id')}\nMarca: {data.get('marca')}\nMúsculo: {data.get('grupo')}\nFecha: {data.get('fecha')}"
                tk.Label(cont, text=texto, font=("Arial", 9, "bold"), bg="#1a1a1a", fg="white", justify="left").pack(side="left", padx=5)

    def buscar_y_operar(accion):
        m = caja_operaciones.get().strip()
        if m == "":
            messagebox.showerror("Error", "Ingresa ID (MQB- o MQM-)")
            return

        # Identificar colección actual por el prefijo del ID
        col_actual = "MAQUINAS_BUENAS" if "MQB-" in m else "MAQUINAS_MALAS"
        ref = db.collection(col_actual).document(m)
        doc = ref.get()

        if not doc.exists:
            messagebox.showerror("Error", "No encontrado")
            return

        if accion == "borrar":
            if messagebox.askyesno("Confirmar", f"¿Eliminar {m}?"):
                ref.delete()
                messagebox.showinfo("OK", "Eliminado")
        
        elif accion == "modificar":
            data = doc.to_dict()
            top = tk.Toplevel(ventana)
            top.title(f"Modificar Máquina: {m}")
            top.configure(bg="black")
            top.geometry("450x650")
            
            # Variable temporal para la nueva ruta de imagen
            n_ruta = [data.get("imagen", "")]

            tk.Label(top, text=f"EDITANDO: {m}", fg="yellow", bg="black", font=("Arial", 12, "bold")).pack(pady=10)
            
            # --- CAMPOS DE EDICIÓN ---
            def crear_entry(label_text, valor_inicial):
                tk.Label(top, text=label_text, fg="white", bg="black").pack()
                en = tk.Entry(top, width=30)
                en.insert(0, valor_inicial)
                en.pack(pady=5)
                return en

            e_marca = crear_entry("Marca:", data.get("marca"))
            
            tk.Label(top, text="Estado:", fg="white", bg="black").pack()
            e_estado = ttk.Combobox(top, values=["Bueno", "Malo"], state="readonly")
            e_estado.set(data.get("estado"))
            e_estado.pack(pady=5)

            e_grupo = crear_entry("Grupo Muscular:", data.get("grupo"))
            e_fecha = crear_entry("Fecha de Llegada:", data.get("fecha"))

            # --- VISTA PREVIA Y CAMBIO DE FOTO ---
            lbl_img_prev = tk.Label(top, bg="black")
            lbl_img_prev.pack(pady=10)

            def actualizar_foto_top(ruta):
                if ruta and os.path.exists(ruta):
                    img = Image.open(ruta).resize((120, 120))
                    img_tk = ImageTk.PhotoImage(img)
                    lbl_img_prev.config(image=img_tk)
                    lbl_img_prev.image = img_tk

            def cambiar_foto_click():
                archivo = filedialog.askopenfilename(parent=top, filetypes=[("Imagen", "*.png *.jpg *.jpeg *.webp")])
                if archivo:
                    n_ruta[0] = archivo
                    actualizar_foto_top(archivo)

            tk.Button(top, text="Cambiar Foto", bg="yellow", command=cambiar_foto_click).pack()
            actualizar_foto_top(n_ruta[0])

            # --- LÓGICA DE GUARDADO ---
            def guardar_cambios_completos():
                nuevo_estado = e_estado.get()
                col_nueva = "MAQUINAS_BUENAS" if nuevo_estado == "Bueno" else "MAQUINAS_MALAS"
                
                # Datos actualizados
                nuevos_datos = {
                    "id": m,
                    "marca": e_marca.get().strip(),
                    "estado": nuevo_estado,
                    "grupo": e_grupo.get().strip(),
                    "fecha": e_fecha.get().strip(),
                    "imagen": n_ruta[0]
                }

                if "" in nuevos_datos.values():
                    messagebox.showerror("Error", "No dejes campos vacíos", parent=top)
                    return

                # Si el estado cambió, movemos el documento de colección
                if col_actual != col_nueva:
                    # Crear nuevo ID con el prefijo correcto si es necesario (opcional)
                    # Aquí mantendremos el ID original por simplicidad, pero en la nueva colección
                    db.collection(col_nueva).document(m).set(nuevos_datos)
                    db.collection(col_actual).document(m).delete()
                else:
                    # Solo actualizar en la misma colección
                    db.collection(col_actual).document(m).update(nuevos_datos)

                messagebox.showinfo("OK", "Máquina actualizada correctamente")
                top.destroy()
                mostrar_maquinas() # Refrescar las listas automáticamente

            tk.Button(top, text="GUARDAR CAMBIOS", bg="green", fg="white", 
                      font=("Arial", 10, "bold"), command=guardar_cambios_completos).pack(pady=20)

    # --- BOTONES DE ACCIÓN ---
    tk.Button(frame_registro, text="Foto", bg="yellow", command=seleccionar_imagen).grid(row=1, column=5)
    tk.Button(frame_registro, text="Guardar", bg="green", fg="white", width=10, command=guardar_maquina).grid(row=4, column=0, pady=10)
    tk.Button(frame_registro, text="Mostrar", bg="blue", fg="white", width=10, command=mostrar_maquinas).grid(row=4, column=1)
    
    tk.Label(frame_registro, text="Operar ID:", bg="black", fg="white").grid(row=5, column=0)
    caja_operaciones = tk.Entry(frame_registro, width=18)
    caja_operaciones.grid(row=5, column=1)
    
    tk.Button(frame_registro, text="Modificar", bg="orange", command=lambda: buscar_y_operar("modificar")).grid(row=5, column=2)
    tk.Button(frame_registro, text="Borrar", bg="red", fg="white", command=lambda: buscar_y_operar("borrar")).grid(row=5, column=3)

    # --- MAQUETADO DE COLUMNAS ---
    frame_cols = tk.Frame(ventana, bg="black")
    frame_cols.grid(row=6, column=0, columnspan=2, pady=10)

    def crear_columna(titulo, color):
        f = tk.Frame(frame_cols, bg="black")
        f.pack(side="left", padx=15)
        tk.Label(f, text=titulo, bg=color, fg="white", font=("Impact", 13), width=40).pack()
        canv = tk.Canvas(f, bg="black", width=450, height=300, highlightthickness=0)
        scrol = tk.Scrollbar(f, orient="vertical", command=canv.yview)
        res = tk.Frame(canv, bg="black")
        res.bind("<Configure>", lambda e: canv.configure(scrollregion=canv.bbox("all")))
        canv.create_window((0, 0), window=res, anchor="nw")
        canv.configure(yscrollcommand=scrol.set)
        canv.pack(side="left"); scrol.pack(side="right", fill="y")
        return res

    frame_buenos = crear_columna("MÁQUINAS EN BUEN ESTADO", "green")
    frame_malos = crear_columna("MÁQUINAS PARA REPARACIÓN", "red")
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os

def mostrar_ventana8(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True]*9)

    frame_registro = tk.Frame(ventana, bg="black", width=1200, height=500)
    frame_registro.grid(row=3, column=0, columnspan=2, pady=5)

    tk.Label(frame_registro,
             text="SISTEMA DE REGISTRO DE STATS (PRs)",
             font=("Impact", 20),
             bg="black",
             fg="white").grid(row=0, column=0, columnspan=6, pady=10)

    # --- CAMPOS DE ENTRADA ---
    tk.Label(frame_registro, text="Matrícula Usuario:", bg="black", fg="white").grid(row=1, column=0, padx=5, pady=5)
    caja_matricula_buscada = tk.Entry(frame_registro, width=18)
    caja_matricula_buscada.grid(row=1, column=1)

    tk.Label(frame_registro, text="Fecha Registro:", bg="black", fg="white").grid(row=1, column=2, padx=5, pady=5)
    caja_fecha = tk.Entry(frame_registro, width=18)
    caja_fecha.grid(row=1, column=3)

    # --- CAMPOS DE PESOS (FLOAT) ---
    tk.Label(frame_registro, text="Press Banca (KG):", bg="black", fg="white").grid(row=2, column=0, pady=5)
    caja_pb_kg = tk.Entry(frame_registro, width=18)
    caja_pb_kg.grid(row=2, column=1)

    tk.Label(frame_registro, text="Peso Muerto (KG):", bg="black", fg="white").grid(row=2, column=2, pady=5)
    caja_pm_kg = tk.Entry(frame_registro, width=18)
    caja_pm_kg.grid(row=2, column=3)

    tk.Label(frame_registro, text="Sentadilla (KG):", bg="black", fg="white").grid(row=2, column=4, pady=5)
    caja_sq_kg = tk.Entry(frame_registro, width=18)
    caja_sq_kg.grid(row=2, column=5)

    # --- CAMPOS DE REPS (INT) ---
    tk.Label(frame_registro, text="Reps Press Banca:", bg="black", fg="white").grid(row=3, column=0, pady=5)
    caja_pb_reps = tk.Entry(frame_registro, width=18)
    caja_pb_reps.grid(row=3, column=1)

    tk.Label(frame_registro, text="Reps Peso Muerto:", bg="black", fg="white").grid(row=3, column=2, pady=5)
    caja_pm_reps = tk.Entry(frame_registro, width=18)
    caja_pm_reps.grid(row=3, column=3)

    tk.Label(frame_registro, text="Reps Sentadilla:", bg="black", fg="white").grid(row=3, column=4, pady=5)
    caja_sq_reps = tk.Entry(frame_registro, width=18)
    caja_sq_reps.grid(row=3, column=5)

    def generar_id_stats():
        docs = db.collection("STATS_USUARIOS").stream()
        numeros = []
        prefijo = "STATS-"
        for doc in docs:
            if prefijo in doc.id:
                try: 
                    numeros.append(int(doc.id.replace(prefijo, "")))
                except: pass
        return f"{prefijo}{(max(numeros)+1 if numeros else 1):03d}"

    def guardar_stats():
        mat = caja_matricula_buscada.get().strip()
        fecha = caja_fecha.get().strip()
        
        try:
            pb_k = float(caja_pb_kg.get())
            pm_k = float(caja_pm_kg.get())
            sq_k = float(caja_sq_kg.get())
            pb_r = int(caja_pb_reps.get())
            pm_r = int(caja_pm_reps.get())
            sq_r = int(caja_sq_reps.get())
        except ValueError:
            messagebox.showerror("Error", "Los KG deben ser números y las Reps deben ser enteros")
            return

        if mat == "" or fecha == "":
            messagebox.showerror("Error", "Matrícula y Fecha son obligatorios")
            return

        # VERIFICAR SI EL USUARIO EXISTE
        user_ref = db.collection("USUARIOS_GYM").document(mat).get()
        if not user_ref.exists:
            messagebox.showerror("Error", f"La matrícula {mat} no existe en la base de datos de usuarios")
            return

        id_stats = generar_id_stats()
        datos = {
            "id": id_stats,
            "matricula_usuario": mat,
            "fecha": fecha,
            "pb_kg": pb_k, "pb_reps": pb_r,
            "pm_kg": pm_k, "pm_reps": pm_r,
            "sq_kg": sq_k, "sq_reps": sq_r
        }

        db.collection("STATS_USUARIOS").document(id_stats).set(datos)
        messagebox.showinfo("Éxito", f"Stats registrados correctamente con ID: {id_stats}")
        
        # Limpiar campos
        for e in [caja_matricula_buscada, caja_fecha, caja_pb_kg, caja_pm_kg, caja_sq_kg, caja_pb_reps, caja_pm_reps, caja_sq_reps]:
            e.delete(0, tk.END)

    def mostrar_stats():
        for w in frame_lista.winfo_children(): w.destroy()

        docs = db.collection("STATS_USUARIOS").stream()
        for doc in docs:
            data = doc.to_dict()
            mat_user = data.get("matricula_usuario")
            
            # Recuperar imagen desde USUARIOS_GYM
            user_doc = db.collection("USUARIOS_GYM").document(mat_user).get()
            ruta_img = user_doc.to_dict().get("imagen", "") if user_doc.exists else ""

            cont = tk.Frame(frame_lista, bg="#1a1a1a", bd=1, relief="solid")
            cont.pack(fill="x", padx=10, pady=5)

            if ruta_img and os.path.exists(ruta_img):
                img = Image.open(ruta_img).resize((80, 80))
                img_tk = ImageTk.PhotoImage(img)
                lbl_img = tk.Label(cont, image=img_tk, bg="#1a1a1a")
                lbl_img.image = img_tk
                lbl_img.pack(side="left", padx=10)

            texto = (f"ID STATS: {data.get('id')} | MATRÍCULA: {mat_user}\n"
                     f"FECHA: {data.get('fecha')}\n"
                     f"PB: {data.get('pb_kg')}kg x {data.get('pb_reps')} | "
                     f"PM: {data.get('pm_kg')}kg x {data.get('pm_reps')} | "
                     f"SQ: {data.get('sq_kg')}kg x {data.get('sq_reps')}")
            
            tk.Label(cont, text=texto, font=("Consolas", 10, "bold"), bg="#1a1a1a", fg="cyan", justify="left").pack(side="left", padx=5)

    def buscar_y_operar(accion):
        id_s = caja_operaciones.get().strip()
        if id_s == "":
            messagebox.showerror("Error", "Ingresa un ID STATS válido")
            return

        ref = db.collection("STATS_USUARIOS").document(id_s)
        doc = ref.get()

        if not doc.exists:
            messagebox.showerror("Error", "Registro de Stats no encontrado")
            return

        if accion == "borrar":
            if messagebox.askyesno("Confirmar", f"¿Eliminar registro {id_s}?"):
                ref.delete()
                messagebox.showinfo("OK", "Eliminado")
                mostrar_stats()
        
        elif accion == "modificar":
            data = doc.to_dict()
            top = tk.Toplevel(ventana)
            top.title(f"Editar Stats: {id_s}")
            top.configure(bg="black")
            top.geometry("400x600")

            def crear_entry_mod(label_text, valor):
                tk.Label(top, text=label_text, fg="white", bg="black").pack(pady=2)
                en = tk.Entry(top)
                en.insert(0, valor)
                en.pack(pady=5)
                return en

            e_fecha = crear_entry_mod("Fecha:", data.get("fecha"))
            e_pb_k = crear_entry_mod("Press Banca KG:", data.get("pb_kg"))
            e_pb_r = crear_entry_mod("Press Banca Reps:", data.get("pb_reps"))
            e_pm_k = crear_entry_mod("Peso Muerto KG:", data.get("pm_kg"))
            e_pm_r = crear_entry_mod("Peso Muerto Reps:", data.get("pm_reps"))
            e_sq_k = crear_entry_mod("Sentadilla KG:", data.get("sq_kg"))
            e_sq_r = crear_entry_mod("Sentadilla Reps:", data.get("sq_reps"))

            def actualizar():
                try:
                    upd = {
                        "fecha": e_fecha.get(),
                        "pb_kg": float(e_pb_k.get()), "pb_reps": int(e_pb_r.get()),
                        "pm_kg": float(e_pm_k.get()), "pm_reps": int(e_pm_r.get()),
                        "sq_kg": float(e_sq_k.get()), "sq_reps": int(e_sq_r.get())
                    }
                    ref.update(upd)
                    messagebox.showinfo("Éxito", "Registro actualizado")
                    top.destroy()
                    mostrar_stats()
                except:
                    messagebox.showerror("Error", "Datos inválidos")

            tk.Button(top, text="GUARDAR CAMBIOS", bg="green", fg="white", command=actualizar).pack(pady=20)

    # --- BOTONES DE ACCIÓN ---
    tk.Button(frame_registro, text="GUARDAR PRs", bg="green", fg="white", width=15, command=guardar_stats).grid(row=4, column=0, columnspan=2, pady=15)
    tk.Button(frame_registro, text="MOSTRAR TODOS", bg="blue", fg="white", width=15, command=mostrar_stats).grid(row=4, column=2, columnspan=2, pady=15)

    # --- OPERACIONES ---
    tk.Label(frame_registro, text="Operar ID STATS:", bg="black", fg="white").grid(row=5, column=0)
    caja_operaciones = tk.Entry(frame_registro, width=18)
    caja_operaciones.grid(row=5, column=1)
    
    tk.Button(frame_registro, text="MODIFICAR", bg="orange", width=10, command=lambda: buscar_y_operar("modificar")).grid(row=5, column=2, padx=5)
    tk.Button(frame_registro, text="BORRAR", bg="red", fg="white", width=10, command=lambda: buscar_y_operar("borrar")).grid(row=5, column=3, padx=5)

    # --- LISTADO ---
    frame_cols = tk.Frame(ventana, bg="black")
    frame_cols.grid(row=6, column=0, columnspan=2, pady=10)
    f = tk.Frame(frame_cols, bg="black")
    f.pack()
    tk.Label(f, text="HISTORIAL DE RÉCORDS PERSONALES (PRs)", bg="darkblue", fg="white", font=("Impact", 13), width=80).pack()
    
    canv = tk.Canvas(f, bg="black", width=900, height=350, highlightthickness=0)
    scrol = tk.Scrollbar(f, orient="vertical", command=canv.yview)
    frame_lista = tk.Frame(canv, bg="black")
    frame_lista.bind("<Configure>", lambda e: canv.configure(scrollregion=canv.bbox("all")))
    canv.create_window((0, 0), window=frame_lista, anchor="nw")
    canv.configure(yscrollcommand=scrol.set)
    canv.pack(side="left"); scrol.pack(side="right", fill="y")
    

    

def mostrar_ventana9(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True]*9)

    # 🔧 CONFIG GRID (IMPORTANTE PARA QUE SE VEAN LOS BOTONES)
    ventana.grid_rowconfigure(3, weight=1)
    ventana.grid_columnconfigure(0, weight=1)
    ventana.grid_columnconfigure(1, weight=1)

    frame = tk.Frame(ventana, bg="black")
    frame.grid(row=3, column=0, columnspan=2, pady=20, sticky="n")

    # 🔽 OBTENER DATOS
    try:
        doc_ref = db.collection("PERFIL").document("perfil")
        doc = doc_ref.get()

        if not doc.exists:
            messagebox.showerror("Error", "No existe el perfil")
            return

        data = doc.to_dict()

    except Exception as e:
        messagebox.showerror("Error", f"Error de conexión: {e}")
        return

    nombre = data.get("Nombre", "N/A")
    edad = data.get("Edad", "0")
    telefono = data.get("Telefono", "0")
    horario = data.get("Horario", "No definido")
    foto = data.get("Fotografia", "")

    # 🧾 LABELS
    estilo = {"bg": "black", "fg": "white", "font": ("Impact", 12)}

    tk.Label(frame, text="PERFIL", font=("Impact", 16),
             bg="black", fg="gold").grid(row=0, column=0, columnspan=2, pady=10)

    tk.Label(frame, text=f"Nombre: {nombre}", **estilo).grid(row=1, column=0, columnspan=2)
    tk.Label(frame, text=f"Edad: {edad}", **estilo).grid(row=2, column=0, columnspan=2)
    tk.Label(frame, text=f"Teléfono: {telefono}", **estilo).grid(row=3, column=0, columnspan=2)
    tk.Label(frame, text=f"Horario: {horario}", **estilo).grid(row=4, column=0, columnspan=2)
    tk.Label(frame, text="Fotografia del entrenador:", **estilo).grid(row=5, column=0, columnspan=2)

    # 🖼️ IMAGEN
    label_img = tk.Label(frame, bg="black")
    label_img.grid(row=6, column=0, columnspan=2, pady=10)

    def cargar_imagen(ruta, label):
        if not ruta:
            label.config(text="Sin imagen", fg="gray")
            return

        if not os.path.exists(ruta):
            label.config(text="Ruta no encontrada", fg="red")
            return

        try:
            img = Image.open(ruta)
            img = img.resize((120, 120))
            img_tk = ImageTk.PhotoImage(img)

            label.config(image=img_tk, text="")
            label.image = img_tk
        except:
            label.config(text="Error al cargar imagen", fg="red")

    cargar_imagen(foto, label_img)

    # 🔐 CAMBIAR CONTRASEÑA
    def cambiar_contrasena():
        ventana_pass = tk.Toplevel(ventana)
        ventana_pass.title("Cambiar contraseña")
        ventana_pass.geometry("300x220")

        ventana_pass.transient(ventana)
        ventana_pass.grab_set()

        tk.Label(ventana_pass, text="Nueva contraseña").pack(pady=5)
        entry1 = tk.Entry(ventana_pass, show="*")
        entry1.pack(pady=5)

        tk.Label(ventana_pass, text="Confirmar contraseña").pack(pady=5)
        entry2 = tk.Entry(ventana_pass, show="*")
        entry2.pack(pady=5)

        def guardar():
            if entry1.get() == "" or entry2.get() == "":
                messagebox.showerror("Error", "Campos vacíos")
                return

            if entry1.get() != entry2.get():
                messagebox.showerror("Error", "No coinciden")
                return

            db.collection("CONTRASEÑA").document("contraseña").update({
                "contraseña": entry1.get()
            })

            messagebox.showinfo("Éxito", "Contraseña actualizada")
            ventana_pass.destroy()

        tk.Button(ventana_pass, text="Guardar", bg="green", fg="white",
                  command=guardar).pack(pady=15)

    # ✏️ MODIFICAR PERFIL
    def modificar_perfil():
        ventana_editar = tk.Toplevel(ventana)
        ventana_editar.title("Modificar perfil")
        ventana_editar.geometry("350x550")

        ventana_editar.transient(ventana)
        ventana_editar.grab_set()

        ruta_temp = [foto]

        campos = {
            "Nombre": nombre,
            "Edad": edad,
            "Teléfono": telefono,
            "Horario": horario
        }

        entries = {}

        for campo, valor in campos.items():
            tk.Label(ventana_editar, text=campo).pack()
            e = tk.Entry(ventana_editar)
            e.insert(0, valor)
            e.pack(pady=2)
            entries[campo] = e

        label_img_edit = tk.Label(ventana_editar)
        label_img_edit.pack(pady=10)
        cargar_imagen(ruta_temp[0], label_img_edit)

        def seleccionar_imagen():
            ruta = filedialog.askopenfilename(
                parent=ventana_editar,
                title="Seleccionar imagen",
                filetypes=[("Imágenes", "*.jpg *.png *.jpeg *.webp")]
            )

            if ruta:
                ruta_temp[0] = ruta
                cargar_imagen(ruta, label_img_edit)

            ventana_editar.lift()
            ventana_editar.focus_force()

        tk.Button(ventana_editar, text="Cambiar imagen",
                  command=seleccionar_imagen).pack(pady=5)

        def guardar():
            try:
                nuevos = {
                    "Nombre": entries["Nombre"].get(),
                    "Edad": int(entries["Edad"].get()),
                    "Telefono": int(entries["Teléfono"].get()),
                    "Horario": entries["Horario"].get(),
                    "Fotografia": ruta_temp[0]
                }

                db.collection("PERFIL").document("perfil").update(nuevos)

                messagebox.showinfo("Éxito", "Perfil actualizado")
                ventana_editar.destroy()
                mostrar_ventana8(ventana)

            except:
                messagebox.showerror("Error", "Datos inválidos")

        tk.Button(ventana_editar, text="Guardar cambios",
                  bg="green", fg="white",
                  command=guardar).pack(pady=15)

    # 🔘 BOTONES
    tk.Button(frame, text="Cambiar contraseña",
              font=("Impact", 12),
              bg="yellow",
              command=cambiar_contrasena).grid(row=7, column=0, padx=5, pady=20)

    tk.Button(frame, text="Modificar perfil",
              font=("Impact", 12),
              bg="red", fg="white",
              command=modificar_perfil).grid(row=7, column=1, padx=5, pady=20)

if __name__ == "__main__":
    mostrar_ventana1()