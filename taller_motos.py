import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime
import json
import os

from PIL import Image, ImageTk

# Configuración
from config import ruta_db

# Base de datos
from database.clientes_db import crear_tabla_clientes, agregar_cliente, obtener_clientes
from database.servicios_db import crear_tabla_servicios, obtener_servicios, agregar_servicio
from database.repuestos_db import crear_tabla_repuestos, obtener_repuestos, agregar_repuesto
from database.citas_db import crear_tabla_citas, obtener_citas, agregar_cita
from database.facturas_db import crear_tabla_facturas, obtener_facturas, agregar_factura

# PDF
from pdf.factura_pdf import generar_factura_pdf






class TallerMotos:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión - Taller de Motos")
        self.root.geometry("1200x700")
        self.root.configure(bg='#2c3e50')
         # CREAR TABLAS PRIMERO
        crear_tabla_clientes()
        crear_tabla_servicios()
        crear_tabla_repuestos()
        crear_tabla_citas()
        crear_tabla_facturas()

        
        # Datos en memoria
        self.clientes = []
        self.motos = []
        self.servicios = []
        self.repuestos = []
        self.citas = []
        self.facturas = []
        
        # Cargar datos si existen
        self.cargar_datos()
        
        # Crear interfaz principal
        self.crear_menu()
        self.crear_header() 
        self.crear_notebook()
        
    def crear_menu(self):
        print("crear_menu OK")

        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        archivo_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=archivo_menu)
        archivo_menu.add_command(label="Guardar Datos", command=self.guardar_datos)
        archivo_menu.add_command(label="Cargar Datos", command=self.cargar_datos)
        archivo_menu.add_separator()
        archivo_menu.add_command(label="Salir", command=self.root.quit)

    def crear_header(self):
        # Creamos el contenedor principal del encabezado
        self.header = tk.Frame(self.root, height=120, bg="#2c3e50")
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        self.header_img = tk.PhotoImage(file="logo.png")

        self.header_label = tk.Label(self.header, image=self.header_img)
        self.header_label.place(x=0, y=0, relwidth=1, relheight=1)


        # Definimos la ruta del logo de Motos Alice
        ruta_logo = os.path.join(os.path.dirname(__file__), "moto_mono.png")

        if os.path.exists(ruta_logo):
            # Si el archivo existe, cargamos y redimensionamos la imagen
            imagen = Image.open(ruta_logo)
            imagen = imagen.resize((180, 100), Image.LANCZOS)
            self.logo_img = ImageTk.PhotoImage(imagen, master=self.root)

            label_logo = tk.Label(
                self.header, # Es recomendable asignarlo al header
                image=self.logo_img,
                bg="#2c3e50"
            )
            label_logo.pack(side="left", padx=20, pady=10)
        else:
            # Si no hay imagen, mostramos el nombre del negocio en texto
            label_texto = tk.Label(
                self.header,
                text="MOTOS ALICE",
                fg="white",
                bg="#2c3e50",
                font=("Arial", 24, "bold")
            )
            label_texto.pack(side="left", padx=20)
   
    
        
        
    def crear_notebook(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background='#2c3e50')
        style.configure('TNotebook.Tab', padding=[20, 10], font=('Arial', 10, 'bold'))
        
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Pestañas
        self.tab_clientes = tk.Frame(self.notebook, bg='#ecf0f1')
        self.tab_motos = tk.Frame(self.notebook, bg='#ecf0f1')
        self.tab_servicios = tk.Frame(self.notebook, bg='#ecf0f1')
        self.tab_repuestos = tk.Frame(self.notebook, bg='#ecf0f1')
        self.tab_citas = tk.Frame(self.notebook, bg='#ecf0f1')
        self.tab_facturas = tk.Frame(self.notebook, bg='#ecf0f1')
        
        self.notebook.add(self.tab_clientes, text='Clientes')
        self.notebook.add(self.tab_motos, text='Motos')
        self.notebook.add(self.tab_servicios, text='Servicios')
        self.notebook.add(self.tab_repuestos, text='Repuestos')
        self.notebook.add(self.tab_citas, text='Citas')
        self.notebook.add(self.tab_facturas, text='Facturacion')
        
        # Crear contenido de cada pestaña
        self.crear_tab_clientes()
        self.crear_tab_motos()
        self.crear_tab_servicios()
        self.crear_tab_repuestos()
        self.crear_tab_citas()
        self.crear_tab_facturas()
        
        
    def crear_tab_clientes(self):
        frame_form = tk.LabelFrame(self.tab_clientes, text="Datos del Cliente", 
                                   bg='#ecf0f1', font=('Arial', 11, 'bold'), padx=20, pady=20)
        frame_form.pack(fill='x', padx=20, pady=10)
        
        tk.Label(frame_form, text="Nombre:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.entry_nombre_cliente = tk.Entry(frame_form, width=30, font=('Arial', 10))
        self.entry_nombre_cliente.grid(row=0, column=1, pady=5, padx=10)
        
        tk.Label(frame_form, text="Telefono:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=2, sticky='w', pady=5)
        self.entry_telefono = tk.Entry(frame_form, width=30, font=('Arial', 10))
        self.entry_telefono.grid(row=0, column=3, pady=5, padx=10)
        
        tk.Label(frame_form, text="Email:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=5)
        self.entry_email = tk.Entry(frame_form, width=30, font=('Arial', 10))
        self.entry_email.grid(row=1, column=1, pady=5, padx=10)
        
        tk.Label(frame_form, text="Direccion:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=2, sticky='w', pady=5)
        self.entry_direccion = tk.Entry(frame_form, width=30, font=('Arial', 10))
        self.entry_direccion.grid(row=1, column=3, pady=5, padx=10)
        
        frame_botones = tk.Frame(frame_form, bg='#ecf0f1')
        frame_botones.grid(row=2, column=0, columnspan=4, pady=15)
        
        tk.Button(frame_botones, text="Agregar Cliente", command=self.agregar_cliente,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        tk.Button(frame_botones, text="Limpiar", command=self.limpiar_form_cliente,
                 bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        tk.Button(
    frame_botones,
    text="🗑 Eliminar Cliente",
    command=self.eliminar_cliente,
    bg="#c0392b",
    fg="white",
    font=("Arial", 10, "bold")
).pack(side="left", padx=5)


        
        frame_lista = tk.LabelFrame(self.tab_clientes, text="Clientes Registrados", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_clientes = ttk.Treeview(frame_lista, columns=('ID', 'Nombre', 'Telefono', 'Email', 'Direccion'),
                                         show='headings', height=15)
        
        self.actualizar_lista_clientes()
        self.tree_clientes.heading('ID', text='ID')
        self.tree_clientes.heading('Nombre', text='Nombre')
        self.tree_clientes.heading('Telefono', text='Telefono')
        self.tree_clientes.heading('Email', text='Email')
        self.tree_clientes.heading('Direccion', text='Direccion')
        
        self.tree_clientes.column('ID', width=50)
        self.tree_clientes.column('Nombre', width=200)
        self.tree_clientes.column('Telefono', width=150)
        self.tree_clientes.column('Email', width=200)
        self.tree_clientes.column('Direccion', width=250)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree_clientes.yview)
        self.tree_clientes.configure(yscrollcommand=scrollbar.set)
        
        self.tree_clientes.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y')
        
    def crear_tab_motos(self):
        frame_form = tk.LabelFrame(self.tab_motos, text="Datos de la Moto", 
                                   bg='#ecf0f1', font=('Arial', 11, 'bold'), padx=20, pady=20)
        frame_form.pack(fill='x', padx=20, pady=10)
        
        tk.Label(frame_form, text="Cliente:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.combo_cliente_moto = ttk.Combobox(frame_form, width=28, font=('Arial', 10), state='readonly')
        self.combo_cliente_moto.grid(row=0, column=1, pady=5, padx=10)
        self.combo_cliente_moto.bind("<Button-1>", self.actualizar_combo_motos)
        # -------------------------------
        
        tk.Label(frame_form, text="Marca:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=2, sticky='w', pady=5)
        self.entry_marca = tk.Entry(frame_form, width=30, font=('Arial', 10))
        self.entry_marca.grid(row=0, column=3, pady=5, padx=10)
        
        tk.Label(frame_form, text="Modelo:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=5)
        self.entry_modelo = tk.Entry(frame_form, width=30, font=('Arial', 10))
        self.entry_modelo.grid(row=1, column=1, pady=5, padx=10)
        
        tk.Label(frame_form, text="Año:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=2, sticky='w', pady=5)
        self.entry_anio = tk.Entry(frame_form, width=30, font=('Arial', 10))
        self.entry_anio.grid(row=1, column=3, pady=5, padx=10)
        
        tk.Label(frame_form, text="Placa:", bg='#ecf0f1', font=('Arial', 10)).grid(row=2, column=0, sticky='w', pady=5)
        self.entry_placa = tk.Entry(frame_form, width=30, font=('Arial', 10))
        self.entry_placa.grid(row=2, column=1, pady=5, padx=10)
        
        tk.Label(frame_form, text="Color:", bg='#ecf0f1', font=('Arial', 10)).grid(row=2, column=2, sticky='w', pady=5)
        self.entry_color = tk.Entry(frame_form, width=30, font=('Arial', 10))
        self.entry_color.grid(row=2, column=3, pady=5, padx=10)
        
        frame_botones = tk.Frame(frame_form, bg='#ecf0f1')
        frame_botones.grid(row=3, column=0, columnspan=4, pady=15)
        
        tk.Button(frame_botones, text="Registrar Moto", command=self.agregar_moto,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        tk.Button(frame_botones, text="Ver Historial", command=self.ver_historial_moto,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        frame_lista = tk.LabelFrame(self.tab_motos, text="Motos Registradas", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_motos = ttk.Treeview(frame_lista, columns=('ID', 'Cliente', 'Marca', 'Modelo', 'Año', 'Placa', 'Color'),
                                       show='headings', height=15)
        
        self.tree_motos.heading('ID', text='ID')
        self.tree_motos.heading('Cliente', text='Cliente')
        self.tree_motos.heading('Marca', text='Marca')
        self.tree_motos.heading('Modelo', text='Modelo')
        self.tree_motos.heading('Año', text='Año')
        self.tree_motos.heading('Placa', text='Placa')
        self.tree_motos.heading('Color', text='Color')
        
        self.tree_motos.column('ID', width=50)
        self.tree_motos.column('Cliente', width=200)
        self.tree_motos.column('Marca', width=150)
        self.tree_motos.column('Modelo', width=150)
        self.tree_motos.column('Año', width=80)
        self.tree_motos.column('Placa', width=120)
        self.tree_motos.column('Color', width=100)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree_motos.yview)
        self.tree_motos.configure(yscrollcommand=scrollbar.set)
        
        self.tree_motos.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y')
        
    def crear_tab_servicios(self):
        frame_form = tk.LabelFrame(self.tab_servicios, text="Registrar Servicio/Reparacion", 
                                   bg='#ecf0f1', font=('Arial', 11, 'bold'), padx=20, pady=20)
        frame_form.pack(fill='x', padx=20, pady=10)
        
        tk.Label(frame_form, text="Moto:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.combo_moto_servicio = ttk.Combobox(frame_form, width=40, font=('Arial', 10), state='readonly')
        self.combo_moto_servicio.grid(row=0, column=1, pady=5, padx=10, columnspan=3)
        
        tk.Label(frame_form, text="Tipo de Servicio:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=5)
        self.entry_tipo_servicio = tk.Entry(frame_form, width=43, font=('Arial', 10))
        self.entry_tipo_servicio.grid(row=1, column=1, pady=5, padx=10, columnspan=3)
        
        tk.Label(frame_form, text="Descripcion:", bg='#ecf0f1', font=('Arial', 10)).grid(row=2, column=0, sticky='nw', pady=5)
        self.text_descripcion_servicio = tk.Text(frame_form, width=43, height=4, font=('Arial', 10))
        self.text_descripcion_servicio.grid(row=2, column=1, pady=5, padx=10, columnspan=3)
        
        tk.Label(frame_form, text="Costo:", bg='#ecf0f1', font=('Arial', 10)).grid(row=3, column=0, sticky='w', pady=5)
        self.entry_costo_servicio = tk.Entry(frame_form, width=20, font=('Arial', 10))
        self.entry_costo_servicio.grid(row=3, column=1, pady=5, padx=10, sticky='w')
        
        tk.Label(frame_form, text="Estado:", bg='#ecf0f1', font=('Arial', 10)).grid(row=3, column=2, sticky='w', pady=5)
        self.combo_estado_servicio = ttk.Combobox(frame_form, width=17, font=('Arial', 10), 
                                                  values=['Pendiente', 'En Proceso', 'Completado'], state='readonly')
        self.combo_estado_servicio.grid(row=3, column=3, pady=5, padx=10, sticky='w')
        self.combo_estado_servicio.set('Pendiente')
        
        frame_botones = tk.Frame(frame_form, bg='#ecf0f1')
        frame_botones.grid(row=4, column=0, columnspan=4, pady=15)
        
        tk.Button(frame_botones, text="Registrar Servicio", command=self.agregar_servicio,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        tk.Button(frame_botones, text="Actualizar Estado", command=self.actualizar_estado_servicio,
                 bg='#f39c12', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        frame_lista = tk.LabelFrame(self.tab_servicios, text="Servicios Registrados", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_servicios = ttk.Treeview(frame_lista, columns=('ID', 'Fecha', 'Moto', 'Tipo', 'Descripcion', 'Costo', 'Estado'),
                                           show='headings', height=12)
        
        self.tree_servicios.heading('ID', text='ID')
        self.tree_servicios.heading('Fecha', text='Fecha')
        self.tree_servicios.heading('Moto', text='Moto')
        self.tree_servicios.heading('Tipo', text='Tipo de Servicio')
        self.tree_servicios.heading('Descripcion', text='Descripcion')
        self.tree_servicios.heading('Costo', text='Costo')
        self.tree_servicios.heading('Estado', text='Estado')
        
        self.tree_servicios.column('ID', width=50)
        self.tree_servicios.column('Fecha', width=100)
        self.tree_servicios.column('Moto', width=200)
        self.tree_servicios.column('Tipo', width=150)
        self.tree_servicios.column('Descripcion', width=250)
        self.tree_servicios.column('Costo', width=100)
        self.tree_servicios.column('Estado', width=100)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree_servicios.yview)
        self.tree_servicios.configure(yscrollcommand=scrollbar.set)
        
        self.tree_servicios.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y')
        
    def crear_tab_repuestos(self):
        frame_form = tk.LabelFrame(self.tab_repuestos, text="Gestion de Repuestos", 
                                   bg='#ecf0f1', font=('Arial', 11, 'bold'), padx=20, pady=20)
        frame_form.pack(fill='x', padx=20, pady=10)
        
        tk.Label(frame_form, text="Codigo:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.entry_codigo_repuesto = tk.Entry(frame_form, width=25, font=('Arial', 10))
        self.entry_codigo_repuesto.grid(row=0, column=1, pady=5, padx=10)
        
        tk.Label(frame_form, text="Nombre:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=2, sticky='w', pady=5)
        self.entry_nombre_repuesto = tk.Entry(frame_form, width=25, font=('Arial', 10))
        self.entry_nombre_repuesto.grid(row=0, column=3, pady=5, padx=10)
        
        tk.Label(frame_form, text="Descripcion:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=5)
        self.entry_descripcion_repuesto = tk.Entry(frame_form, width=25, font=('Arial', 10))
        self.entry_descripcion_repuesto.grid(row=1, column=1, pady=5, padx=10)
        
        tk.Label(frame_form, text="Cantidad:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=2, sticky='w', pady=5)
        self.entry_cantidad_repuesto = tk.Entry(frame_form, width=25, font=('Arial', 10))
        self.entry_cantidad_repuesto.grid(row=1, column=3, pady=5, padx=10)
        
        tk.Label(frame_form, text="Precio Unitario:", bg='#ecf0f1', font=('Arial', 10)).grid(row=2, column=0, sticky='w', pady=5)
        self.entry_precio_repuesto = tk.Entry(frame_form, width=25, font=('Arial', 10))
        self.entry_precio_repuesto.grid(row=2, column=1, pady=5, padx=10)
        
        tk.Label(frame_form, text="Stock Minimo:", bg='#ecf0f1', font=('Arial', 10)).grid(row=2, column=2, sticky='w', pady=5)
        self.entry_stock_minimo = tk.Entry(frame_form, width=25, font=('Arial', 10))
        self.entry_stock_minimo.grid(row=2, column=3, pady=5, padx=10)
        
        frame_botones = tk.Frame(frame_form, bg='#ecf0f1')
        frame_botones.grid(row=3, column=0, columnspan=4, pady=15)
        
        tk.Button(frame_botones, text="Agregar Repuesto", command=self.agregar_repuesto,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        tk.Button(frame_botones, text="Ajustar Stock", command=self.ajustar_stock,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        frame_lista = tk.LabelFrame(self.tab_repuestos, text="Inventario de Repuestos", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_repuestos = ttk.Treeview(frame_lista, columns=('Codigo', 'Nombre', 'Descripcion', 'Cantidad', 'Precio', 'Stock Min', 'Estado'),
                                           show='headings', height=12)
        
        self.tree_repuestos.heading('Codigo', text='Codigo')
        self.tree_repuestos.heading('Nombre', text='Nombre')
        self.tree_repuestos.heading('Descripcion', text='Descripcion')
        self.tree_repuestos.heading('Cantidad', text='Cantidad')
        self.tree_repuestos.heading('Precio', text='Precio Unit.')
        self.tree_repuestos.heading('Stock Min', text='Stock Minimo')
        self.tree_repuestos.heading('Estado', text='Estado')
        
        self.tree_repuestos.column('Codigo', width=100)
        self.tree_repuestos.column('Nombre', width=200)
        self.tree_repuestos.column('Descripcion', width=250)
        self.tree_repuestos.column('Cantidad', width=100)
        self.tree_repuestos.column('Precio', width=100)
        self.tree_repuestos.column('Stock Min', width=100)
        self.tree_repuestos.column('Estado', width=100)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree_repuestos.yview)
        self.tree_repuestos.configure(yscrollcommand=scrollbar.set)
        
        self.tree_repuestos.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y')
        
    def crear_tab_citas(self):
        frame_form = tk.LabelFrame(self.tab_citas, text="Agendar Cita", 
                                   bg='#ecf0f1', font=('Arial', 11, 'bold'), padx=20, pady=20)
        frame_form.pack(fill='x', padx=20, pady=10)
        
        tk.Label(frame_form, text="Cliente:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.combo_cliente_cita = ttk.Combobox(frame_form, width=35, font=('Arial', 10), state='readonly')
        self.combo_cliente_cita.grid(row=0, column=1, pady=5, padx=10, columnspan=2)
        
        tk.Label(frame_form, text="Moto:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=5)
        self.combo_moto_cita = ttk.Combobox(frame_form, width=35, font=('Arial', 10), state='readonly')
        self.combo_moto_cita.grid(row=1, column=1, pady=5, padx=10, columnspan=2)
        
        tk.Label(frame_form, text="Fecha (DD/MM/YYYY):", bg='#ecf0f1', font=('Arial', 10)).grid(row=2, column=0, sticky='w', pady=5)
        self.entry_fecha_cita = tk.Entry(frame_form, width=20, font=('Arial', 10))
        self.entry_fecha_cita.grid(row=2, column=1, pady=5, padx=10, sticky='w')
        
        tk.Label(frame_form, text="Hora (HH:MM):", bg='#ecf0f1', font=('Arial', 10)).grid(row=2, column=2, sticky='w', pady=5)
        self.entry_hora_cita = tk.Entry(frame_form, width=15, font=('Arial', 10))
        self.entry_hora_cita.grid(row=2, column=3, pady=5, padx=10, sticky='w')
        
        tk.Label(frame_form, text="Motivo:", bg='#ecf0f1', font=('Arial', 10)).grid(row=3, column=0, sticky='nw', pady=5)
        self.text_motivo_cita = tk.Text(frame_form, width=38, height=3, font=('Arial', 10))
        self.text_motivo_cita.grid(row=3, column=1, pady=5, padx=10, columnspan=3)
        
        frame_botones = tk.Frame(frame_form, bg='#ecf0f1')
        frame_botones.grid(row=4, column=0, columnspan=4, pady=15)
        
        tk.Button(frame_botones, text="Agendar Cita", command=self.agregar_cita,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        tk.Button(frame_botones, text="Cancelar Cita", command=self.cancelar_cita,
                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        frame_lista = tk.LabelFrame(self.tab_citas, text="Agenda de Citas", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_citas = ttk.Treeview(frame_lista, columns=('ID', 'Fecha', 'Hora', 'Cliente', 'Moto', 'Motivo', 'Estado'),
                                       show='headings', height=12)
        
        self.tree_citas.heading('ID', text='ID')
        self.tree_citas.heading('Fecha', text='Fecha')
        self.tree_citas.heading('Hora', text='Hora')
        self.tree_citas.heading('Cliente', text='Cliente')
        self.tree_citas.heading('Moto', text='Moto')
        self.tree_citas.heading('Motivo', text='Motivo')
        self.tree_citas.heading('Estado', text='Estado')
        
        self.tree_citas.column('ID', width=50)
        self.tree_citas.column('Fecha', width=100)
        self.tree_citas.column('Hora', width=80)
        self.tree_citas.column('Cliente', width=200)
        self.tree_citas.column('Moto', width=200)
        self.tree_citas.column('Motivo', width=250)
        self.tree_citas.column('Estado', width=100)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree_citas.yview)
        self.tree_citas.configure(yscrollcommand=scrollbar.set)
        
        self.tree_citas.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y')
        
    def crear_tab_facturas(self):
        frame_form = tk.LabelFrame(self.tab_facturas, text="Generar Factura", 
                                   bg='#ecf0f1', font=('Arial', 11, 'bold'), padx=20, pady=20)
        frame_form.pack(fill='x', padx=20, pady=10)
        
        tk.Label(frame_form, text="Cliente:", bg='#ecf0f1', font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.combo_cliente_factura = ttk.Combobox(frame_form, width=35, font=('Arial', 10), state='readonly')
        self.combo_cliente_factura.grid(row=0, column=1, pady=5, padx=10, columnspan=2)
        
        tk.Label(frame_form, text="Servicio:", bg='#ecf0f1', font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=5)
        self.combo_servicio_factura = ttk.Combobox(frame_form, width=35, font=('Arial', 10), state='readonly')
        self.combo_servicio_factura.grid(row=1, column=1, pady=5, padx=10, columnspan=2)
        
        tk.Label(frame_form, text="Subtotal:", bg='#ecf0f1', font=('Arial', 10)).grid(row=2, column=0, sticky='w', pady=5)
        self.entry_subtotal = tk.Entry(frame_form, width=20, font=('Arial', 10))
        self.entry_subtotal.grid(row=2, column=1, pady=5, padx=10, sticky='w')
        
        tk.Label(frame_form, text="IVA (%):", bg='#ecf0f1', font=('Arial', 10)).grid(row=2, column=2, sticky='w', pady=5)
        self.entry_iva = tk.Entry(frame_form, width=15, font=('Arial', 10))
        self.entry_iva.insert(0, "19")
        self.entry_iva.grid(row=2, column=3, pady=5, padx=10, sticky='w')
        
        tk.Label(frame_form, text="Total:", bg='#ecf0f1', font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky='w', pady=5)
        self.label_total = tk.Label(frame_form, text="$0.00", bg='#ecf0f1', font=('Arial', 12, 'bold'), fg='#27ae60')
        self.label_total.grid(row=3, column=1, pady=5, padx=10, sticky='w')
        
        tk.Button(frame_form, text="Calcular Total", command=self.calcular_total,
                 bg='#3498db', fg='white', font=('Arial', 9), 
                 padx=15, pady=3, cursor='hand2').grid(row=3, column=2, pady=5)
        
        tk.Label(frame_form, text="Metodo de Pago:", bg='#ecf0f1', font=('Arial', 10)).grid(row=4, column=0, sticky='w', pady=5)
        self.combo_metodo_pago = ttk.Combobox(frame_form, width=18, font=('Arial', 10), 
                                              values=['Efectivo', 'Tarjeta', 'Transferencia'], state='readonly')
        self.combo_metodo_pago.grid(row=4, column=1, pady=5, padx=10, sticky='w')
        self.combo_metodo_pago.set('Efectivo')
        
        frame_botones = tk.Frame(frame_form, bg='#ecf0f1')
        frame_botones.grid(row=5, column=0, columnspan=4, pady=15)
        
        tk.Button(frame_botones, text="Generar Factura", command=self.generar_factura,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), 
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        
        
        frame_lista = tk.LabelFrame(self.tab_facturas, text="Facturas Generadas", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_facturas = ttk.Treeview(frame_lista, columns=('N Factura', 'Fecha', 'Cliente', 'Servicio', 'Subtotal', 'IVA', 'Total', 'Metodo', 'Estado'),
                                          show='headings', height=12)
        
        self.tree_facturas.heading('N Factura', text='N Factura')
        self.tree_facturas.heading('Fecha', text='Fecha')
        self.tree_facturas.heading('Cliente', text='Cliente')
        self.tree_facturas.heading('Servicio', text='Servicio')
        self.tree_facturas.heading('Subtotal', text='Subtotal')
        self.tree_facturas.heading('IVA', text='IVA')
        self.tree_facturas.heading('Total', text='Total')
        self.tree_facturas.heading('Metodo', text='Metodo Pago')
        self.tree_facturas.heading('Estado', text='Estado')
        
        self.tree_facturas.column('N Factura', width=100)
        self.tree_facturas.column('Fecha', width=100)
        self.tree_facturas.column('Cliente', width=150)
        self.tree_facturas.column('Servicio', width=150)
        self.tree_facturas.column('Subtotal', width=100)
        self.tree_facturas.column('IVA', width=80)
        self.tree_facturas.column('Total', width=100)
        self.tree_facturas.column('Metodo', width=120)
        self.tree_facturas.column('Estado', width=100)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree_facturas.yview)
        self.tree_facturas.configure(yscrollcommand=scrollbar.set)
        
        self.tree_facturas.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y')
        
    def agregar_cliente(self):
        nombre = self.entry_nombre_cliente.get().strip()
        telefono = self.entry_telefono.get().strip()
        email = self.entry_email.get().strip()
        direccion = self.entry_direccion.get().strip()

        if not nombre or not telefono:
            messagebox.showwarning(
                "Advertencia",
                "El nombre y teléfono son obligatorios"
            )
            return

        try:
            agregar_cliente(nombre, telefono, email, direccion)

            self.cargar_clientes()
            self.actualizar_combos()
            self.limpiar_form_cliente()

            messagebox.showinfo("Éxito", "Cliente agregado correctamente")

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"No se pudo agregar el cliente:\n{e}"
        )
    def actualizar_lista_clientes(self):
        for item in self.tree_clientes.get_children():
            self.tree_clientes.delete(item)
        self.clientes = obtener_clientes()

        for cliente in self.clientes:
        #     self.tree_clientes.insert('', 'end', values=(
        #         cliente['id'],
        #         cliente['nombre'],
        #         cliente['telefono'],
        #         cliente['email'],
        #         cliente['direccion']
        #     ))        
            try:
                self.tree_clientes.insert('', 'end', values=(
                cliente[0], cliente[1], cliente[2], cliente[3], cliente[4]
            ))
            except TypeError:
                self.tree_clientes.insert('', 'end', values=(
                cliente['id'], cliente['nombre'], cliente['telefono'], 
                cliente['email'], cliente['direccion']
            ))
        
        
    def limpiar_form_cliente(self):
        self.entry_nombre_cliente.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_direccion.delete(0, tk.END)
    
    def eliminar_cliente(self):
        seleccion = self.tree_clientes.selection()

        if not seleccion:
            messagebox.showwarning(
                "Advertencia",
                "Seleccione un cliente de la lista"
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Está seguro de eliminar el cliente seleccionado?"
        )

        if not confirmar:
            return

        item = self.tree_clientes.item(seleccion[0])
        cliente_id = item["values"][0]

        try:
            conn = sqlite3.connect(ruta_db())
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM clientes WHERE id = ?",
                (cliente_id,)
            )
            conn.commit()
            conn.close()

            self.actualizar_lista_clientes()
            messagebox.showinfo("Éxito", "Cliente eliminado correctamente")

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"No se pudo eliminar el cliente:\n{e}"
        )
        
        
    def cargar_clientes(self):
        for item in self.tree_clientes.get_children():
            self.tree_clientes.delete(item)

        clientes = obtener_clientes()

        for cliente in clientes:
            self.tree_clientes.insert('', 'end', values=cliente)
        try:
            # Usamos la función que importaste al inicio desde database.clientes_db
            self.clientes = obtener_clientes()
            self.actualizar_lista_clientes()
        except Exception as e:
            print(f"Error al cargar clientes: {e}")

    def actualizar_lista_clientes(self):
        for item in self.tree_clientes.get_children():
            self.tree_clientes.delete(item)

        clientes = obtener_clientes()

        for cliente in clientes:
            self.tree_clientes.insert('', 'end', values=cliente)


    def cargar_clientes_combo_motos(self):
        clientes = obtener_clientes()

        self.clientes_mapa = {}  # nombre → id
        nombres = []

        for cliente_id, nombre in clientes:
            nombres.append(nombre)
            self.clientes_mapa[nombre] = cliente_id

        self.combo_cliente_moto["values"] = nombres

        if nombres:
            self.combo_cliente_moto.current(0)


   

    
    # def agregar_moto(self):
    #     cliente_sel = self.combo_cliente_moto.get()
    #     if not cliente_sel:
    #         messagebox.showwarning("Advertencia", "Debe seleccionar un cliente")
    #         return
        
    #     cliente_id = int(cliente_sel.split(' - ')[0])
    def agregar_moto(self):
        seleccion = self.combo_cliente_moto.get() # Esto trae "1 - Juan Perez"
        if not seleccion:
                messagebox.showwarning("Error", "Debes seleccionar un cliente")
                return
        
    # Extraemos solo el ID (el número antes del guion)
        id_cliente = seleccion.split(" - ")[0]
        marca = self.entry_marca.get().strip()
        modelo = self.entry_modelo.get().strip()
        anio = self.entry_anio.get().strip()
        placa = self.entry_placa.get().strip()
        color = self.entry_color.get().strip()
        
        if not marca or not modelo or not placa:
            messagebox.showwarning("Advertencia", "Marca, modelo y placa son obligatorios")
            return
        
        moto = {
            'id': len(self.motos) + 1,
            'cliente_id': id_cliente,
            'marca': marca,
            'modelo': modelo,
            'anio': anio,
            'placa': placa,
            'color': color,
            'historial': []
        }
        
        self.motos.append(moto)
        self.actualizar_lista_motos()
        self.actualizar_combos()
        messagebox.showinfo("Exito", "Moto registrada correctamente")
        
    # def actualizar_lista_motos(self):
    #     for item in self.tree_motos.get_children():
    #         self.tree_motos.delete(item)
        
    #     for moto in self.motos:
    #         cliente = next((c for c in self.clientes if c['id'] == moto['cliente_id']), None)
    #         cliente_nombre = cliente['nombre'] if cliente else 'N/A'
            
    #         self.tree_motos.insert('', 'end', values=(
    #             moto['id'],
    #             cliente_nombre,
    #             moto['marca'],
    #             moto['modelo'],
    #             moto['anio'],
    #             moto['placa'],
    #             moto['color']
    #         ))
    def actualizar_lista_motos(self):
        for item in self.tree_motos.get_children():
            self.tree_motos.delete(item)

        # REVISIÓN DE SEGURIDAD
        for moto in self.motos:
            try:
                # Intentamos como si fuera diccionario
                id_cliente_en_moto = moto['cliente_id']
            except (TypeError, KeyError):
                # Si falla, es una tupla y el ID está en la posición 1
                id_cliente_en_moto = moto[1]

            # Buscamos al cliente en la lista global
            cliente_encontrado = None
            for c in self.clientes:
                try:
                    # Intentamos comparar por índice 0 (Tupla)
                    if c[0] == id_cliente_en_moto:
                        cliente_encontrado = c
                        break
                except (TypeError, KeyError):
                    # Intentamos comparar por llave 'id' (Diccionario)
                    if c['id'] == id_cliente_en_moto:
                        cliente_encontrado = c
                        break

            # Obtenemos el nombre del cliente
            if cliente_encontrado:
                try:
                    nombre_c = cliente_encontrado[1] # Tupla
                except (TypeError, KeyError):
                    nombre_c = cliente_encontrado['nombre'] # Diccionario
            else:
                nombre_c = "Desconocido"

            # Insertamos en la tabla de Motos
            # Ajusta moto[X] o moto['llave'] según lo que use tu DB
            try:
                self.tree_motos.insert('', 'end', values=(
                    moto[0], nombre_c, moto[2], moto[3], moto[4], moto[5], moto[6]
                ))
            except (TypeError, KeyError):
                self.tree_motos.insert('', 'end', values=(
                    moto['id'], nombre_c, moto['marca'], moto['modelo'], 
                    moto['anio'], moto['placa'], moto['color']
                ))
    
    def ver_historial_moto(self):
        seleccion = self.tree_motos.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar una moto")
            return
        
        item = self.tree_motos.item(seleccion[0])
        moto_id = item['values'][0]
        moto = next((m for m in self.motos if m['id'] == moto_id), None)
        
        if not moto:
            return
        
        servicios_moto = [s for s in self.servicios if s['moto_id'] == moto_id]
        
        ventana = tk.Toplevel(self.root)
        ventana.title(f"Historial - {moto['marca']} {moto['modelo']} ({moto['placa']})")
        ventana.geometry("800x400")
        ventana.configure(bg='#ecf0f1')
        
        frame = tk.Frame(ventana, bg='#ecf0f1')
        frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        tree = ttk.Treeview(frame, columns=('Fecha', 'Tipo', 'Descripcion', 'Costo', 'Estado'),
                           show='headings', height=15)
        
        tree.heading('Fecha', text='Fecha')
        tree.heading('Tipo', text='Tipo Servicio')
        tree.heading('Descripcion', text='Descripcion')
        tree.heading('Costo', text='Costo')
        tree.heading('Estado', text='Estado')
        
        tree.column('Fecha', width=100)
        tree.column('Tipo', width=150)
        tree.column('Descripcion', width=300)
        tree.column('Costo', width=100)
        tree.column('Estado', width=100)
        
        for servicio in servicios_moto:
            tree.insert('', 'end', values=(
                servicio['fecha'],
                servicio['tipo'],
                servicio['descripcion'],
                f"${servicio['costo']}",
                servicio['estado']
            ))
        
        scrollbar = ttk.Scrollbar(frame, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def agregar_servicio(self):
        moto_sel = self.combo_moto_servicio.get()
        if not moto_sel:
            messagebox.showwarning("Advertencia", "Debe seleccionar una moto")
            return
        
        moto_id = int(moto_sel.split(' - ')[0])
        tipo = self.entry_tipo_servicio.get().strip()
        descripcion = self.text_descripcion_servicio.get("1.0", tk.END).strip()
        costo = self.entry_costo_servicio.get().strip()
        estado = self.combo_estado_servicio.get()
        
        if not tipo or not descripcion or not costo:
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
            return
        
        try:
            costo = float(costo)
        except:
            messagebox.showerror("Error", "El costo debe ser un numero valido")
            return
        
        servicio = {
            'id': len(self.servicios) + 1,
            'moto_id': moto_id,
            'fecha': datetime.now().strftime("%d/%m/%Y"),
            'tipo': tipo,
            'descripcion': descripcion,
            'costo': costo,
            'estado': estado
        }
        
        self.servicios.append(servicio)
        self.actualizar_lista_servicios()
        self.actualizar_combos()
        messagebox.showinfo("Exito", "Servicio registrado correctamente")
        
    def actualizar_estado_servicio(self):
        seleccion = self.tree_servicios.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar un servicio")
            return
        
        item = self.tree_servicios.item(seleccion[0])
        servicio_id = item['values'][0]
        
        nuevo_estado = simpledialog.askstring("Actualizar Estado", 
                                              "Ingrese el nuevo estado (Pendiente/En Proceso/Completado):",
                                              parent=self.root)
        
        if nuevo_estado and nuevo_estado in ['Pendiente', 'En Proceso', 'Completado']:
            for servicio in self.servicios:
                if servicio['id'] == servicio_id:
                    servicio['estado'] = nuevo_estado
                    break
            
            self.actualizar_lista_servicios()
            messagebox.showinfo("Exito", "Estado actualizado correctamente")
        else:
            messagebox.showwarning("Advertencia", "Estado no valido")
    
    def actualizar_lista_servicios(self):
        for item in self.tree_servicios.get_children():
            self.tree_servicios.delete(item)
        
        for servicio in self.servicios:
            moto = next((m for m in self.motos if m['id'] == servicio['moto_id']), None)
            moto_info = f"{moto['marca']} {moto['modelo']} - {moto['placa']}" if moto else 'N/A'
            
            self.tree_servicios.insert('', 'end', values=(
                servicio['id'],
                servicio['fecha'],
                moto_info,
                servicio['tipo'],
                servicio['descripcion'],
                f"${servicio['costo']}",
                servicio['estado']
            ))
    
    def agregar_repuesto(self):
        codigo = self.entry_codigo_repuesto.get().strip()
        nombre = self.entry_nombre_repuesto.get().strip()
        descripcion = self.entry_descripcion_repuesto.get().strip()
        cantidad = self.entry_cantidad_repuesto.get().strip()
        precio = self.entry_precio_repuesto.get().strip()
        stock_min = self.entry_stock_minimo.get().strip()
        
        if not all([codigo, nombre, cantidad, precio, stock_min]):
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
            return
        
        try:
            cantidad = int(cantidad)
            precio = float(precio)
            stock_min = int(stock_min)
        except:
            messagebox.showerror("Error", "Cantidad, precio y stock minimo deben ser numeros validos")
            return
        
        repuesto = {
            'codigo': codigo,
            'nombre': nombre,
            'descripcion': descripcion,
            'cantidad': cantidad,
            'precio': precio,
            'stock_minimo': stock_min
        }
        
        self.repuestos.append(repuesto)
        self.actualizar_lista_repuestos()
        messagebox.showinfo("Exito", "Repuesto agregado correctamente")
        
    def ajustar_stock(self):
        seleccion = self.tree_repuestos.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar un repuesto")
            return
        
        item = self.tree_repuestos.item(seleccion[0])
        codigo = item['values'][0]
        
        ajuste = simpledialog.askinteger("Ajustar Stock", 
                                        "Ingrese la cantidad a ajustar (positivo para agregar, negativo para restar):",
                                        parent=self.root)
        
        if ajuste is not None:
            for repuesto in self.repuestos:
                if repuesto['codigo'] == codigo:
                    repuesto['cantidad'] += ajuste
                    if repuesto['cantidad'] < 0:
                        repuesto['cantidad'] = 0
                    break
            
            self.actualizar_lista_repuestos()
            messagebox.showinfo("Exito", "Stock ajustado correctamente")
    
    def actualizar_lista_repuestos(self):
        for item in self.tree_repuestos.get_children():
            self.tree_repuestos.delete(item)
        
        for repuesto in self.repuestos:
            estado = "OK" if repuesto['cantidad'] >= repuesto['stock_minimo'] else "BAJO"
            
            self.tree_repuestos.insert('', 'end', values=(
                repuesto['codigo'],
                repuesto['nombre'],
                repuesto['descripcion'],
                repuesto['cantidad'],
                f"${repuesto['precio']}",
                repuesto['stock_minimo'],
                estado
            ))
    
    def agregar_cita(self):
        cliente_sel = self.combo_cliente_cita.get()
        moto_sel = self.combo_moto_cita.get()
        
        if not cliente_sel or not moto_sel:
            messagebox.showwarning("Advertencia", "Debe seleccionar cliente y moto")
            return
        
        fecha = self.entry_fecha_cita.get().strip()
        hora = self.entry_hora_cita.get().strip()
        motivo = self.text_motivo_cita.get("1.0", tk.END).strip()
        
        if not all([fecha, hora, motivo]):
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
            return
        
        cliente_id = int(cliente_sel.split(' - ')[0])
        moto_id = int(moto_sel.split(' - ')[0])
        
        cita = {
            'id': len(self.citas) + 1,
            'cliente_id': cliente_id,
            'moto_id': moto_id,
            'fecha': fecha,
            'hora': hora,
            'motivo': motivo,
            'estado': 'Programada'
        }
        
        self.citas.append(cita)
        self.actualizar_lista_citas()
        messagebox.showinfo("Exito", "Cita agendada correctamente")
        
    def cancelar_cita(self):
        seleccion = self.tree_citas.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar una cita")
            return
        
        if messagebox.askyesno("Confirmar", "Esta seguro de cancelar esta cita?"):
            item = self.tree_citas.item(seleccion[0])
            cita_id = item['values'][0]
            
            for cita in self.citas:
                if cita['id'] == cita_id:
                    cita['estado'] = 'Cancelada'
                    break
            
            self.actualizar_lista_citas()
            messagebox.showinfo("Exito", "Cita cancelada")
    def cargar_citas(self):
        """
        Carga las citas desde la base de datos o desde memoria
        """
        try:
            # SI las citas vienen de la base de datos
            from database.citas_db import obtener_citas
            self.citas = obtener_citas()
        except Exception:
            # SI aún usas memoria (lista)
            self.citas = self.citas
        

    
    def actualizar_lista_citas(self):
        for item in self.tree_citas.get_children():
            self.tree_citas.delete(item)
        
        self.cargar_citas()
        for cita in self.citas:
            id_cliente_cita = cita[1] if isinstance(cita, (tuple, list)) else cita.get('cliente_id')
            cliente = next((c for c in self.clientes if (c[0] if isinstance(c, (tuple, list)) else c.get('id')) == id_cliente_cita), None)
            nombre_c = (cliente[1] if isinstance(cliente, (tuple, list)) else cliente.get('nombre')) if cliente else "Desconocido"

            if isinstance(cita, (tuple, list)):
                self.tree_citas.insert('', 'end', values=(cita[0], nombre_c, cita[2], cita[3], cita[4], cita[5]))
            else:
                self.tree_citas.insert('', 'end', values=(cita['id'], nombre_c, cita['moto_id'], cita['fecha'], cita['hora'], cita['motivo']))
        
    def calcular_total(self):
        try:
            subtotal = float(self.entry_subtotal.get())
            iva_porcentaje = float(self.entry_iva.get())
            
            iva = subtotal * (iva_porcentaje / 100)
            total = subtotal + iva
            
            self.label_total.config(text=f"${total:.2f}")
        except:
            messagebox.showerror("Error", "Verifique que los valores sean numeros validos")
    def cargar_facturas(self):
        try:
            from database.facturas_db import obtener_facturas
            self.facturas = obtener_facturas()
        except Exception as e:
            print("Error al cargar facturas:", e)
            self.facturas = []
        
    
    def generar_factura(self):
        cliente_sel = self.combo_cliente_factura.get()
        servicio_sel = self.combo_servicio_factura.get()

        if not cliente_sel or not servicio_sel:
            messagebox.showwarning("Advertencia", "Debe seleccionar cliente y servicio")
            return

        try:
            subtotal = float(self.entry_subtotal.get())
            iva_porcentaje = float(self.entry_iva.get())
        except:
            messagebox.showerror("Error", "Verifique los valores numéricos")
            return

        cliente_id, cliente_nombre = cliente_sel.split(' - ', 1)
        servicio_id, servicio_nombre = servicio_sel.split(' - ', 1)
        metodo = self.combo_metodo_pago.get()

        iva = subtotal * (iva_porcentaje / 100)
        total = subtotal + iva

        factura = {
            'numero': f"F-{len(self.facturas) + 1:04d}",
            'fecha': datetime.now().strftime("%d/%m/%Y"),
            'cliente_id': cliente_id,
            'cliente_nombre': cliente_nombre,
            'servicio_id': servicio_id,
            'servicio_nombre': servicio_nombre,
            'subtotal': subtotal,
            'iva': iva,
            'total': total,
            'metodo_pago': metodo,
            'estado': 'Pagada'
        }

        # Guardar en memoria
        self.facturas.append(factura)
        self.actualizar_lista_facturas()

        # Generar PDF
        ruta_pdf = generar_factura_pdf(factura)

        messagebox.showinfo(
            "Factura generada",
            f"Factura creada correctamente:\n{ruta_pdf}"
        )

    def actualizar_lista_facturas(self):
        # Limpiar tabla
        for item in self.tree_facturas.get_children():
            self.tree_facturas.delete(item)

        # Cargar facturas
        self.cargar_facturas()

        for factura in self.facturas:

            # ===== FACTURA DESDE BD (tuple/list) =====
            if isinstance(factura, (tuple, list)):
                id_factura = factura[0]
                id_cliente = factura[1]
                fecha = factura[2]
                total = factura[3]
                estado = factura[4]

            # ===== FACTURA DESDE MEMORIA (dict) =====
            else:
                id_factura = factura.get('numero')
                id_cliente = factura.get('cliente_id')
                fecha = factura.get('fecha')
                total = factura.get('total')
                estado = factura.get('estado')

            # Buscar cliente
            cliente = next(
                (c for c in self.clientes
                if (c[0] if isinstance(c, (tuple, list)) else c.get('id')) == id_cliente),
                None
            )

            nombre_cliente = (
                cliente[1] if isinstance(cliente, (tuple, list))
                else cliente.get('nombre')
            ) if cliente else "Desconocido"

            # Insertar en Treeview
            self.tree_facturas.insert(
                '',
                'end',
                values=(id_factura, nombre_cliente, fecha, total, estado)
            )



    def actualizar_combo_motos(self, event=None):
        # Cargamos clientes para tener lo último de la DB
        self.cargar_clientes() 
        
        lista_formateada = []
        for cliente in self.clientes:
            # cliente[0] = ID, cliente[1] = Nombre
            texto = f"{cliente[0]} - {cliente[1]}"
            lista_formateada.append(texto)
            
        self.combo_cliente_moto['values'] = lista_formateada        
    
    def actualizar_combos(self):
  
        # 1. Función interna para extraer datos sin errores
        def obtener_valor(obj, indice, llave):
            if isinstance(obj, dict):
                return obj.get(llave, "N/A")
            return obj[indice] if len(obj) > indice else "N/A"

        # 2. Actualizar Clientes
        clientes_lista = []
        for c in self.clientes:
            # ID está en 0 o 'id', Nombre en 1 o 'nombre'
            cid = obtener_valor(c, 0, 'id')
            cnombre = obtener_valor(c, 1, 'nombre')
            clientes_lista.append(f"{cid} - {cnombre}")

        self.combo_cliente_moto['values'] = clientes_lista
        self.combo_cliente_cita['values'] = clientes_lista
        self.combo_cliente_factura['values'] = clientes_lista
        
        # 3. Actualizar Motos (Donde salía el KeyError: 0)
        motos_lista = []
        for m in self.motos:
            mid = obtener_valor(m, 0, 'id')
            marca = obtener_valor(m, 2, 'marca')
            modelo = obtener_valor(m, 3, 'modelo')
            placa = obtener_valor(m, 5, 'placa')
            motos_lista.append(f"{mid} - {marca} {modelo} ({placa})")

        self.combo_moto_servicio['values'] = motos_lista
        self.combo_moto_cita['values'] = motos_lista
        
        # 4. Actualizar Servicios
        servicios_lista = []
        for s in self.servicios:
            estado = obtener_valor(s, 6, 'estado')
            if estado == 'Completado':
                sid = obtener_valor(s, 0, 'id')
                tipo = obtener_valor(s, 3, 'tipo')
                costo = obtener_valor(s, 5, 'costo')
                servicios_lista.append(f"{sid} - {tipo} (${costo})")

        self.combo_servicio_factura['values'] = servicios_lista
        
        # Llamamos a la función de apoyo por si existe
        if hasattr(self, 'actualizar_combo_motos'):
            self.actualizar_combo_motos()

    def guardar_datos(self):
        datos = {
            'clientes': self.clientes,
            'motos': self.motos,
            'servicios': self.servicios,
            'repuestos': self.repuestos,
            'citas': self.citas,
            'facturas': self.facturas
        }
        
        try:
            with open('taller_datos.json', 'w', encoding='utf-8') as f:
                json.dump(datos, f, indent=4, ensure_ascii=False)
            messagebox.showinfo("Exito", "Datos guardados correctamente")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron guardar los datos: {str(e)}")
    
    def cargar_datos(self):
        if os.path.exists('taller_datos.json'):
            try:
                with open('taller_datos.json', 'r', encoding='utf-8') as f:
                    datos = json.load(f)
                
                self.clientes = datos.get('clientes', [])
                self.motos = datos.get('motos', [])
                self.servicios = datos.get('servicios', [])
                self.repuestos = datos.get('repuestos', [])
                self.citas = datos.get('citas', [])
                self.facturas = datos.get('facturas', [])
                
                self.actualizar_lista_clientes()
                self.actualizar_lista_motos()
                self.actualizar_lista_servicios()
                self.actualizar_lista_repuestos()
                self.actualizar_lista_citas()
                self.actualizar_lista_facturas()
                self.actualizar_combos()
                self.cargar_clientes()
                
            except Exception as e:
                messagebox.showerror("Error", f"No se pudieron cargar los datos: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TallerMotos(root)
    root.mainloop()
