from turtle import color

import flet as ft
class Colors:
    BG= "#EDEAEA"
    CARD= "#26378E"
    BORDER= "#26378E"
    TEXT= "#575758"
    PRIMARY= "#334E9B"
    SUCCESS= "#28A745"
    DANGER= "#DC3545"
    WHITE= "#FFFFFF"
    BLACK= "#000000"


class Textos_estilos:
    H1= ft.TextStyle(size=26, height=1.2,weight=ft.FontWeight.W_300, font_family="sans_serif", color=ft.Colors.BLACK) 
    H2= ft.TextStyle(size=20, height=1.2,weight=ft.FontWeight.W_300, font_family="sans_serif", color=ft.Colors.BLACK) 
    H3= ft.TextStyle(size=14, height=1.2,weight=ft.FontWeight.W_300, font_family="sans_serif", color=ft.Colors.BLACK)
    H4= ft.TextStyle(size=12, height=1.2,weight=ft.FontWeight.W_300, font_family="sans_serif", color=ft.Colors.BLACK) 
    text= ft.TextStyle(size=12, height=1.2,weight=ft.FontWeight.W_300, font_family="sans_serif", color=ft.Colors.BLACK) 

class Inputs:
    INPUT_PRIMARY={
        "border_color":Colors.BORDER,
        "focused_border_color":Colors.PRIMARY,
        "cursor_color":Colors.PRIMARY,
        "width":500,
        "text_style": Textos_estilos.text,
        "label_style": Textos_estilos.text,
        "bgcolor":Colors.BG
    }

class Buttons:
    BUTTON_PRIMARY=ft.ButtonStyle(
        color=Colors.WHITE,
        bgcolor=Colors.PRIMARY,
        padding=10,
        shape=ft.RoundedRectangleBorder(radius=5)
    )
    

    BUTTON_SUCCESS=ft.ButtonStyle(
        color=Colors.WHITE,
        bgcolor=Colors.SUCCESS,
        padding=10,
        shape=ft.RoundedRectangleBorder(radius=5)
        )
        

    BUTTON_DANGER=ft.ButtonStyle(
        color=Colors.WHITE,
        bgcolor=Colors.DANGER,
        padding=10,
        shape=ft.RoundedRectangleBorder(radius=5)
    )
    
    
    
class Card:
    tarjeta={

        "width":600,

        "padding":20,}