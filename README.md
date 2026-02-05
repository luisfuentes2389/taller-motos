# Sistema de Gestión para Taller de Motos

## 📋 Descripción
Software completo de escritorio para gestionar todas las operaciones de un taller de motos, incluyendo clientes, motos, servicios, inventario, citas y facturación.

## 🚀 Características Principales

### 👤 Gestión de Clientes
- Registro completo de datos del cliente
- Historial de servicios por cliente
- Información de contacto y dirección

### 🏍️ Gestión de Motos
- Registro de motos asociadas a clientes
- Historial completo de mantenimiento por moto
- Información detallada (marca, modelo, año, placa, color)

### 🔧 Control de Servicios y Reparaciones
- Registro de servicios y reparaciones
- Seguimiento de estado (Pendiente, En Proceso, Completado)
- Descripción detallada de trabajos realizados
- Costos asociados a cada servicio

### 📦 Inventario de Repuestos
- Control de stock de repuestos
- Alertas de stock mínimo
- Precios unitarios
- Ajuste de inventario (entradas/salidas)

### 📅 Agenda de Citas
- Programación de citas con clientes
- Asociación de citas con motos específicas
- Estados de citas (Programada, Cancelada)
- Motivos de visita

### 💰 Facturación y Pagos
- Generación de facturas automáticas
- Cálculo de IVA
- Múltiples métodos de pago (Efectivo, Tarjeta, Transferencia)
- Historial de facturas

## 📥 Instalación

### Requisitos Previos
- Python 3.7 o superior
- Sistema operativo: Windows, macOS o Linux

### Instalación de Python
1. Descarga Python desde [python.org](https://www.python.org/downloads/)
2. Durante la instalación, marca la opción "Add Python to PATH"
3. Verifica la instalación abriendo una terminal y ejecutando:
   ```bash
   python --version
   ```

### Instalación del Software
1. Descarga el archivo `taller_motos.py`
2. Guárdalo en una carpeta de tu preferencia
3. El software usa solo librerías estándar de Python (tkinter, json, datetime), no requiere instalaciones adicionales

## 🎯 Cómo Usar

### Ejecutar el Programa

**En Windows:**
- Doble clic en el archivo `taller_motos.py`
- O abre una terminal (CMD o PowerShell) en la carpeta del archivo y ejecuta:
  ```bash
  python taller_motos.py
  ```

**En macOS/Linux:**
- Abre una terminal en la carpeta del archivo y ejecuta:
  ```bash
  python3 taller_motos.py
  ```

### Uso Básico

#### 1. Registrar un Cliente
- Ve a la pestaña "👤 Clientes"
- Completa los datos del cliente
- Haz clic en "Agregar Cliente"

#### 2. Registrar una Moto
- Ve a la pestaña "🏍️ Motos"
- Selecciona el cliente dueño de la moto
- Completa los datos de la moto
- Haz clic en "Registrar Moto"

#### 3. Registrar un Servicio
- Ve a la pestaña "🔧 Servicios"
- Selecciona la moto a la que se le hará el servicio
- Describe el tipo de servicio y los detalles
- Ingresa el costo
- Haz clic en "Registrar Servicio"

#### 4. Ver Historial de una Moto
- En la pestaña "🏍️ Motos"
- Selecciona una moto de la lista
- Haz clic en "Ver Historial"
- Se mostrará todos los servicios realizados a esa moto

#### 5. Gestionar Repuestos
- Ve a la pestaña "📦 Repuestos"
- Agrega nuevos repuestos con código, nombre, cantidad y precio
- Usa "Ajustar Stock" para modificar cantidades
- El sistema alertará cuando un repuesto esté bajo en stock

#### 6. Agendar Citas
- Ve a la pestaña "📅 Citas"
- Selecciona cliente y moto
- Ingresa fecha (DD/MM/YYYY) y hora (HH:MM)
- Describe el motivo de la cita
- Haz clic en "Agendar Cita"

#### 7. Generar Facturas
- Ve a la pestaña "💰 Facturación"
- Selecciona cliente y servicio completado
- Ingresa el subtotal y porcentaje de IVA
- Haz clic en "Calcular Total"
- Selecciona el método de pago
- Haz clic en "Generar Factura"

### Guardar y Cargar Datos

**Guardar Datos:**
- Ve al menú "Archivo" → "Guardar Datos"
- Los datos se guardarán en un archivo `taller_datos.json`

**Cargar Datos:**
- Al iniciar el programa, automáticamente carga los datos si existe el archivo
- También puedes usar "Archivo" → "Cargar Datos"

## 💡 Consejos de Uso

1. **Guarda frecuentemente**: Usa "Archivo" → "Guardar Datos" regularmente para no perder información

2. **Backup**: Haz copias de seguridad del archivo `taller_datos.json` periódicamente

3. **Historial de motos**: Revisa el historial antes de cada servicio para conocer los trabajos previos

4. **Stock de repuestos**: Mantén actualizado el inventario para evitar faltantes

5. **Estados de servicio**: Actualiza el estado de los servicios a medida que avanzas en el trabajo

## 🔧 Solución de Problemas

**El programa no inicia:**
- Verifica que Python esté instalado correctamente
- Asegúrate de que tkinter esté instalado (viene por defecto con Python)

**No se guardan los datos:**
- Verifica que tienes permisos de escritura en la carpeta
- Cierra el programa antes de copiar el archivo de datos

**Error al cargar datos:**
- Verifica que el archivo `taller_datos.json` no esté corrupto
- Puedes eliminar el archivo para empezar de cero

## 📞 Estructura de Datos

El sistema guarda toda la información en formato JSON con las siguientes estructuras:

- **Clientes**: ID, nombre, teléfono, email, dirección
- **Motos**: ID, cliente_id, marca, modelo, año, placa, color, historial
- **Servicios**: ID, moto_id, fecha, tipo, descripción, costo, estado
- **Repuestos**: código, nombre, descripción, cantidad, precio, stock_mínimo
- **Citas**: ID, cliente_id, moto_id, fecha, hora, motivo, estado
- **Facturas**: número, fecha, cliente_id, servicio_id, subtotal, iva, total, método_pago, estado

## 🎨 Características de la Interfaz

- Interfaz moderna con pestañas organizadas
- Tablas interactivas con scroll
- Botones de acción claramente identificados
- Formularios intuitivos
- Alertas y confirmaciones para acciones importantes

## 📝 Licencia

Este software es de uso libre para talleres de motos.

---

**Desarrollado para facilitar la gestión diaria de talleres de motos** 🏍️✨
