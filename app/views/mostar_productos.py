import flet as ft
from typing import Any
from app.services.transacciones_api_productos import list_products, get_product, create_product, update_product, delete_product
from app.components.popup import show_popup, show_popup_auto_close, show_snackbar, confirm_dialog
from app.components.error import ApiError, api_error_to_text
from app.styles.estilos import Colors, Textos_estilos, Card
from app.views.nuevo_editar import formulario_nuevo_editar_producto


def products_view(page: ft.Page) -> ft.Control:
    ########## Nuevo producto ##########
    #Esta función se ejecuta al hacer click en "Nuevo producto"
    #lo que hace en primer lugar es abrir la ventana para captura de datos
    def inicio_nuevo_producto(e):
        #Se crea la función para transferir al formulario de nuevo producto
        async def crear_nuevo_producto(data:dict): #Esta función se lleva a la ventana para capturar
            try:
                #Se conecta a transacciones_api_productos.py para crear en la BD un nuevo producto
                create_product(data)
                await show_snackbar(page, "Éxito", "Producto creado.", bgcolor=Colors.SUCCESS)
                await actualizar_data()
            except ApiError as ex:
                await show_popup(page, "Error", api_error_to_text(ex))
            except Exception as ex:
                await show_snackbar(page, "Error", str(ex), bgcolor=Colors.DANGER)

        #Se llama a la función para abrir la ventana y poder capturar los datos,
        #regresa 3 funciones(dlg,open_,close), se ejecuta open_()
        dlg,open_,close = formulario_nuevo_editar_producto(page, on_submit=crear_nuevo_producto, initial=None)
        open_() #Abre la ventana

    ########## FIN nuevo producto ##########
    btn_nuevo = ft.Button("Nuevo producto",icon=ft.Icons.ADD,on_click=inicio_nuevo_producto)

    ##### editar  ##########################
   
    #Esta función se ejecuta al hacer click en el icono "editar"
    # Lo que hace en primer lugar es abrir la ventana para modificar los datos del producto
    # Esa nueva ventana ya contendrá los datos listos para ser editados
    def inicio_editar_producto(p:dict[str,Any]):
        async def editar_producto(data:dict):
            try:
                await update_product(p["id"], data)
                close()
                await show_snackbar(page,"Éxito","Producto actualizado",bgcolor=Colors.SUCCESS)
                await actualizar_data()
            except ApiError as ex:
                await show_popup(page,"Error",api_error_to_text(ex))
            except Exception as ex:
                await show_snackbar(page,"Error",str(ex),bgcolor=Colors.DANGER)

        dlg, open_, close = formulario_nuevo_editar_producto(page, on_submit=editar_producto, initial=p)
        open_()
    rows_data: list[dict[str, Any]] = []
    total_items = 0
    total_text = ft.Text("Total de productos: (cargando...)", style=Textos_estilos.H4)

    # Encabezados
    columnas = [
        ft.DataColumn(label=ft.Text("Nombre", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Cantidad", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Ingreso", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Min", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Max", style=Textos_estilos.H4)),
        ft.DataColumn(ft.Text("..."))
    ]

    # Se crea la tabla con los encabezados
    tabla = ft.DataTable(
        columns=columnas,
        rows=[],
        width=900,
        heading_row_height=60,
        heading_row_color=Colors.BG,
        data_row_max_height=60,
        data_row_min_height=48
    )

    #return tabla
    async def actualizar_data():
        nonlocal rows_data, total_items
        try:
            data = list_products(limit=200, offset=0)
            total_items = int(data.get("total", 0))
            total_text.value = f"Total de productos: {total_items}"
            total_text.update()
            rows_data = data.get("items", []) or []
            actualizar_filas()
        except Exception as ex:
            await show_snackbar(page, "Error", str(ex), bgcolor=Colors.DANGER)

    def actualizar_filas():
        nuevas_filas = []
        for p in rows_data:
            nuevas_filas.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(p.get("name", "N/A"))),
                        ft.DataCell(ft.Text(str(p.get("quantity", "N/A")))),
                        ft.DataCell(ft.Text(p.get("ingreso_date", "N/A"))),
                        ft.DataCell(ft.Text(str(p.get("min_stock", "N/A")))),
                        ft.DataCell(ft.Text(str(p.get("max_stock", "N/A")))),
                        #se agrega para editar el producto
                        ft.DataCell(
                            ft.Row(
                                controls=[
                                    ft.IconButton(icon=ft.Icons.EDIT, tooltip="editar",on_click=lambda e, p=p: inicio_editar_producto(p)),
                                    #ft.IconButton(icon=ft.Icons.DELETE, tooltip="borrar",on_click=lambda e, p=p: inicio_borrar_producto(p))
                                ]
                            )
                        )
                    ]
                )
            )
        tabla.rows = nuevas_filas
        tabla.update() 

    
    contenido= ft.Column(
        spacing=30,
        scroll=ft.ScrollMode.AUTO,
        controls=[btn_nuevo, total_text, ft.Container(content=tabla)]
    )

    page.run_task(actualizar_data)
    tarjeta= ft.Container(content=contenido,**Card.tarjeta )
    final= ft.Container(expand=True, align=ft.Alignment(0,-1), content=tarjeta)
    
    
    
    return final

