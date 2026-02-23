import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime

import ttkbootstrap as ttk
from ttkbootstrap.constants import *

# Base de datos
from database import clientes_db
import database.servicios_db as servicios_db
from database.servicios_db import actualizar_estado_servicio as db_actualizar_estado_servicio

from database.clientes_db import (
    obtener_clientes,
    agregar_cliente as db_agregar_cliente
)

from database.motos_db import agregar_moto as db_agregar_moto
from database.motos_db import obtener_todas_las_motos_con_cliente
from database.motos_db import obtener_motos_por_cliente
from database import motos_db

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
        self.root.geometry("1280x750")

        self.crear_menu()
        self.crear_notebook()
        self.actualizar_lista_clientes()
        self.actualizar_lista_motos()
        self.actualizar_combo_moto_servicio()
        self.actualizar_combo_servicio_factura()
        self.notebook.bind("<<NotebookTabChanged>>", self.actualizar_facturacion)

    # ──────────────────────────── MENÚ ──────────────────────────────────
    def crear_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        archivo_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=archivo_menu)
        archivo_menu.add_separator()
        archivo_menu.add_command(label="Salir", command=self.root.quit)

    # ──────────────────────────── NOTEBOOK ──────────────────────────────
    def crear_notebook(self):
        self.notebook = ttk.Notebook(self.root, bootstyle="info")
        self.notebook.pack(fill='both', expand=True, padx=12, pady=12)

        self.tab_clientes  = ttk.Frame(self.notebook)
        self.tab_motos     = ttk.Frame(self.notebook)
        self.tab_servicios = ttk.Frame(self.notebook)
        self.tab_repuestos = ttk.Frame(self.notebook)
        self.tab_citas     = ttk.Frame(self.notebook)
        self.tab_facturas  = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_clientes,  text='  Clientes  ')
        self.notebook.add(self.tab_motos,     text='  Motos  ')
        self.notebook.add(self.tab_servicios, text='  Servicios  ')
        self.notebook.add(self.tab_repuestos, text='  Repuestos  ')
        self.notebook.add(self.tab_citas,     text='  Citas  ')
        self.notebook.add(self.tab_facturas,  text='  Facturacion  ')

        self.crear_tab_clientes()
        self.crear_tab_motos()
        self.crear_tab_servicios()
        self.crear_tab_repuestos()
        self.crear_tab_citas()
        self.crear_tab_facturas()

    # ──────────────────────── TAB CLIENTES ──────────────────────────────
    def crear_tab_clientes(self):
        frame_form = ttk.LabelFrame(self.tab_clientes, text=" Datos del Cliente ")
        frame_form.pack(fill="x", padx=20, pady=12, ipadx=8, ipady=8)

        ttk.Label(frame_form, text="Nombre:").grid(row=0, column=0, sticky='w', pady=5)
        self.entry_nombre_cliente = ttk.Entry(frame_form, width=30)
        self.entry_nombre_cliente.grid(row=0, column=1, pady=5, padx=10)

        ttk.Label(frame_form, text="Telefono:").grid(row=0, column=2, sticky='w', pady=5)
        self.entry_telefono = ttk.Entry(frame_form, width=30)
        self.entry_telefono.grid(row=0, column=3, pady=5, padx=10)

        ttk.Label(frame_form, text="Email:").grid(row=1, column=0, sticky='w', pady=5)
        self.entry_email = ttk.Entry(frame_form, width=30)
        self.entry_email.grid(row=1, column=1, pady=5, padx=10)

        ttk.Label(frame_form, text="Direccion:").grid(row=1, column=2, sticky='w', pady=5)
        self.entry_direccion = ttk.Entry(frame_form, width=30)
        self.entry_direccion.grid(row=1, column=3, pady=5, padx=10)

        fb = ttk.Frame(frame_form)
        fb.grid(row=2, column=0, columnspan=4, pady=12)

        ttk.Button(fb, text="Agregar Cliente", bootstyle="success",
                   command=self.agregar_cliente).pack(side='left', padx=5)
        ttk.Button(fb, text="Modificar", bootstyle="warning",
                   command=self.modificar_cliente).pack(side='left', padx=5)
        ttk.Button(fb, text="Limpiar", bootstyle="secondary",
                   command=self.limpiar_form_cliente).pack(side='left', padx=5)
        ttk.Button(fb, text="Eliminar", bootstyle="danger",
                   command=self.eliminar_cliente).pack(side='left', padx=5)

        frame_lista = ttk.LabelFrame(self.tab_clientes, text=" Clientes Registrados ")
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)

        cols = ('ID', 'Nombre', 'Telefono', 'Email', 'Direccion')
        self.tree_clientes = ttk.Treeview(frame_lista, columns=cols,
                                          show='headings', height=15, bootstyle="info")
        for col, w in zip(cols, [50, 220, 150, 210, 260]):
            self.tree_clientes.heading(col, text=col)
            self.tree_clientes.column(col, width=w)

        sb = ttk.Scrollbar(frame_lista, orient='vertical',
                            command=self.tree_clientes.yview)
        self.tree_clientes.configure(yscrollcommand=sb.set)
        self.tree_clientes.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        sb.pack(side='right', fill='y')

    # ──────────────────────── TAB MOTOS ─────────────────────────────────
    def crear_tab_motos(self):
        frame_form = ttk.LabelFrame(self.tab_motos, text=" Datos de la Moto ")
        frame_form.pack(fill="x", padx=20, pady=12, ipadx=8, ipady=8)

        ttk.Label(frame_form, text="Cliente:").grid(row=0, column=0, sticky='w', pady=5)
        self.combo_cliente_moto = ttk.Combobox(frame_form, width=28, state='readonly')
        self.combo_cliente_moto.grid(row=0, column=1, pady=5, padx=10)

        ttk.Label(frame_form, text="Marca:").grid(row=0, column=2, sticky='w', pady=5)
        self.entry_marca = ttk.Entry(frame_form, width=30)
        self.entry_marca.grid(row=0, column=3, pady=5, padx=10)

        ttk.Label(frame_form, text="Modelo:").grid(row=1, column=0, sticky='w', pady=5)
        self.entry_modelo = ttk.Entry(frame_form, width=30)
        self.entry_modelo.grid(row=1, column=1, pady=5, padx=10)

        ttk.Label(frame_form, text="Año:").grid(row=1, column=2, sticky='w', pady=5)
        self.entry_anio = ttk.Entry(frame_form, width=30)
        self.entry_anio.grid(row=1, column=3, pady=5, padx=10)

        ttk.Label(frame_form, text="Placa:").grid(row=2, column=0, sticky='w', pady=5)
        self.entry_placa = ttk.Entry(frame_form, width=30)
        self.entry_placa.grid(row=2, column=1, pady=5, padx=10)

        ttk.Label(frame_form, text="Color:").grid(row=2, column=2, sticky='w', pady=5)
        self.entry_color = ttk.Entry(frame_form, width=30)
        self.entry_color.grid(row=2, column=3, pady=5, padx=10)

        fb = ttk.Frame(frame_form)
        fb.grid(row=3, column=0, columnspan=4, pady=12)

        ttk.Button(fb, text="Registrar Moto", bootstyle="success",
                   command=self.agregar_moto).pack(side='left', padx=5)
        ttk.Button(fb, text="Modificar Moto", bootstyle="warning",
                   command=self.modificar_moto).pack(side='left', padx=5)
        ttk.Button(fb, text="Ver Historial", bootstyle="info",
                   command=self.ver_historial_moto).pack(side='left', padx=5)
        ttk.Button(fb, text="Eliminar Moto", bootstyle="danger",
                   command=self.eliminar_moto).pack(side='left', padx=5)

        frame_lista = ttk.LabelFrame(self.tab_motos, text=" Motos Registradas ")
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)

        cols = ('ID', 'Cliente', 'Marca', 'Modelo', 'Placa', 'Año', 'Color')
        self.tree_motos = ttk.Treeview(frame_lista, columns=cols,
                                       show='headings', height=15, bootstyle="info")
        for col, w in zip(cols, [50, 210, 150, 150, 120, 80, 100]):
            self.tree_motos.heading(col, text=col)
            self.tree_motos.column(col, width=w)

        sb = ttk.Scrollbar(frame_lista, orient='vertical',
                            command=self.tree_motos.yview)
        self.tree_motos.configure(yscrollcommand=sb.set)
        self.tree_motos.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        sb.pack(side='right', fill='y')
        self.cargar_clientes_combo_moto()

    def cargar_clientes_combo_moto(self):
        clientes = obtener_clientes()
        self.clientes_moto_dict = {
            f"{c['nombre']} - {c['telefono']}": c['id'] for c in clientes
        }
        self.combo_cliente_moto["values"] = list(self.clientes_moto_dict.keys())
        self.cargar_clientes_en_combo()

    def cargar_clientes_en_combo(self):
        clientes = obtener_clientes()
        self.combo_cliente_moto['values'] = [f"{c['id']} - {c['nombre']}" for c in clientes]

    # ──────────────────────── TAB SERVICIOS ─────────────────────────────
    def crear_tab_servicios(self):
        frame_form = ttk.LabelFrame(self.tab_servicios,
                                    text=" Registrar Servicio / Reparacion ")
        frame_form.pack(fill="x", padx=20, pady=12, ipadx=8, ipady=8)

        ttk.Label(frame_form, text="Moto:").grid(row=0, column=0, sticky='w', pady=5)
        self.combo_moto_servicio = ttk.Combobox(frame_form, width=48, state='readonly')
        self.combo_moto_servicio.grid(row=0, column=1, pady=5, padx=10, columnspan=3)

        ttk.Label(frame_form, text="Tipo de Servicio:").grid(row=1, column=0, sticky='w', pady=5)
        self.entry_tipo_servicio = ttk.Entry(frame_form, width=50)
        self.entry_tipo_servicio.grid(row=1, column=1, pady=5, padx=10, columnspan=3)

        ttk.Label(frame_form, text="Descripcion:").grid(row=2, column=0, sticky='nw', pady=5)
        self.text_descripcion_servicio = tk.Text(
            frame_form, width=50, height=4, font=("Arial", 10),
            bg="#1c1c2e", fg="#e0e0e0", insertbackground="white", relief="flat", bd=2)
        self.text_descripcion_servicio.grid(row=2, column=1, pady=5, padx=10, columnspan=3)

        ttk.Label(frame_form, text="Costo:").grid(row=3, column=0, sticky='w', pady=5)
        self.entry_costo_servicio = ttk.Entry(frame_form, width=22)
        self.entry_costo_servicio.grid(row=3, column=1, pady=5, padx=10, sticky='w')

        ttk.Label(frame_form, text="Estado:").grid(row=3, column=2, sticky='w', pady=5)
        self.combo_estado_servicio = ttk.Combobox(
            frame_form, width=20,
            values=['Pendiente', 'En Proceso', 'Completado'], state='readonly')
        self.combo_estado_servicio.grid(row=3, column=3, pady=5, padx=10, sticky='w')
        self.combo_estado_servicio.set('Pendiente')

        fb = ttk.Frame(frame_form)
        fb.grid(row=4, column=0, columnspan=4, pady=12)

        ttk.Button(fb, text="Registrar Servicio", bootstyle="success",
                   command=self.agregar_servicio).pack(side='left', padx=5)
        ttk.Button(fb, text="Modificar Servicio", bootstyle="warning",
                   command=self.modificar_servicio).pack(side='left', padx=5)
        ttk.Button(fb, text="Actualizar Estado", bootstyle="info",
                   command=self.actualizar_estado_servicio).pack(side='left', padx=5)
        ttk.Button(fb, text="Eliminar Servicio", bootstyle="danger",
                   command=self.eliminar_servicio).pack(side='left', padx=5)

        frame_lista = ttk.LabelFrame(self.tab_servicios, text=" Servicios Registrados ")
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)

        cols = ('ID', 'Fecha', 'Moto', 'Tipo', 'Descripcion', 'Costo', 'Estado')
        self.tree_servicios = ttk.Treeview(frame_lista, columns=cols,
                                           show='headings', height=12, bootstyle="warning")
        for col, w in zip(cols, [50, 100, 210, 160, 260, 100, 100]):
            self.tree_servicios.heading(col, text=col)
            self.tree_servicios.column(col, width=w)

        self.actualizar_lista_servicios()

        sb = ttk.Scrollbar(frame_lista, orient='vertical',
                            command=self.tree_servicios.yview)
        self.tree_servicios.configure(yscrollcommand=sb.set)
        self.tree_servicios.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        sb.pack(side='right', fill='y')
        self.actualizar_combo_moto_servicio()

    # ──────────────────────── TAB REPUESTOS ─────────────────────────────
    def crear_tab_repuestos(self):
        frame_form = ttk.LabelFrame(self.tab_repuestos, text=" Gestion de Repuestos ")
        frame_form.pack(fill="x", padx=20, pady=12, ipadx=8, ipady=8)

        labels_entries = [
            ("Codigo:", 'entry_codigo_repuesto', 0, 0),
            ("Nombre:", 'entry_nombre_repuesto', 0, 2),
            ("Descripcion:", 'entry_descripcion_repuesto', 1, 0),
            ("Cantidad:", 'entry_cantidad_repuesto', 1, 2),
            ("Precio Unitario:", 'entry_precio_repuesto', 2, 0),
            ("Stock Minimo:", 'entry_stock_minimo', 2, 2),
        ]
        for label, attr, row, col in labels_entries:
            ttk.Label(frame_form, text=label).grid(row=row, column=col, sticky='w', pady=5)
            e = ttk.Entry(frame_form, width=26)
            e.grid(row=row, column=col+1, pady=5, padx=10)
            setattr(self, attr, e)

        fb = ttk.Frame(frame_form)
        fb.grid(row=3, column=0, columnspan=4, pady=12)

        ttk.Button(fb, text="Agregar Repuesto", bootstyle="success",
                   command=self.agregar_repuesto).pack(side='left', padx=5)
        ttk.Button(fb, text="Modificar Repuesto", bootstyle="warning",
                   command=self.modificar_repuesto).pack(side='left', padx=5)
        ttk.Button(fb, text="Ajustar Stock", bootstyle="info",
                   command=self.ajustar_stock).pack(side='left', padx=5)
        ttk.Button(fb, text="Eliminar Repuesto", bootstyle="danger",
                   command=self.eliminar_repuesto).pack(side='left', padx=5)

        frame_lista = ttk.LabelFrame(self.tab_repuestos, text=" Inventario de Repuestos ")
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)

        cols = ('Codigo', 'Nombre', 'Descripcion', 'Cantidad', 'Precio', 'Stock Min', 'Estado')
        self.tree_repuestos = ttk.Treeview(frame_lista, columns=cols,
                                           show='headings', height=12, bootstyle="secondary")
        for col, w in zip(cols, [100, 200, 260, 100, 100, 110, 100]):
            self.tree_repuestos.heading(col, text=col)
            self.tree_repuestos.column(col, width=w)

        self.actualizar_lista_repuestos()

        sb = ttk.Scrollbar(frame_lista, orient='vertical',
                            command=self.tree_repuestos.yview)
        self.tree_repuestos.configure(yscrollcommand=sb.set)
        self.tree_repuestos.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        sb.pack(side='right', fill='y')

    # ──────────────────────── TAB CITAS ─────────────────────────────────
    def crear_tab_citas(self):
        frame_form = ttk.LabelFrame(self.tab_citas, text=" Agendar Cita ")
        frame_form.pack(fill="x", padx=20, pady=12, ipadx=8, ipady=8)

        ttk.Label(frame_form, text="Cliente:").grid(row=0, column=0, sticky='w', pady=5)
        self.combo_cliente_cita = ttk.Combobox(frame_form, width=36, state='readonly')
        self.combo_cliente_cita.grid(row=0, column=1, pady=5, padx=10, columnspan=2)
        self.combo_cliente_cita.bind("<<ComboboxSelected>>", self.actualizar_motos_cita)

        ttk.Label(frame_form, text="Moto:").grid(row=1, column=0, sticky='w', pady=5)
        self.combo_moto_cita = ttk.Combobox(frame_form, width=36, state='readonly')
        self.combo_moto_cita.grid(row=1, column=1, pady=5, padx=10, columnspan=2)

        ttk.Label(frame_form, text="Fecha (DD/MM/YYYY):").grid(row=2, column=0, sticky='w', pady=5)
        self.entry_fecha_cita = ttk.Entry(frame_form, width=22)
        self.entry_fecha_cita.grid(row=2, column=1, pady=5, padx=10, sticky='w')

        ttk.Label(frame_form, text="Hora (HH:MM):").grid(row=2, column=2, sticky='w', pady=5)
        self.entry_hora_cita = ttk.Entry(frame_form, width=16)
        self.entry_hora_cita.grid(row=2, column=3, pady=5, padx=10, sticky='w')

        ttk.Label(frame_form, text="Motivo:").grid(row=3, column=0, sticky='nw', pady=5)
        self.text_motivo_cita = tk.Text(
            frame_form, width=42, height=3, font=("Arial", 10),
            bg="#1c1c2e", fg="#e0e0e0", insertbackground="white", relief="flat", bd=2)
        self.text_motivo_cita.grid(row=3, column=1, pady=5, padx=10, columnspan=3)

        fb = ttk.Frame(frame_form)
        fb.grid(row=4, column=0, columnspan=4, pady=12)

        ttk.Button(fb, text="Agendar Cita", bootstyle="success",
                   command=self.agregar_cita).pack(side='left', padx=5)
        ttk.Button(fb, text="Modificar Cita", bootstyle="warning",
                   command=self.modificar_cita).pack(side='left', padx=5)
        ttk.Button(fb, text="Cancelar Cita", bootstyle="danger",
                   command=self.cancelar_cita).pack(side='left', padx=5)
        ttk.Button(fb, text="Eliminar Cita", bootstyle="secondary",
                   command=self.eliminar_cita_ui).pack(side='left', padx=5)

        frame_lista = ttk.LabelFrame(self.tab_citas, text=" Agenda de Citas ")
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)

        cols = ('ID', 'Fecha', 'Hora', 'Cliente', 'Moto', 'Motivo', 'Estado')
        self.tree_citas = ttk.Treeview(frame_lista, columns=cols,
                                       show='headings', height=12, bootstyle="success")
        for col, w in zip(cols, [50, 100, 80, 210, 210, 260, 100]):
            self.tree_citas.heading(col, text=col)
            self.tree_citas.column(col, width=w)

        self.actualizar_lista_citas()
        self.actualizar_combo_clientes_cita()

        sb = ttk.Scrollbar(frame_lista, orient='vertical',
                            command=self.tree_citas.yview)
        self.tree_citas.configure(yscrollcommand=sb.set)
        self.tree_citas.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        sb.pack(side='right', fill='y')

    # ──────────────────────── TAB FACTURAS ──────────────────────────────
    def crear_tab_facturas(self):
        frame_form = ttk.LabelFrame(self.tab_facturas, text=" Generar Factura ")
        frame_form.pack(fill="x", padx=20, pady=12, ipadx=8, ipady=8)

        ttk.Label(frame_form, text="Cliente:").grid(row=0, column=0, sticky='w', pady=5)
        self.combo_cliente_factura = ttk.Combobox(frame_form, width=36, state='readonly')
        self.combo_cliente_factura.grid(row=0, column=1, pady=5, padx=10, columnspan=2)
        self.combo_cliente_factura.bind("<<ComboboxSelected>>",
                                        self.actualizar_combo_servicio_factura)

        ttk.Label(frame_form, text="Servicio:").grid(row=1, column=0, sticky='w', pady=5)
        self.combo_servicio_factura = ttk.Combobox(frame_form, width=36, state='readonly')
        self.combo_servicio_factura.grid(row=1, column=1, pady=5, padx=10, columnspan=2)

        ttk.Label(frame_form, text="Subtotal:").grid(row=2, column=0, sticky='w', pady=5)
        self.entry_subtotal = ttk.Entry(frame_form, width=22)
        self.entry_subtotal.grid(row=2, column=1, pady=5, padx=10, sticky='w')

        ttk.Label(frame_form, text="IVA (%):").grid(row=2, column=2, sticky='w', pady=5)
        self.entry_iva = ttk.Entry(frame_form, width=16)
        self.entry_iva.insert(0, "19")
        self.entry_iva.grid(row=2, column=3, pady=5, padx=10, sticky='w')

        ttk.Label(frame_form, text="Total:", font=("Arial", 10, "bold")).grid(
            row=3, column=0, sticky='w', pady=5)
        self.label_total = ttk.Label(frame_form, text="$0.00",
                                     font=("Arial", 13, "bold"), bootstyle="success")
        self.label_total.grid(row=3, column=1, pady=5, padx=10, sticky='w')

        ttk.Button(frame_form, text="Calcular", bootstyle="info",
                   command=self.calcular_total).grid(row=3, column=2, pady=5, padx=5)

        ttk.Label(frame_form, text="Metodo de Pago:").grid(row=4, column=0, sticky='w', pady=5)
        self.combo_metodo_pago = ttk.Combobox(
            frame_form, width=20,
            values=['Efectivo', 'Tarjeta', 'Transferencia'], state='readonly')
        self.combo_metodo_pago.grid(row=4, column=1, pady=5, padx=10, sticky='w')
        self.combo_metodo_pago.set('Efectivo')

        fb = ttk.Frame(frame_form)
        fb.grid(row=5, column=0, columnspan=4, pady=12)

        ttk.Button(fb, text="Generar Factura", bootstyle="success",
                   command=self.generar_factura).pack(side='left', padx=5)
        ttk.Button(fb, text="Descargar PDF", bootstyle="danger",
                   command=self.descargar_factura_pdf).pack(side='left', padx=5)

        frame_lista = ttk.LabelFrame(self.tab_facturas, text=" Facturas Generadas ")
        frame_lista.pack(fill='both', expand=True, padx=20, pady=10)

        cols = ('N Factura', 'Fecha', 'Cliente', 'Servicio',
                'Subtotal', 'IVA', 'Total', 'Metodo', 'Estado')
        self.tree_facturas = ttk.Treeview(frame_lista, columns=cols,
                                          show='headings', height=12, bootstyle="danger")
        for col, w in zip(cols, [90, 100, 150, 160, 95, 80, 100, 110, 100]):
            self.tree_facturas.heading(col, text=col)
            self.tree_facturas.column(col, width=w)

        self.actualizar_lista_facturas()
        self.cargar_clientes_factura()

        sb = ttk.Scrollbar(frame_lista, orient='vertical',
                            command=self.tree_facturas.yview)
        self.tree_facturas.configure(yscrollcommand=sb.set)
        self.tree_facturas.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        sb.pack(side='right', fill='y')

    # ════════════════════════════════════════════════════════════════════
    #                       FUNCIONES DE LÓGICA
    # ════════════════════════════════════════════════════════════════════

    # ─── Clientes ───
    def agregar_cliente(self):
        nombre    = self.entry_nombre_cliente.get().strip()
        telefono  = self.entry_telefono.get().strip()
        email     = self.entry_email.get().strip()
        direccion = self.entry_direccion.get().strip()
        if not nombre or not telefono:
            messagebox.showwarning("Advertencia", "El nombre y teléfono son obligatorios")
            return
        db_agregar_cliente(nombre, telefono, email, direccion)
        self.actualizar_lista_clientes()
        self.cargar_clientes_en_combo()
        self.cargar_clientes_factura()
        self.actualizar_combo_clientes_cita()
        self.limpiar_form_cliente()
        messagebox.showinfo("Éxito", "Cliente agregado correctamente")

    def limpiar_form_cliente(self):
        for e in [self.entry_nombre_cliente, self.entry_telefono,
                  self.entry_email, self.entry_direccion]:
            e.delete(0, tk.END)

    def eliminar_cliente(self):
        sel = self.tree_clientes.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione un cliente")
            return
        if not messagebox.askyesno("Confirmar", "¿Eliminar este cliente?"):
            return
        cliente_id = self.tree_clientes.item(sel[0])['values'][0]
        clientes_db.eliminar_cliente(cliente_id)
        self.actualizar_lista_clientes()
        self.actualizar_lista_motos()
        self.actualizar_combo_cliente_factura()
        self.actualizar_combo_clientes_cita()
        messagebox.showinfo("Éxito", "Cliente eliminado correctamente")

    def modificar_cliente(self):
        sel = self.tree_clientes.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione un cliente de la lista para modificar")
            return
        vals = self.tree_clientes.item(sel[0])['values']
        cliente_id, nombre, telefono, email, direccion = vals[0], vals[1], vals[2], vals[3], vals[4]

        ventana = ttk.Toplevel(self.root)
        ventana.title("Modificar Cliente")
        ventana.geometry("420x280")
        ventana.resizable(False, False)

        ttk.Label(ventana, text="Modificar Cliente", font=("Arial", 13, "bold"),
                  bootstyle="warning").pack(pady=10)

        frame = ttk.Frame(ventana)
        frame.pack(fill='both', expand=True, padx=20, pady=5)

        ttk.Label(frame, text="Nombre:").grid(row=0, column=0, sticky='w', pady=5)
        e_nombre = ttk.Entry(frame, width=30)
        e_nombre.insert(0, nombre)
        e_nombre.grid(row=0, column=1, pady=5, padx=8)

        ttk.Label(frame, text="Teléfono:").grid(row=1, column=0, sticky='w', pady=5)
        e_tel = ttk.Entry(frame, width=30)
        e_tel.insert(0, telefono)
        e_tel.grid(row=1, column=1, pady=5, padx=8)

        ttk.Label(frame, text="Email:").grid(row=2, column=0, sticky='w', pady=5)
        e_email = ttk.Entry(frame, width=30)
        e_email.insert(0, email)
        e_email.grid(row=2, column=1, pady=5, padx=8)

        ttk.Label(frame, text="Dirección:").grid(row=3, column=0, sticky='w', pady=5)
        e_dir = ttk.Entry(frame, width=30)
        e_dir.insert(0, direccion)
        e_dir.grid(row=3, column=1, pady=5, padx=8)

        def guardar():
            nuevo_nombre    = e_nombre.get().strip()
            nuevo_telefono  = e_tel.get().strip()
            nuevo_email     = e_email.get().strip()
            nueva_direccion = e_dir.get().strip()
            if not nuevo_nombre or not nuevo_telefono:
                messagebox.showwarning("Advertencia", "Nombre y teléfono son obligatorios")
                return
            import sqlite3
            conn = sqlite3.connect(ruta_db())
            conn.execute("UPDATE clientes SET nombre=?, telefono=?, email=?, direccion=? WHERE id=?",
                         (nuevo_nombre, nuevo_telefono, nuevo_email, nueva_direccion, cliente_id))
            conn.commit()
            conn.close()
            self.actualizar_lista_clientes()
            self.cargar_clientes_en_combo()
            self.cargar_clientes_factura()
            self.actualizar_combo_clientes_cita()
            messagebox.showinfo("Éxito", "Cliente modificado correctamente")
            ventana.destroy()

        ttk.Button(ventana, text="Guardar Cambios", bootstyle="warning",
                   command=guardar, width=22).pack(pady=12)

    def actualizar_lista_clientes(self):
        for item in self.tree_clientes.get_children():
            self.tree_clientes.delete(item)
        clientes = obtener_clientes()
        for c in clientes:
            self.tree_clientes.insert('', 'end', values=(
                c['id'], c['nombre'], c['telefono'], c['email'], c['direccion']))
        self.combo_cliente_moto['values'] = [f"{c['id']} - {c['nombre']}" for c in clientes]

    # ─── Motos ───
    def agregar_moto(self):
        cliente_sel = self.combo_cliente_moto.get()
        if not cliente_sel:
            messagebox.showwarning("Advertencia", "Seleccione un cliente")
            return
        cliente_id = int(cliente_sel.split(' - ')[0])
        marca  = self.entry_marca.get().strip()
        modelo = self.entry_modelo.get().strip()
        anio   = self.entry_anio.get().strip()
        placa  = self.entry_placa.get().strip()
        color  = self.entry_color.get().strip()
        if not marca or not modelo or not placa:
            messagebox.showwarning("Advertencia", "Marca, modelo y placa son obligatorios")
            return
        db_agregar_moto(cliente_id, marca, modelo, placa, anio, color)
        self.actualizar_lista_motos()
        self.actualizar_combo_moto_servicio()
        self.limpiar_form_moto()
        messagebox.showinfo("Éxito", "Moto registrada correctamente")

    def limpiar_form_moto(self):
        self.combo_cliente_moto.set("")
        for e in [self.entry_marca, self.entry_modelo,
                  self.entry_placa, self.entry_anio, self.entry_color]:
            e.delete(0, tk.END)

    def eliminar_moto(self):
        sel = self.tree_motos.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione una moto")
            return
        if not messagebox.askyesno("Confirmar", "¿Eliminar esta moto?"):
            return
        moto_id = self.tree_motos.item(sel[0])['values'][0]
        motos_db.eliminar_moto(moto_id)
        self.actualizar_lista_motos()
        self.actualizar_combo_moto_servicio()
        messagebox.showinfo("Éxito", "Moto eliminada correctamente")

    def actualizar_lista_motos(self):
        self.tree_motos.delete(*self.tree_motos.get_children())
        for m in motos_db.obtener_todas_las_motos_con_cliente():
            self.tree_motos.insert('', 'end', values=(
                m['id'], m['nombre_cliente'], m['marca'],
                m['modelo'], m['placa'], m['anio'], m['color']))

    def ver_historial_moto(self):
        sel = self.tree_motos.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione una moto")
            return
        moto_id = self.tree_motos.item(sel[0])['values'][0]
        motos   = obtener_todas_las_motos_con_cliente()
        moto    = next((m for m in motos if m['id'] == moto_id), None)
        if not moto:
            return
        servicios_moto = [s for s in servicios_db.obtener_servicios_con_moto()
                          if s['moto_id'] == moto_id]

        ventana = ttk.Toplevel(self.root)
        ventana.title(f"Historial - {moto['marca']} {moto['modelo']} ({moto['placa']})")
        ventana.geometry("820x420")

        frame = ttk.Frame(ventana, padding=15)
        frame.pack(fill='both', expand=True)

        cols = ('Fecha', 'Tipo', 'Descripcion', 'Costo', 'Estado')
        tree = ttk.Treeview(frame, columns=cols, show='headings',
                            height=15, bootstyle="info")
        for col, w in zip(cols, [100, 160, 320, 100, 110]):
            tree.heading(col, text=col)
            tree.column(col, width=w)
        for s in servicios_moto:
            tree.insert('', 'end', values=(
                s['fecha'], s['tipo'], s['descripcion'],
                f"${s['costo']}", s['estado']))

        sb = ttk.Scrollbar(frame, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        tree.pack(side='left', fill='both', expand=True)
        sb.pack(side='right', fill='y')

    def modificar_moto(self):
        sel = self.tree_motos.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione una moto de la lista para modificar")
            return
        vals = self.tree_motos.item(sel[0])['values']
        moto_id, cliente_nombre, marca, modelo, placa, anio, color = (
            vals[0], vals[1], vals[2], vals[3], vals[4], vals[5], vals[6])

        ventana = ttk.Toplevel(self.root)
        ventana.title("Modificar Moto")
        ventana.geometry("420x320")
        ventana.resizable(False, False)

        ttk.Label(ventana, text="Modificar Moto", font=("Arial", 13, "bold"),
                  bootstyle="warning").pack(pady=10)

        frame = ttk.Frame(ventana)
        frame.pack(fill='both', expand=True, padx=20, pady=5)

        # Selector de cliente
        ttk.Label(frame, text="Cliente:").grid(row=0, column=0, sticky='w', pady=5)
        clientes = obtener_clientes()
        lista_c  = [f"{c['id']} - {c['nombre']}" for c in clientes]
        combo_c  = ttk.Combobox(frame, values=lista_c, width=28, state='readonly')
        # Preseleccionar cliente actual
        for item in lista_c:
            if cliente_nombre in item:
                combo_c.set(item)
                break
        combo_c.grid(row=0, column=1, pady=5, padx=8)

        campos = [("Marca:", marca), ("Modelo:", modelo),
                  ("Placa:", placa), ("Año:", anio), ("Color:", color)]
        entries = []
        for i, (lbl, val) in enumerate(campos, start=1):
            ttk.Label(frame, text=lbl).grid(row=i, column=0, sticky='w', pady=4)
            e = ttk.Entry(frame, width=30)
            e.insert(0, val if val else "")
            e.grid(row=i, column=1, pady=4, padx=8)
            entries.append(e)

        def guardar():
            c_sel = combo_c.get()
            if not c_sel:
                messagebox.showwarning("Advertencia", "Seleccione un cliente")
                return
            nuevo_cliente_id = int(c_sel.split(' - ')[0])
            nueva_marca, nuevo_modelo, nueva_placa, nuevo_anio, nuevo_color = [
                e.get().strip() for e in entries]
            if not nueva_marca or not nuevo_modelo or not nueva_placa:
                messagebox.showwarning("Advertencia", "Marca, modelo y placa son obligatorios")
                return
            import sqlite3
            conn = sqlite3.connect(ruta_db())
            conn.execute(
                "UPDATE motos SET cliente_id=?, marca=?, modelo=?, placa=?, anio=?, color=? WHERE id=?",
                (nuevo_cliente_id, nueva_marca, nuevo_modelo, nueva_placa,
                 nuevo_anio, nuevo_color, moto_id))
            conn.commit()
            conn.close()
            self.actualizar_lista_motos()
            self.actualizar_combo_moto_servicio()
            messagebox.showinfo("Éxito", "Moto modificada correctamente")
            ventana.destroy()

        ttk.Button(ventana, text="Guardar Cambios", bootstyle="warning",
                   command=guardar, width=22).pack(pady=12)

    # ─── Servicios ───
    def agregar_servicio(self):
        moto_sel = self.combo_moto_servicio.get()
        if not moto_sel:
            messagebox.showwarning("Advertencia", "Seleccione una moto")
            return
        moto_id     = int(moto_sel.split(' - ')[0])
        tipo        = self.entry_tipo_servicio.get().strip()
        descripcion = self.text_descripcion_servicio.get("1.0", tk.END).strip()
        costo       = self.entry_costo_servicio.get().strip()
        estado      = self.combo_estado_servicio.get()
        if not tipo or not descripcion or not costo:
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
            return
        try:
            costo = float(costo)
        except ValueError:
            messagebox.showerror("Error", "El costo debe ser un número válido")
            return
        fecha = datetime.now().strftime("%d/%m/%Y")
        servicios_db.agregar_servicio(moto_id, fecha, tipo, descripcion, costo, estado)
        self.limpiar_form_servicio()
        self.actualizar_lista_servicios()
        self.actualizar_combo_servicio_factura()
        messagebox.showinfo("Éxito", "Servicio registrado correctamente")

    def actualizar_estado_servicio(self):
        sel = self.tree_servicios.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione un servicio")
            return
        servicio_id  = self.tree_servicios.item(sel[0])['values'][0]
        nuevo_estado = simpledialog.askstring(
            "Actualizar Estado",
            "Ingrese el nuevo estado\n(Pendiente / En Proceso / Completado):",
            parent=self.root)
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
                s['id'], s['fecha'],
                f"{s['marca']} {s['modelo']} ({s['placa']})",
                s['tipo'], s['descripcion'], s['costo'], s['estado']))

    def limpiar_form_servicio(self):
        self.combo_moto_servicio.set("")
        self.entry_tipo_servicio.delete(0, tk.END)
        self.text_descripcion_servicio.delete("1.0", tk.END)
        self.entry_costo_servicio.delete(0, tk.END)
        self.combo_estado_servicio.set("")

    def eliminar_servicio(self):
        sel = self.tree_servicios.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione un servicio")
            return
        if not messagebox.askyesno("Confirmar", "¿Eliminar este servicio?"):
            return
        servicio_id = self.tree_servicios.item(sel[0])['values'][0]
        servicios_db.eliminar_servicio(servicio_id)
        self.actualizar_lista_servicios()
        messagebox.showinfo("Éxito", "Servicio eliminado correctamente")

    def modificar_servicio(self):
        sel = self.tree_servicios.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione un servicio de la lista para modificar")
            return
        vals = self.tree_servicios.item(sel[0])['values']
        serv_id, fecha, moto_str, tipo, descripcion, costo, estado = (
            vals[0], vals[1], vals[2], vals[3], vals[4], vals[5], vals[6])

        ventana = ttk.Toplevel(self.root)
        ventana.title("Modificar Servicio")
        ventana.geometry("480x380")
        ventana.resizable(False, False)

        ttk.Label(ventana, text="Modificar Servicio", font=("Arial", 13, "bold"),
                  bootstyle="warning").pack(pady=10)

        frame = ttk.Frame(ventana)
        frame.pack(fill='both', expand=True, padx=20, pady=5)

        ttk.Label(frame, text="Tipo de Servicio:").grid(row=0, column=0, sticky='w', pady=5)
        e_tipo = ttk.Entry(frame, width=36)
        e_tipo.insert(0, tipo)
        e_tipo.grid(row=0, column=1, pady=5, padx=8)

        ttk.Label(frame, text="Descripción:").grid(row=1, column=0, sticky='nw', pady=5)
        t_desc = tk.Text(frame, width=36, height=4, font=("Arial", 10),
                         bg="#1c1c2e", fg="#e0e0e0", insertbackground="white",
                         relief="flat", bd=2)
        t_desc.insert("1.0", descripcion)
        t_desc.grid(row=1, column=1, pady=5, padx=8)

        ttk.Label(frame, text="Costo:").grid(row=2, column=0, sticky='w', pady=5)
        e_costo = ttk.Entry(frame, width=20)
        e_costo.insert(0, str(costo))
        e_costo.grid(row=2, column=1, pady=5, padx=8, sticky='w')

        ttk.Label(frame, text="Estado:").grid(row=3, column=0, sticky='w', pady=5)
        combo_est = ttk.Combobox(frame, values=['Pendiente', 'En Proceso', 'Completado'],
                                  width=20, state='readonly')
        combo_est.set(estado)
        combo_est.grid(row=3, column=1, pady=5, padx=8, sticky='w')

        def guardar():
            nuevo_tipo  = e_tipo.get().strip()
            nueva_desc  = t_desc.get("1.0", tk.END).strip()
            nuevo_costo = e_costo.get().strip()
            nuevo_estado = combo_est.get()
            if not nuevo_tipo or not nueva_desc or not nuevo_costo:
                messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
                return
            try:
                nuevo_costo = float(nuevo_costo)
            except ValueError:
                messagebox.showerror("Error", "El costo debe ser un número válido")
                return
            import sqlite3
            conn = sqlite3.connect(ruta_db())
            conn.execute(
                "UPDATE servicios SET tipo=?, descripcion=?, costo=?, estado=? WHERE id=?",
                (nuevo_tipo, nueva_desc, nuevo_costo, nuevo_estado, serv_id))
            conn.commit()
            conn.close()
            self.actualizar_lista_servicios()
            self.actualizar_combo_servicio_factura()
            messagebox.showinfo("Éxito", "Servicio modificado correctamente")
            ventana.destroy()

        ttk.Button(ventana, text="Guardar Cambios", bootstyle="warning",
                   command=guardar, width=22).pack(pady=12)

    # ─── Repuestos ───
    def agregar_repuesto(self):
        codigo      = self.entry_codigo_repuesto.get().strip()
        nombre      = self.entry_nombre_repuesto.get().strip()
        descripcion = self.entry_descripcion_repuesto.get().strip()
        cantidad    = self.entry_cantidad_repuesto.get().strip()
        precio      = self.entry_precio_repuesto.get().strip()
        stock_min   = self.entry_stock_minimo.get().strip()
        if not all([codigo, nombre, cantidad, precio, stock_min]):
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
            return
        try:
            cantidad  = int(cantidad)
            precio    = float(precio)
            stock_min = int(stock_min)
        except ValueError:
            messagebox.showerror("Error", "Cantidad, precio y stock deben ser números")
            return
        db_agregar_repuesto(codigo, nombre, descripcion, cantidad, precio, stock_min)
        self.actualizar_lista_repuestos()
        self.limpiar_form_repuesto()
        messagebox.showinfo("Éxito", "Repuesto agregado correctamente")

    def ajustar_stock(self):
        sel = self.tree_repuestos.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione un repuesto")
            return
        codigo = self.tree_repuestos.item(sel[0])['values'][0]
        ajuste = simpledialog.askinteger("Ajustar Stock", "Ingrese la nueva cantidad:",
                                          parent=self.root)
        if ajuste is None:
            return
        db_ajustar_stock(codigo, ajuste)
        self.actualizar_lista_repuestos()
        messagebox.showinfo("Éxito", "Stock actualizado correctamente")

    def eliminar_repuesto(self):
        sel = self.tree_repuestos.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione un repuesto")
            return
        if not messagebox.askyesno("Confirmar", "¿Eliminar este repuesto?"):
            return
        codigo = self.tree_repuestos.item(sel[0])['values'][0]
        repuestos_db.eliminar_repuesto(codigo)
        self.tree_repuestos.delete(sel[0])
        messagebox.showinfo("Éxito", "Repuesto eliminado correctamente")

    def actualizar_lista_repuestos(self):
        self.tree_repuestos.delete(*self.tree_repuestos.get_children())
        for r in obtener_repuestos():
            estado = "OK" if r['cantidad'] >= r['stock_minimo'] else "BAJO"
            self.tree_repuestos.insert('', 'end', values=(
                r['codigo'], r['nombre'], r['descripcion'],
                r['cantidad'], f"${r['precio']}", r['stock_minimo'], estado))

    def limpiar_form_repuesto(self):
        for attr in ['entry_codigo_repuesto', 'entry_nombre_repuesto',
                     'entry_descripcion_repuesto', 'entry_cantidad_repuesto',
                     'entry_precio_repuesto', 'entry_stock_minimo']:
            getattr(self, attr).delete(0, tk.END)

    def modificar_repuesto(self):
        sel = self.tree_repuestos.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione un repuesto de la lista para modificar")
            return
        vals = self.tree_repuestos.item(sel[0])['values']
        codigo, nombre, descripcion, cantidad = vals[0], vals[1], vals[2], vals[3]
        precio    = str(vals[4]).replace('$', '')
        stock_min = vals[5]

        ventana = ttk.Toplevel(self.root)
        ventana.title("Modificar Repuesto")
        ventana.geometry("420x320")
        ventana.resizable(False, False)

        ttk.Label(ventana, text="Modificar Repuesto", font=("Arial", 13, "bold"),
                  bootstyle="warning").pack(pady=10)

        frame = ttk.Frame(ventana)
        frame.pack(fill='both', expand=True, padx=20, pady=5)

        campos = [
            ("Nombre:", nombre),
            ("Descripción:", descripcion),
            ("Cantidad:", str(cantidad)),
            ("Precio Unitario:", precio),
            ("Stock Mínimo:", str(stock_min)),
        ]
        entries = []
        for i, (lbl, val) in enumerate(campos):
            ttk.Label(frame, text=lbl).grid(row=i, column=0, sticky='w', pady=5)
            e = ttk.Entry(frame, width=28)
            e.insert(0, val)
            e.grid(row=i, column=1, pady=5, padx=8)
            entries.append(e)

        def guardar():
            nuevo_nombre, nueva_desc, nueva_cant, nuevo_precio, nuevo_stock = [
                e.get().strip() for e in entries]
            if not all([nuevo_nombre, nueva_cant, nuevo_precio, nuevo_stock]):
                messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
                return
            try:
                nueva_cant   = int(nueva_cant)
                nuevo_precio = float(nuevo_precio)
                nuevo_stock  = int(nuevo_stock)
            except ValueError:
                messagebox.showerror("Error", "Cantidad, precio y stock deben ser números")
                return
            import sqlite3
            conn = sqlite3.connect(ruta_db())
            conn.execute(
                "UPDATE repuestos SET nombre=?, descripcion=?, cantidad=?, precio=?, stock_minimo=? WHERE codigo=?",
                (nuevo_nombre, nueva_desc, nueva_cant, nuevo_precio, nuevo_stock, codigo))
            conn.commit()
            conn.close()
            self.actualizar_lista_repuestos()
            messagebox.showinfo("Éxito", "Repuesto modificado correctamente")
            ventana.destroy()

        ttk.Button(ventana, text="Guardar Cambios", bootstyle="warning",
                   command=guardar, width=22).pack(pady=12)

    # ─── Citas ───
    def agregar_cita(self):
        cliente_sel = self.combo_cliente_cita.get()
        moto_sel    = self.combo_moto_cita.get()
        if not cliente_sel or not moto_sel:
            messagebox.showwarning("Advertencia", "Seleccione cliente y moto")
            return
        fecha  = self.entry_fecha_cita.get().strip()
        hora   = self.entry_hora_cita.get().strip()
        motivo = self.text_motivo_cita.get("1.0", tk.END).strip()
        if not all([fecha, hora, motivo]):
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
            return
        cliente_id = int(cliente_sel.split(' - ')[0])
        moto_id    = int(moto_sel.split(' - ')[0])
        citas_db.agregar_cita(cliente_id, moto_id, fecha, hora, motivo)
        self.actualizar_lista_citas()
        messagebox.showinfo("Éxito", "Cita agendada correctamente")

    def actualizar_motos_cita(self, event=None):
        cliente_sel = self.combo_cliente_cita.get()
        if not cliente_sel:
            return
        cliente_id = int(cliente_sel.split(' - ')[0])
        motos = motos_db.obtener_motos_por_cliente(cliente_id)
        lista = [f"{m['id']} - {m['marca']} {m['modelo']} ({m['placa']})" for m in motos]
        self.combo_moto_cita['values'] = lista
        if lista:
            self.combo_moto_cita.current(0)

    def actualizar_lista_citas(self):
        self.tree_citas.delete(*self.tree_citas.get_children())
        for cita in citas_db.obtener_citas():
            self.tree_citas.insert('', 'end', values=(
                cita['id'], cita['fecha'], cita['hora'], cita['cliente'],
                f"{cita['marca']} {cita['modelo']}",
                cita['motivo'], cita['estado']))

    def cancelar_cita(self):
        sel = self.tree_citas.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione una cita")
            return
        if messagebox.askyesno("Confirmar", "¿Cancelar esta cita?"):
            cita_id = self.tree_citas.item(sel[0])['values'][0]
            db_cancelar_cita(cita_id)
            self.actualizar_lista_citas()
            messagebox.showinfo("Éxito", "Cita cancelada correctamente")

    def eliminar_cita_ui(self):
        sel = self.tree_citas.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione una cita")
            return
        if not messagebox.askyesno("Confirmar", "¿Eliminar esta cita?"):
            return
        id_cita = self.tree_citas.item(sel[0])['values'][0]
        eliminar_cita(id_cita)
        self.tree_citas.delete(sel[0])
        messagebox.showinfo("Éxito", "Cita eliminada correctamente")

    def modificar_cita(self):
        sel = self.tree_citas.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione una cita de la lista para modificar")
            return
        vals = self.tree_citas.item(sel[0])['values']
        cita_id, fecha, hora, cliente_str, moto_str, motivo, estado = (
            vals[0], vals[1], vals[2], vals[3], vals[4], vals[5], vals[6])

        ventana = ttk.Toplevel(self.root)
        ventana.title("Modificar Cita")
        ventana.geometry("460x370")
        ventana.resizable(False, False)

        ttk.Label(ventana, text="Modificar Cita", font=("Arial", 13, "bold"),
                  bootstyle="warning").pack(pady=10)

        frame = ttk.Frame(ventana)
        frame.pack(fill='both', expand=True, padx=20, pady=5)

        # Cliente
        ttk.Label(frame, text="Cliente:").grid(row=0, column=0, sticky='w', pady=5)
        clientes = obtener_clientes()
        lista_c  = [f"{c['id']} - {c['nombre']}" for c in clientes]
        combo_c  = ttk.Combobox(frame, values=lista_c, width=30, state='readonly')
        for item in lista_c:
            if cliente_str in item:
                combo_c.set(item)
                break
        combo_c.grid(row=0, column=1, pady=5, padx=8)

        # Moto (se carga al seleccionar cliente)
        ttk.Label(frame, text="Moto:").grid(row=1, column=0, sticky='w', pady=5)
        combo_m = ttk.Combobox(frame, width=30, state='readonly')
        combo_m.grid(row=1, column=1, pady=5, padx=8)

        def cargar_motos_ventana(event=None):
            c_sel = combo_c.get()
            if not c_sel:
                return
            cid   = int(c_sel.split(' - ')[0])
            motos = motos_db.obtener_motos_por_cliente(cid)
            lista = [f"{m['id']} - {m['marca']} {m['modelo']} ({m['placa']})" for m in motos]
            combo_m['values'] = lista
            if lista:
                combo_m.current(0)
        combo_c.bind("<<ComboboxSelected>>", cargar_motos_ventana)
        cargar_motos_ventana()  # cargar motos del cliente actual

        ttk.Label(frame, text="Fecha (DD/MM/YYYY):").grid(row=2, column=0, sticky='w', pady=5)
        e_fecha = ttk.Entry(frame, width=22)
        e_fecha.insert(0, fecha)
        e_fecha.grid(row=2, column=1, pady=5, padx=8, sticky='w')

        ttk.Label(frame, text="Hora (HH:MM):").grid(row=3, column=0, sticky='w', pady=5)
        e_hora = ttk.Entry(frame, width=16)
        e_hora.insert(0, hora)
        e_hora.grid(row=3, column=1, pady=5, padx=8, sticky='w')

        ttk.Label(frame, text="Motivo:").grid(row=4, column=0, sticky='nw', pady=5)
        t_motivo = tk.Text(frame, width=30, height=3, font=("Arial", 10),
                           bg="#1c1c2e", fg="#e0e0e0", insertbackground="white",
                           relief="flat", bd=2)
        t_motivo.insert("1.0", motivo)
        t_motivo.grid(row=4, column=1, pady=5, padx=8)

        def guardar():
            c_sel = combo_c.get()
            m_sel = combo_m.get()
            if not c_sel or not m_sel:
                messagebox.showwarning("Advertencia", "Seleccione cliente y moto")
                return
            nueva_fecha  = e_fecha.get().strip()
            nueva_hora   = e_hora.get().strip()
            nuevo_motivo = t_motivo.get("1.0", tk.END).strip()
            if not all([nueva_fecha, nueva_hora, nuevo_motivo]):
                messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
                return
            nuevo_cliente_id = int(c_sel.split(' - ')[0])
            nuevo_moto_id    = int(m_sel.split(' - ')[0])
            import sqlite3
            conn = sqlite3.connect(ruta_db())
            conn.execute(
                "UPDATE citas SET cliente_id=?, moto_id=?, fecha=?, hora=?, motivo=? WHERE id=?",
                (nuevo_cliente_id, nuevo_moto_id, nueva_fecha, nueva_hora, nuevo_motivo, cita_id))
            conn.commit()
            conn.close()
            self.actualizar_lista_citas()
            messagebox.showinfo("Éxito", "Cita modificada correctamente")
            ventana.destroy()

        ttk.Button(ventana, text="Guardar Cambios", bootstyle="warning",
                   command=guardar, width=22).pack(pady=12)

    def actualizar_combo_clientes_cita(self):
        clientes = clientes_db.obtener_clientes()
        lista    = [f"{c['id']} - {c['nombre']}" for c in clientes]
        self.combo_cliente_cita['values'] = lista
        if lista:
            self.combo_cliente_cita.current(0)
            self.actualizar_motos_cita()

    # ─── Facturación ───
    def calcular_total(self):
        try:
            subtotal = float(self.entry_subtotal.get())
            iva_pct  = float(self.entry_iva.get())
            iva      = subtotal * (iva_pct / 100)
            total    = subtotal + iva
            self.label_total.config(text=f"${total:.2f}")
        except Exception:
            messagebox.showerror("Error", "Verifique que los valores sean números válidos")

    def generar_factura(self):
        cliente_sel  = self.combo_cliente_factura.get()
        servicio_sel = self.combo_servicio_factura.get()
        if not cliente_sel or not servicio_sel:
            messagebox.showwarning("Advertencia", "Seleccione cliente y servicio")
            return
        cliente_id  = int(cliente_sel.split(' - ')[0])
        servicio_id = int(servicio_sel.split(' - ')[0])

        servicios = servicios_db.obtener_servicios_por_cliente(cliente_id)
        servicio  = next((s for s in servicios if s['id'] == servicio_id), None)
        if not servicio:
            messagebox.showerror("Error", "Servicio no encontrado")
            return

        subtotal = float(servicio['costo'])
        iva      = subtotal * 0.19
        total    = subtotal + iva
        fecha    = datetime.now().strftime("%d/%m/%Y")

        facturas_db.agregar_factura(cliente_id, servicio_id, subtotal, iva, total, fecha)
        servicios_db.actualizar_estado_servicio(servicio_id, "Facturado")
        self.actualizar_lista_facturas()
        self.actualizar_combo_servicio_factura()
        messagebox.showinfo("Éxito", "Factura generada correctamente")

    def descargar_factura_pdf(self):
        sel = self.tree_facturas.selection()
        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione una factura de la lista")
            return
        vals = self.tree_facturas.item(sel[0])['values']
        factura_id, fecha, cliente, servicio = vals[0], vals[1], vals[2], vals[3]
        subtotal, iva, total, metodo, estado = vals[4], vals[5], vals[6], vals[7], vals[8]

        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib import colors
            from reportlab.lib.units import cm
            from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle,
                                             Paragraph, Spacer, HRFlowable)
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.enums import TA_CENTER, TA_RIGHT
            import tkinter.filedialog as fd

            ruta = fd.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF", "*.pdf")],
                initialfile=f"Factura_{factura_id}_{str(cliente).replace(' ','_')}.pdf",
                title="Guardar factura como...")
            if not ruta:
                return

            doc    = SimpleDocTemplate(ruta, pagesize=A4,
                                       rightMargin=2*cm, leftMargin=2*cm,
                                       topMargin=2*cm, bottomMargin=2*cm)
            styles = getSampleStyleSheet()
            story  = []

            s_tit  = ParagraphStyle('t', fontSize=22, fontName='Helvetica-Bold',
                                    textColor=colors.HexColor('#2c3e50'), alignment=TA_CENTER)
            s_sub  = ParagraphStyle('s', fontSize=11, fontName='Helvetica',
                                    textColor=colors.HexColor('#7f8c8d'), alignment=TA_CENTER)
            s_b    = ParagraphStyle('b', fontSize=10, fontName='Helvetica-Bold')
            s_r    = ParagraphStyle('r', fontSize=10, fontName='Helvetica', alignment=TA_RIGHT)
            s_n    = styles['Normal']
            s_pie  = ParagraphStyle('p', fontSize=9, fontName='Helvetica',
                                    textColor=colors.HexColor('#95a5a6'), alignment=TA_CENTER)
            hr     = lambda: HRFlowable(width="100%", thickness=1, color=colors.HexColor('#bdc3c7'))

            story += [
                Paragraph("TALLER DE MOTOS", s_tit),
                Paragraph("Servicio técnico especializado en motocicletas", s_sub),
                Spacer(1, 0.4*cm),
                HRFlowable(width="100%", thickness=2, color=colors.HexColor('#2c3e50')),
                Spacer(1, 0.4*cm),
            ]

            info = Table([
                [Paragraph(f"<b>Factura N°:</b> {factura_id}", s_b),
                 Paragraph(f"<b>Fecha:</b> {fecha}", s_r)],
                [Paragraph(f"<b>Cliente:</b> {cliente}", s_b),
                 Paragraph(f"<b>Estado:</b> {estado}", s_r)],
            ], colWidths=[9*cm, 8*cm])
            info.setStyle(TableStyle([
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ]))
            story += [info, Spacer(1, 0.5*cm), hr(), Spacer(1, 0.4*cm),
                      Paragraph("<b>DETALLE DEL SERVICIO</b>", s_b), Spacer(1, 0.3*cm)]

            det = Table([
                ["Descripción", "Cantidad", "Valor"],
                [str(servicio), "1", str(subtotal)],
            ], colWidths=[10*cm, 3*cm, 4*cm])
            det.setStyle(TableStyle([
                ('BACKGROUND',  (0,0), (-1,0), colors.HexColor('#2c3e50')),
                ('TEXTCOLOR',   (0,0), (-1,0), colors.white),
                ('FONTNAME',    (0,0), (-1,0), 'Helvetica-Bold'),
                ('FONTSIZE',    (0,0), (-1,-1), 10),
                ('ALIGN',       (1,0), (-1,-1), 'CENTER'),
                ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#ecf0f1')]),
                ('GRID',        (0,0), (-1,-1), 0.5, colors.HexColor('#bdc3c7')),
                ('BOTTOMPADDING', (0,0), (-1,-1), 8),
                ('TOPPADDING',    (0,0), (-1,-1), 8),
            ]))
            story += [det, Spacer(1, 0.5*cm)]

            tot = Table([
                ["Subtotal:", str(subtotal)],
                ["IVA (19%):", str(iva)],
                ["TOTAL:", str(total)],
            ], colWidths=[13*cm, 4*cm])
            tot.setStyle(TableStyle([
                ('ALIGN',     (1,0),  (1,-1),  'RIGHT'),
                ('FONTNAME',  (0,2),  (-1,2),  'Helvetica-Bold'),
                ('FONTSIZE',  (0,2),  (-1,2),  12),
                ('TEXTCOLOR', (0,2),  (-1,2),  colors.HexColor('#27ae60')),
                ('LINEABOVE', (0,2),  (-1,2),  1.5, colors.HexColor('#2c3e50')),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING',    (0,0), (-1,-1), 4),
            ]))
            story += [tot, Spacer(1, 0.5*cm), hr(), Spacer(1, 0.3*cm),
                      Paragraph(f"<b>Método de pago:</b> {metodo}", s_n),
                      Spacer(1, 0.8*cm), hr(), Spacer(1, 0.2*cm),
                      Paragraph("Gracias por confiar en nuestro taller. ¡Hasta pronto!", s_pie)]

            doc.build(story)
            messagebox.showinfo("PDF generado", f"Factura guardada en:\n{ruta}")

        except ImportError:
            messagebox.showerror("Librería faltante",
                                 "Instale reportlab:\n\npip install reportlab")

    # ─── Helpers facturación ───
    def actualizar_facturacion(self, event):
        tab = event.widget.tab(event.widget.select(), "text").strip()
        if "Facturacion" in tab:
            self.cargar_clientes_factura()
            if self.combo_cliente_factura['values']:
                self.combo_cliente_factura.current(0)
                self.actualizar_combo_servicio_factura()

    def cargar_clientes_factura(self):
        clientes = clientes_db.obtener_clientes()
        self.combo_cliente_factura['values'] = [f"{c['id']} - {c['nombre']}" for c in clientes]

    def cargar_servicios_factura(self):
        sel = self.combo_cliente_factura.get()
        if not sel:
            return
        cliente_id = int(sel.split(" - ")[0])
        servicios  = servicios_db.obtener_servicios_por_cliente(cliente_id)
        self.combo_servicio_factura['values'] = [
            f"{s['id']} - {s['tipo']} - ${s['costo']}" for s in servicios]

    def actualizar_lista_facturas(self):
        for item in self.tree_facturas.get_children():
            self.tree_facturas.delete(item)
        for f in facturas_db.obtener_facturas():
            self.tree_facturas.insert('', 'end', values=(
                f['id'], f['fecha'], f['nombre_cliente'], f['tipo_servicio'],
                f"${float(f['subtotal']):.2f}",
                f"${float(f['iva']):.2f}",
                f"${float(f['total']):.2f}",
                "Efectivo", f['estado']))

    def actualizar_combo_cliente_factura(self):
        clientes = obtener_clientes()
        lista    = [f"{c['id']} - {c['nombre']}" for c in clientes]
        self.combo_cliente_factura['values'] = lista
        if lista:
            self.combo_cliente_factura.current(0)
            self.actualizar_combo_servicio_factura()

    def actualizar_combo_moto_servicio(self):
        motos = obtener_todas_las_motos_con_cliente()
        lista = [f"{m['id']} - {m['marca']} {m['modelo']} ({m['placa']}) - {m['nombre_cliente']}"
                 for m in motos]
        if hasattr(self, 'combo_moto_servicio'):
            self.combo_moto_servicio['values'] = lista

    def actualizar_combo_servicio_factura(self, event=None):
        sel = self.combo_cliente_factura.get()
        if not sel:
            return
        cliente_id = int(sel.split(" - ")[0])
        servicios  = servicios_db.obtener_servicios_por_cliente(cliente_id)
        self.combo_servicio_factura['values'] = [
            f"{s['id']} - {s['tipo']} - ${s['costo']}" for s in servicios]
