import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime
import os

# Base de datos
from database import clientes_db
import database.servicios_db as servicios_db
from database.servicios_db import actualizar_estado_servicio as db_actualizar_estado_servicio
from datetime import datetime


from database.clientes_db import (
    obtener_clientes,
    agregar_cliente as db_agregar_cliente
)
from database import clientes_db

from database.motos_db import agregar_moto as db_agregar_moto
from database.motos_db import obtener_todas_las_motos_con_cliente
from database.motos_db import obtener_motos_por_cliente
from database import motos_db



import database.servicios_db as servicios_db


from config import ruta_db

from database import repuestos_db
from database.repuestos_db import ajustar_stock_repuesto as db_ajustar_stock


from database import citas_db
from database import facturas_db
from database.repuestos_db import (
    obtener_repuestos,
    agregar_repuesto as db_agregar_repuesto
)


from database.citas_db import eliminar_cita


from database.citas_db import (
    obtener_citas,
    agregar_cita as db_agregar_cita

)
from database import servicios_db
from database.citas_db import cancelar_cita as db_cancelar_cita

from database.facturas_db import (
    obtener_facturas,
    agregar_factura as db_agregar_factura
)






class TallerMotos:
    def __init__(self, root):
        self.root = root
        servicios_db.crear_tabla_servicios()
        servicios_db.agregar_columna_fecha_si_no_existe()
        repuestos_db.crear_tabla_repuestos()
        citas_db.crear_tabla_citas()
        citas_db.agregar_columna_moto_si_no_existe()
        facturas_db.crear_tabla_facturas()

        self.root.title("Sistema de Gestión - Taller de Motos")
        self.root.geometry("1200x700")
        self.root.configure(bg='#2c3e50')
        
        # Crear interfaz principal
        self.crear_menu()
        self.crear_notebook()
        self.actualizar_lista_clientes()
        self.actualizar_lista_motos()
        self.actualizar_combo_moto_servicio()
        self.actualizar_combo_servicio_factura()
        self.notebook.bind("<<NotebookTabChanged>>", self.actualizar_facturacion)


        
        
    def crear_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        archivo_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=archivo_menu)
        archivo_menu.add_separator()
        archivo_menu.add_command(label="Salir", command=self.root.quit)
        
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
        btn_eliminar = tk.Button(
                frame_botones,
                text="Eliminar",
                command=self.eliminar_cliente,
                bg="red",
                fg="white"
            )
        btn_eliminar.pack(side="left", padx=5)

        
        frame_lista = tk.LabelFrame(self.tab_clientes, text="Clientes Registrados", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_clientes = ttk.Treeview(frame_lista, columns=('ID', 'Nombre', 'Telefono', 'Email', 'Direccion'),
                                         show='headings', height=15)
        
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
        btn_eliminar_moto = tk.Button(
            frame_botones,
            text="Eliminar Moto",
            bg="red",
            fg="white",
            command=self.eliminar_moto
        )
        btn_eliminar_moto.pack(side="left", padx=5)

                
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
        self.cargar_clientes_combo_moto()
        

    def cargar_clientes_combo_moto(self):
        clientes = obtener_clientes()

        # Diccionario: texto visible → id_cliente
        self.clientes_moto_dict = {
            f"{c['nombre']} - {c['telefono']}": c['id']
            for c in clientes
        }

        self.combo_cliente_moto["values"] = list(self.clientes_moto_dict.keys())
        self.cargar_clientes_en_combo()


    def cargar_clientes_en_combo(self):
        clientes = obtener_clientes()
        lista = [f"{c[0]} - {c[1]}" for c in clientes]  # id - nombre
        self.combo_cliente_moto['values'] = lista
    
        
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
        
        btn_eliminar_servicio = tk.Button(
            frame_botones,
            text="Eliminar Servicio",
            bg="red",
            fg="white",
            command=self.eliminar_servicio
            )
        btn_eliminar_servicio.pack(side="left", padx=5)

        
        frame_lista = tk.LabelFrame(self.tab_servicios, text="Servicios Registrados", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_servicios = ttk.Treeview(frame_lista, columns=('ID', 'Fecha', 'Moto', 'Tipo', 'Descripcion', 'Costo', 'Estado'),
                                           show='headings', height=12)
        
        self.actualizar_lista_servicios()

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
        self.actualizar_combo_moto_servicio()

        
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
        
        tk.Button(frame_botones, text="Eliminar Repuesto",
                 command=self.eliminar_repuesto,
                 bg="red", fg="white",
                 font=('Arial', 10, 'bold'),
                 padx=20, pady=5, cursor='hand2'
                 ).pack(side="left", padx=5)

        
        frame_lista = tk.LabelFrame(self.tab_repuestos, text="Inventario de Repuestos", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_repuestos = ttk.Treeview(frame_lista, columns=('Codigo', 'Nombre', 'Descripcion', 'Cantidad', 'Precio', 'Stock Min', 'Estado'),
                                           show='headings', height=12)
        self.actualizar_lista_repuestos()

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
        self.combo_cliente_cita.bind("<<ComboboxSelected>>", self.actualizar_motos_cita)
       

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
      
        
        tk.Button(frame_botones, text="Eliminar Cita", command=self.eliminar_cita_ui,
          bg='#e67e22', fg='white', font=('Arial', 10, 'bold'),
          padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        frame_lista = tk.LabelFrame(self.tab_citas, text="Agenda de Citas", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_citas = ttk.Treeview(frame_lista, columns=('ID', 'Fecha', 'Hora', 'Cliente', 'Moto', 'Motivo', 'Estado'),
                                       show='headings', height=12)
        self.actualizar_lista_citas()
        self.actualizar_combo_clientes_cita()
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
        self.actualizar_combo_clientes_cita()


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


        self.combo_cliente_factura.bind(
        "<<ComboboxSelected>>",
        self.actualizar_combo_servicio_factura
        )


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

        tk.Button(frame_botones, text="Descargar PDF", command=self.descargar_factura_pdf,
                 bg='#c0392b', fg='white', font=('Arial', 10, 'bold'),
                 padx=20, pady=5, cursor='hand2').pack(side='left', padx=5)
        
        frame_lista = tk.LabelFrame(self.tab_facturas, text="Facturas Generadas", 
                                    bg='#ecf0f1', font=('Arial', 11, 'bold'))
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.tree_facturas = ttk.Treeview(frame_lista, columns=('N Factura', 'Fecha', 'Cliente', 'Servicio', 'Subtotal', 'IVA', 'Total', 'Metodo', 'Estado'),
                                          show='headings', height=12)
        self.combo_cliente_factura.bind(
        "<<ComboboxSelected>>",
        self.actualizar_combo_servicio_factura
)

        self.actualizar_lista_facturas()
        
        self.cargar_clientes_factura()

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
            messagebox.showwarning("Advertencia", "El nombre y teléfono son obligatorios")
            return

        db_agregar_cliente(nombre, telefono, email, direccion)

        self.actualizar_lista_clientes()
        self.cargar_clientes_en_combo()       # refresca combo en pestaña Motos
        self.cargar_clientes_factura()        # refresca combo en pestaña Facturación
        self.actualizar_combo_clientes_cita() # refresca combo en pestaña Citas
        self.limpiar_form_cliente()

        messagebox.showinfo("Éxito", "Cliente agregado correctamente")
    def limpiar_form_cliente(self):
        self.entry_nombre_cliente.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_direccion.delete(0, tk.END)

    def eliminar_cliente(self):

        seleccionado = self.tree_clientes.selection()

        if not seleccionado:
            messagebox.showwarning("Advertencia", "Seleccione un cliente")
            return

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Está seguro de eliminar este cliente?"
        )

        if not confirmar:
            return

        item = self.tree_clientes.item(seleccionado[0])
        cliente_id = item['values'][0]

        clientes_db.eliminar_cliente(cliente_id)

        # ACTUALIZAR TODO LO QUE DEPENDE DE CLIENTES
        self.actualizar_lista_clientes()
        self.actualizar_lista_motos()
        self.actualizar_combo_cliente_factura()
        self.actualizar_combo_clientes_cita()

        messagebox.showinfo("Éxito", "Cliente eliminado correctamente")

        

      
 
    
    def agregar_moto(self):
        cliente_sel = self.combo_cliente_moto.get()
        if not cliente_sel:
            messagebox.showwarning("Advertencia", "Debe seleccionar un cliente")
            return

        cliente_id = int(cliente_sel.split(' - ')[0])
        marca = self.entry_marca.get().strip()
        modelo = self.entry_modelo.get().strip()
        anio = self.entry_anio.get().strip()
        placa = self.entry_placa.get().strip()
        color = self.entry_color.get().strip()

        if not marca or not modelo or not placa:
            messagebox.showwarning("Advertencia", "Marca, modelo y placa son obligatorios")
            return

        # Guardar en BD
        db_agregar_moto(cliente_id, marca, modelo, placa, anio, color)

        self.actualizar_lista_motos()
        self.actualizar_combo_moto_servicio()
        self.limpiar_form_moto()
       

        messagebox.showinfo("Éxito", "Moto registrada correctamente")

            

                

    
    def ver_historial_moto(self):
        seleccion = self.tree_motos.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar una moto")
            return

        item = self.tree_motos.item(seleccion[0])
        moto_id = item['values'][0]

        # Obtener datos actualizados desde BD
        motos = obtener_todas_las_motos_con_cliente()
        moto = next((m for m in motos if m['id'] == moto_id), None)

        if not moto:
            return

        servicios = servicios_db.obtener_servicios_con_moto()
        servicios_moto = [s for s in servicios if s['moto_id'] == moto_id]

        ventana = tk.Toplevel(self.root)
        ventana.title(f"Historial - {moto['marca']} {moto['modelo']} ({moto['placa']})")
        ventana.geometry("800x400")
        ventana.configure(bg='#ecf0f1')

        frame = tk.Frame(ventana, bg='#ecf0f1')
        frame.pack(fill='both', expand=True, padx=20, pady=20)

        tree = ttk.Treeview(
            frame,
            columns=('Fecha', 'Tipo', 'Descripcion', 'Costo', 'Estado'),
            show='headings',
            height=15
        )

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


    def limpiar_form_moto(self):
        self.combo_cliente_moto.set("")
        self.entry_marca.delete(0, "end")
        self.entry_modelo.delete(0, "end")
        self.entry_placa.delete(0, "end")
        self.entry_anio.delete(0, "end")
        self.entry_color.delete(0, "end")
        


    def eliminar_moto(self):

        seleccionado = self.tree_motos.selection()

        if not seleccionado:
            messagebox.showwarning("Advertencia", "Seleccione una moto")
            return

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Está seguro de eliminar esta moto?"
        )

        if not confirmar:
            return

        item = self.tree_motos.item(seleccionado[0])
        moto_id = item['values'][0]

        motos_db.eliminar_moto(moto_id)

        # Actualizar todo lo que depende de motos
        self.actualizar_lista_motos()
        self.actualizar_combo_moto_servicio()
        

        messagebox.showinfo("Éxito", "Moto eliminada correctamente")
    

        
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
            messagebox.showerror("Error", "El costo debe ser un número válido")
            return

        fecha = datetime.now().strftime("%d/%m/%Y")

        servicios_db.agregar_servicio(
                    moto_id,
                    fecha,
                    tipo,
                    descripcion,
                    costo,
                    estado,
                   
                )


        self.limpiar_form_servicio()
        self.actualizar_lista_servicios()
        self.actualizar_combo_servicio_factura()  # refresca servicios en Facturación

        messagebox.showinfo("Éxito", "Servicio registrado correctamente")


        
    def actualizar_estado_servicio(self):
        seleccion = self.tree_servicios.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar un servicio")
            return

        item = self.tree_servicios.item(seleccion[0])
        servicio_id = item['values'][0]

        nuevo_estado = simpledialog.askstring(
            "Actualizar Estado",
            "Ingrese el nuevo estado (Pendiente/En Proceso/Completado):",
            parent=self.root
        )

        if nuevo_estado and nuevo_estado in ['Pendiente', 'En Proceso', 'Completado']:

            
            db_actualizar_estado_servicio(servicio_id, nuevo_estado)

            self.actualizar_lista_servicios()

            messagebox.showinfo("Éxito", "Estado actualizado correctamente")
        else:
            messagebox.showwarning("Advertencia", "Estado no válido")



    def actualizar_lista_servicios(self):
        self.servicios = servicios_db.obtener_servicios_con_moto()

        self.tree_servicios.delete(*self.tree_servicios.get_children())

        for s in self.servicios:
            self.tree_servicios.insert("", "end", values=(
                s['id'],
                s['fecha'],  
                f"{s['marca']} {s['modelo']} ({s['placa']})",
                s['tipo'],
                s['descripcion'],
                s['costo'],
                s['estado']
            ))


    def limpiar_form_servicio(self):
        self.combo_moto_servicio.set("")
        self.entry_tipo_servicio.delete(0, tk.END)
        self.text_descripcion_servicio.delete("1.0", tk.END)
        self.entry_costo_servicio.delete(0, tk.END)
        self.combo_estado_servicio.set("")

    def eliminar_servicio(self):

        seleccionado = self.tree_servicios.selection()

        if not seleccionado:
            messagebox.showwarning("Advertencia", "Seleccione un servicio")
            return

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Está seguro de eliminar este servicio?"
        )

        if not confirmar:
            return

        item = self.tree_servicios.item(seleccionado[0])
        servicio_id = item['values'][0]

        servicios_db.eliminar_servicio(servicio_id)

        self.actualizar_lista_servicios()

        messagebox.showinfo("Éxito", "Servicio eliminado correctamente")
    

    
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
            messagebox.showerror("Error", "Cantidad, precio y stock mínimo deben ser números válidos")
            return

       
        db_agregar_repuesto(codigo, nombre, descripcion, cantidad, precio, stock_min)

       
        self.actualizar_lista_repuestos()

        
        self.limpiar_form_repuesto()

        messagebox.showinfo("Éxito", "Repuesto agregado correctamente")

    def ajustar_stock(self):
        seleccion = self.tree_repuestos.selection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un repuesto")
            return

        item = self.tree_repuestos.item(seleccion[0])
        codigo = item['values'][0]
        cantidad_actual = int(item['values'][3])

        ajuste = simpledialog.askinteger(
            "Ajustar Stock",
            "Ingrese la nueva cantidad:",
            parent=self.root
        )

        if ajuste is None:
            return

       
        db_ajustar_stock(codigo, ajuste)

       
        self.actualizar_lista_repuestos()

        messagebox.showinfo("Éxito", "Stock actualizado correctamente")


    def eliminar_repuesto(self):
        seleccionado = self.tree_repuestos.selection()
        if not seleccionado:
            messagebox.showwarning("Advertencia", "Seleccione un repuesto")
            return

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Está seguro de eliminar este repuesto?"
        )
        if not confirmar:
            return

        item = self.tree_repuestos.item(seleccionado[0])
        codigo = item['values'][0]  

        repuestos_db.eliminar_repuesto(codigo)

        
        self.tree_repuestos.delete(seleccionado[0])

        messagebox.showinfo("Éxito", "Repuesto eliminado correctamente")

        
    
   
    def actualizar_lista_clientes(self):
        
        for item in self.tree_clientes.get_children():
            self.tree_clientes.delete(item)

        
        clientes = obtener_clientes()

        
        for cliente in clientes:
            self.tree_clientes.insert('', 'end', values=(
                cliente['id'],
                cliente['nombre'],
                cliente['telefono'],
                cliente['email'],
                cliente['direccion']
            ))

        # Actualizar combo de motos
        lista = [f"{c['id']} - {c['nombre']}" for c in clientes]
        self.combo_cliente_moto['values'] = lista

    def actualizar_lista_motos(self):
        motos = motos_db.obtener_todas_las_motos_con_cliente()

        self.tree_motos.delete(*self.tree_motos.get_children())

        for moto in motos:
            self.tree_motos.insert('', 'end', values=(
                moto['id'],
                moto['nombre_cliente'],
                moto['marca'],
                moto['modelo'],
                moto['placa'],
                moto['anio'],
                moto['color']
            ))


        
    def actualizar_lista_repuestos(self):
        repuestos = obtener_repuestos()

        self.tree_repuestos.delete(*self.tree_repuestos.get_children())

        for r in repuestos:
            estado = "OK" if r['cantidad'] >= r['stock_minimo'] else "BAJO"

            self.tree_repuestos.insert('', 'end', values=(
                r['codigo'],
                r['nombre'],
                r['descripcion'],
                r['cantidad'],
                f"${r['precio']}",
                r['stock_minimo'],
                estado
            ))

    def limpiar_form_repuesto(self):
            self.entry_codigo_repuesto.delete(0, tk.END)
            self.entry_nombre_repuesto.delete(0, tk.END)
            self.entry_descripcion_repuesto.delete(0, tk.END)
            self.entry_cantidad_repuesto.delete(0, tk.END)
            self.entry_precio_repuesto.delete(0, tk.END)
            self.entry_stock_minimo.delete(0, tk.END)


    def agregar_cita(self):
        

        cliente_sel = self.combo_cliente_cita.get()
        moto_sel = self.combo_moto_cita.get()

        print("Cliente get():", repr(cliente_sel))
        print("Moto get():", repr(moto_sel))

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

        # Guardar en BD
        citas_db.agregar_cita(cliente_id, moto_id, fecha, hora, motivo)

        self.actualizar_lista_citas()

        messagebox.showinfo("Éxito", "Cita agendada correctamente")


    def actualizar_motos_cita(self, event=None):
        cliente_sel = self.combo_cliente_cita.get()

        if not cliente_sel:
            return

        cliente_id = int(cliente_sel.split(' - ')[0])

        motos = motos_db.obtener_motos_por_cliente(cliente_id)

        lista_motos = []

        for moto in motos:
            texto = f"{moto['id']} - {moto['marca']} {moto['modelo']} ({moto['placa']})"
            lista_motos.append(texto)

        self.combo_moto_cita['values'] = lista_motos

        if lista_motos:
            self.combo_moto_cita.current(0)
    
    def actualizar_lista_citas(self):
        citas = citas_db.obtener_citas()

        self.tree_citas.delete(*self.tree_citas.get_children())

        for cita in citas:
            moto_info = f"{cita['marca']} {cita['modelo']}"

            self.tree_citas.insert('', 'end', values=(
                cita['id'],
                cita['fecha'],
                cita['hora'],
                cita['cliente'],
                moto_info,
                cita['motivo'],
                cita['estado']
            ))
    def cancelar_cita(self):
        seleccion = self.tree_citas.selection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar una cita")
            return

        if messagebox.askyesno("Confirmar", "¿Está seguro de cancelar esta cita?"):
            item = self.tree_citas.item(seleccion[0])
            cita_id = item['values'][0]

            db_cancelar_cita(cita_id)

            self.actualizar_lista_citas()

            messagebox.showinfo("Éxito", "Cita cancelada correctamente")


    def eliminar_cita_ui(self):
                seleccionado = self.tree_citas.selection()
                if not seleccionado:
                    messagebox.showwarning("Advertencia", "Seleccione una cita")
                    return

                confirmar = messagebox.askyesno("Confirmar", "¿Está seguro de eliminar esta cita?")
                if not confirmar:
                    return

                item = self.tree_citas.item(seleccionado[0])
                id_cita = item['values'][0]

                # Llamar a la función que elimina de la BD
                eliminar_cita(id_cita)

                # Eliminar de la UI
                self.tree_citas.delete(seleccionado[0])
                messagebox.showinfo("Éxito", "Cita eliminada correctamente")

        
            

    
    def calcular_total(self):
        try:
            subtotal = float(self.entry_subtotal.get())
            iva_porcentaje = float(self.entry_iva.get())
            
            iva = subtotal * (iva_porcentaje / 100)
            total = subtotal + iva
            
            self.label_total.config(text=f"${total:.2f}")
        except:
            messagebox.showerror("Error", "Verifique que los valores sean numeros validos")
    def generar_factura(self):

        cliente_sel = self.combo_cliente_factura.get()
        servicio_sel = self.combo_servicio_factura.get()

        if not cliente_sel or not servicio_sel:
            messagebox.showwarning("Advertencia", "Debe seleccionar cliente y servicio")
            return

        cliente_id = int(cliente_sel.split(' - ')[0])
        servicio_id = int(servicio_sel.split(' - ')[0])

        # Obtener datos reales del servicio
        servicios = servicios_db.obtener_servicios_por_cliente(cliente_id)

        servicio = next((s for s in servicios if s['id'] == servicio_id), None)

        if not servicio:
            messagebox.showerror("Error", "Servicio no encontrado")
            return

        subtotal = float(servicio['costo'])
        iva = subtotal * 0.19  # 19% IVA
        total = subtotal + iva

        fecha = datetime.now().strftime("%d/%m/%Y")

        facturas_db.agregar_factura(
            cliente_id,
            servicio_id,
            subtotal,
            iva,
            total,
            fecha
        )

        # Cambiar estado del servicio a Facturado
        servicios_db.actualizar_estado_servicio(servicio_id, "Facturado")

        self.actualizar_lista_facturas()
        self.actualizar_combo_servicio_factura()

        messagebox.showinfo("Éxito", "Factura generada correctamente")

    def descargar_factura_pdf(self):
        """Genera un PDF de la factura seleccionada en la tabla."""
        seleccion = self.tree_facturas.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione una factura de la lista para descargar")
            return

        item = self.tree_facturas.item(seleccion[0])
        vals = item['values']
        factura_id = vals[0]
        fecha      = vals[1]
        cliente    = vals[2]
        servicio   = vals[3]
        subtotal   = vals[4]
        iva        = vals[5]
        total      = vals[6]
        metodo     = vals[7]
        estado     = vals[8]

        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib import colors
            from reportlab.lib.units import cm
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, HRFlowable
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.enums import TA_CENTER, TA_RIGHT
            import tkinter.filedialog as fd

            ruta = fd.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF", "*.pdf")],
                initialfile=f"Factura_{factura_id}_{str(cliente).replace(' ','_')}.pdf",
                title="Guardar factura como..."
            )
            if not ruta:
                return

            doc = SimpleDocTemplate(ruta, pagesize=A4,
                                    rightMargin=2*cm, leftMargin=2*cm,
                                    topMargin=2*cm, bottomMargin=2*cm)
            styles = getSampleStyleSheet()
            story = []

            estilo_titulo = ParagraphStyle('titulo', fontSize=22, fontName='Helvetica-Bold',
                                           textColor=colors.HexColor('#2c3e50'), alignment=TA_CENTER)
            estilo_sub    = ParagraphStyle('sub', fontSize=11, fontName='Helvetica',
                                           textColor=colors.HexColor('#7f8c8d'), alignment=TA_CENTER)
            estilo_bold   = ParagraphStyle('bold', fontSize=10, fontName='Helvetica-Bold')
            estilo_right  = ParagraphStyle('right', fontSize=10, fontName='Helvetica', alignment=TA_RIGHT)
            estilo_normal = styles['Normal']
            estilo_pie    = ParagraphStyle('pie', fontSize=9, fontName='Helvetica',
                                           textColor=colors.HexColor('#95a5a6'), alignment=TA_CENTER)

            story.append(Paragraph("TALLER DE MOTOS", estilo_titulo))
            story.append(Paragraph("Servicio técnico especializado en motocicletas", estilo_sub))
            story.append(Spacer(1, 0.4*cm))
            story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#2c3e50')))
            story.append(Spacer(1, 0.4*cm))

            info_data = [
                [Paragraph(f"<b>Factura N°:</b> {factura_id}", estilo_bold),
                 Paragraph(f"<b>Fecha:</b> {fecha}", estilo_right)],
                [Paragraph(f"<b>Cliente:</b> {cliente}", estilo_bold),
                 Paragraph(f"<b>Estado:</b> {estado}", estilo_right)],
            ]
            tabla_info = Table(info_data, colWidths=[9*cm, 8*cm])
            tabla_info.setStyle(TableStyle([
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ]))
            story.append(tabla_info)
            story.append(Spacer(1, 0.5*cm))
            story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#bdc3c7')))
            story.append(Spacer(1, 0.4*cm))

            story.append(Paragraph("<b>DETALLE DEL SERVICIO</b>", estilo_bold))
            story.append(Spacer(1, 0.3*cm))

            detalle_data = [
                ["Descripción", "Cantidad", "Valor"],
                [str(servicio), "1", str(subtotal)],
            ]
            tabla_det = Table(detalle_data, colWidths=[10*cm, 3*cm, 4*cm])
            tabla_det.setStyle(TableStyle([
                ('BACKGROUND',  (0,0), (-1,0), colors.HexColor('#2c3e50')),
                ('TEXTCOLOR',   (0,0), (-1,0), colors.white),
                ('FONTNAME',    (0,0), (-1,0), 'Helvetica-Bold'),
                ('FONTSIZE',    (0,0), (-1,-1), 10),
                ('ALIGN',       (1,0), (-1,-1), 'CENTER'),
                ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#ecf0f1')]),
                ('GRID',        (0,0), (-1,-1), 0.5, colors.HexColor('#bdc3c7')),
                ('BOTTOMPADDING',(0,0),(-1,-1), 8),
                ('TOPPADDING',  (0,0), (-1,-1), 8),
            ]))
            story.append(tabla_det)
            story.append(Spacer(1, 0.5*cm))

            totales_data = [
                ["Subtotal:", str(subtotal)],
                ["IVA (19%):", str(iva)],
                ["TOTAL:", str(total)],
            ]
            tabla_totales = Table(totales_data, colWidths=[13*cm, 4*cm])
            tabla_totales.setStyle(TableStyle([
                ('ALIGN',       (1,0), (1,-1), 'RIGHT'),
                ('FONTNAME',    (0,2), (-1,2), 'Helvetica-Bold'),
                ('FONTSIZE',    (0,2), (-1,2), 12),
                ('TEXTCOLOR',   (0,2), (-1,2), colors.HexColor('#27ae60')),
                ('LINEABOVE',   (0,2), (-1,2), 1.5, colors.HexColor('#2c3e50')),
                ('BOTTOMPADDING',(0,0),(-1,-1), 6),
                ('TOPPADDING',  (0,0), (-1,-1), 4),
            ]))
            story.append(tabla_totales)
            story.append(Spacer(1, 0.5*cm))
            story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#bdc3c7')))
            story.append(Spacer(1, 0.3*cm))
            story.append(Paragraph(f"<b>Método de pago:</b> {metodo}", estilo_normal))
            story.append(Spacer(1, 0.8*cm))
            story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#bdc3c7')))
            story.append(Spacer(1, 0.2*cm))
            story.append(Paragraph("Gracias por confiar en nuestro taller. ¡Hasta pronto!", estilo_pie))

            doc.build(story)
            messagebox.showinfo("PDF generado", f"Factura guardada en:\n{ruta}")

        except ImportError:
            messagebox.showerror("Librería faltante",
                "Para generar PDF instale reportlab:\n\npip install reportlab")

    def actualizar_facturacion(self, event):
        tab = event.widget.tab(event.widget.select(), "text")

        if tab == "Facturacion":
            self.cargar_clientes_factura()
            # Seleccionar el primer cliente automáticamente y cargar sus servicios
            if self.combo_cliente_factura['values']:
                self.combo_cliente_factura.current(0)
                self.cargar_servicios_factura()

    def cargar_servicios_factura(self):
        seleccion = self.combo_cliente_factura.get()

        if not seleccion:
            return

        # Obtener el ID del cliente (formato: "1 - Juan Pérez")
        cliente_id = int(seleccion.split(" - ")[0])

        servicios = servicios_db.obtener_servicios_por_cliente(cliente_id)

        lista = [
            f"{s['id']} - {s['tipo']} - ${s['costo']}"
            for s in servicios
        ]

        self.combo_servicio_factura['values'] = lista               




    def cargar_clientes_factura(self):
        clientes = clientes_db.obtener_clientes()

        lista = [f"{c['id']} - {c['nombre']}" for c in clientes]

        self.combo_cliente_factura['values'] = lista
        


    
    
    def actualizar_lista_facturas(self):

        for item in self.tree_facturas.get_children():
            self.tree_facturas.delete(item)

        facturas = facturas_db.obtener_facturas()

        for factura in facturas:
            self.tree_facturas.insert('', 'end', values=(
                factura['id'],
                factura['fecha'],
                factura['nombre_cliente'],
                factura['tipo_servicio'],
                f"${float(factura['subtotal']):.2f}",
                f"${float(factura['iva']):.2f}",
                f"${float(factura['total']):.2f}",
                "Efectivo",
                factura['estado']
            ))


    def actualizar_combo_cliente_factura(self):
        clientes = obtener_clientes()

        lista = [f"{c['id']} - {c['nombre']}" for c in clientes]

        self.combo_cliente_factura['values'] = lista

        if lista:
            self.combo_cliente_factura.current(0)
            self.actualizar_combo_servicio_factura()



        
    def actualizar_combo_moto_servicio(self):
        motos = obtener_todas_las_motos_con_cliente()

        motos_lista = [
                f"{m['id']} - {m['marca']} {m['modelo']} ({m['placa']}) - {m['nombre_cliente']}"
                for m in motos
            ]

        if hasattr(self, 'combo_moto_servicio'):
                self.combo_moto_servicio['values'] = motos_lista

        
        
    def actualizar_combo_servicio_factura(self, event=None):
        seleccion = self.combo_cliente_factura.get()

        if not seleccion:
            return

        # Obtener ID del cliente
        cliente_id = int(seleccion.split(" - ")[0])

        servicios = servicios_db.obtener_servicios_por_cliente(cliente_id)

        lista = [
            f"{s['id']} - {s['tipo']} - ${s['costo']}"
            for s in servicios
        ]

        self.combo_servicio_factura['values'] = lista





    def actualizar_combo_clientes_cita(self):
        clientes = clientes_db.obtener_clientes()

        lista_clientes = []

        for cliente in clientes:
            texto = f"{cliente['id']} - {cliente['nombre']}"
            lista_clientes.append(texto)

        self.combo_cliente_cita['values'] = lista_clientes

        if lista_clientes:
            self.combo_cliente_cita.current(0)

            # FORZAR actualización de motos
            self.actualizar_motos_cita()

            
        


   
