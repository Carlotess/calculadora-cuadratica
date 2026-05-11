from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.properties import ObjectProperty
from kivy.uix.widget import Widget

from matematicas import resolver_cuadratica

# Importar matplotlib y el puente con Kivy
import matplotlib.pyplot as plt
import numpy as np
from kivy_garden.matplotlib import FigureCanvasKivyAgg



class GraficoWidget(BoxLayout):
    """Widget para mostrar el gráfico"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.size_hint_y = 0.6
        self.figura_actual = None
    
    def dibujar_parabola(self, A, B, C):
        """Dibuja la parábola en el widget"""
        # Limpiar widget anterior si existe
        self.clear_widgets()
        
        # Crear valores x e y
        x = np.linspace(-10, 10, 400)
        y = A*x**2 + B*x + C
        
        # Crear figura y ejes
        fig, ax = plt.subplots(figsize=(6, 4))
        
        # Dibujar la parábola
        ax.plot(x, y, 'b-', linewidth=2, label=f'{A}x² + {B}x + {C}')
        
        # Dibujar ejes (líneas en x=0 e y=0)
        ax.axhline(0, color='black', linewidth=0.8, linestyle='-')
        ax.axvline(0, color='black', linewidth=0.8, linestyle='-')
        
        # Dibujar las raíces si son reales (para mejor visualización)
        # Calcular discriminante para ver si las raíces son reales
        discriminante = B**2 - 4*A*C
        if discriminante >= 0 and A != 0:
            import math
            r1 = (-B - math.sqrt(discriminante)) / (2*A)
            r2 = (-B + math.sqrt(discriminante)) / (2*A)
            # Marcar las raíces en el eje x
            if -10 <= r1 <= 10:
                ax.plot(r1, 0, 'ro', markersize=8, label=f'Raíz: {r1:.2f}')
            if -10 <= r2 <= 10 and r2 != r1:
                ax.plot(r2, 0, 'ro', markersize=8, label=f'Raíz: {r2:.2f}')
        
        # Configurar el gráfico
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_title(f"Parábola: {A}x² + {B}x + {C}", fontsize=12, fontweight='bold')
        ax.set_xlabel("x", fontsize=10)
        ax.set_ylabel("y", fontsize=10)
        
        # Personalizar los bordes (spines) - CORREGIDO
        # Mover los ejes al centro o mantenerlos abajo/izquierda
        if min(y) <= 0 <= max(y):  # Si la parábola cruza el eje y=0
            ax.spines['left'].set_position('zero')
            ax.spines['bottom'].set_position('zero')
            ax.spines['right'].set_color('none')
            ax.spines['top'].set_color('none')
        else:
            # Si no cruza, mantener bordes normales
            ax.spines['left'].set_visible(True)
            ax.spines['bottom'].set_visible(True)
            ax.spines['right'].set_visible(False)
            ax.spines['top'].set_visible(False)
        
        # Ajustar los límites de los ejes para mejor visualización
        margin_x = max(1, abs(max(x) - min(x)) * 0.1)
        margin_y = max(1, abs(max(y) - min(y)) * 0.1)
        
        ax.set_xlim(-10, 10)
        # Ajustar límite y dinámicamente
        y_max = max(abs(max(y)), abs(min(y))) + margin_y
        ax.set_ylim(-min(y_max, 20), min(y_max, 20))
        
        # Agregar leyenda si hay elementos
        if discriminante >= 0 and A != 0:
            ax.legend(loc='best', fontsize=8)
        
        # Mejorar la visualización
        ax.tick_params(axis='both', which='major', labelsize=8)
        
        # Agregar sombreado suave
        ax.fill_between(x, y, alpha=0.1, color='blue')
        
        # Agregar la figura al widget
        canvas = FigureCanvasKivyAgg(fig)
        self.add_widget(canvas)
        self.figura_actual = fig
        
        # Forzar actualización
        plt.close(fig)  # Cerrar la figura de matplotlib para liberar memoria


class CalculadoraCuadratica(BoxLayout):
    """Widget principal de la calculadora"""
    inputA = ObjectProperty(None)
    inputB = ObjectProperty(None)
    inputC = ObjectProperty(None)
    resultado_label = ObjectProperty(None)
    grafico_widget = ObjectProperty(None)
    
    def calcular(self):
        """Calcula las raíces y actualiza la interfaz"""
        try:
            A = float(self.inputA.text)
            B = float(self.inputB.text)
            C = float(self.inputC.text)
            
            resultado = resolver_cuadratica(A, B, C)
            
            if "error" in resultado:
                self.resultado_label.text = resultado["error"]
                return
            
            R1 = resultado["R1"]
            R2 = resultado["R2"]
            
            texto = f"[b]{resultado['tipo']}[/b]\n\n"
            
            if isinstance(R1, complex):
                texto += f"R₁ = {R1.real:.2f} + {abs(R1.imag):.2f}i\n"
                texto += f"R₂ = {R2.real:.2f} - {abs(R2.imag):.2f}i"
            else:
                texto += f"R₁ = {R1:.4f}\n"
                texto += f"R₂ = {R2:.4f}"
            
            self.resultado_label.text = texto
            self.resultado_label.markup = True
            
            # Dibujar la parábola
            self.grafico_widget.dibujar_parabola(A, B, C)
            
        except ValueError:
            self.resultado_label.text = "[color=ff0000]Error: Ingrese valores numéricos válidos[/color]"
            self.resultado_label.markup = True
        except Exception as e:
            self.resultado_label.text = f"[color=ff0000]Error: {str(e)}[/color]"
            self.resultado_label.markup = True


class CalculadoraApp(App):
    def build(self):
        return CalculadoraCuadratica()
    
    def on_stop(self):
        """Limpiar recursos al cerrar la app"""
        pass


if __name__ == "__main__":
    CalculadoraApp().run()
