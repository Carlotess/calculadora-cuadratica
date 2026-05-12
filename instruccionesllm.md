# CONTEXTO COMPLETO DEL PROYECTO - CALCULADORA GRÁFICA KIVY

## 🎯 OBJETIVO PRINCIPAL DEL PROYECTO
Desarrollar una aplicación móvil (APK) que grafique parábolas a partir de coeficientes (a, b, c), calcule sus raíces, y evolucione como herramienta de aprendizaje. El objetivo es **aprender** el flujo completo: desarrollo local, control de versiones con Git/GitHub, organización profesional, y compilación a APK con Buildozer/Docker.

## 📊 ESTADO ACTUAL DE LA APP
✅ **Funcionalidades implementadas:**
- Graficar parábolas a partir de coeficientes (a, b, c)
- Calcular raíces reales de la función cuadrática
- Interfaz gráfica básica en Kivy
- Archivos principales: `interfaz.py`, `graficos.py`, `matematicas.py`, `calculadora.kv`, `main.py`, `requirements.txt`

⚠️ **Pendiente/Crítico:**
- [ ] GUI "fea" (necesita diseño profesional: colores, fuentes, botones redondeados)
- [ ] Compilar a APK (tiene Docker y WSL listos, falta ejecutar Buildozer)
- [ ] Agregar nuevas funcionalidades (zoom, guardar imagen, compartir)
- [ ] Mejorar manejo de errores (raíces complejas, división por cero)

## 🛠️ ENTORNO TÉCNICO CONFIGURADO

### Sistema base
- **Windows 10** con WSL2 + Ubuntu 24.04 (WSL integrado con Docker Desktop)
- **Docker Desktop** funcionando con backend WSL2
- **VS Code** con extensión Remote-WSL, conectado al proyecto en Ubuntu

### Estructura de archivos en Ubuntu
```bash
~/proyectos/app calculadora
├── main.py
├── interfaz.py
├── graficos.py
├── matematicas.py
├── calculadora.kv
├── requirements.txt
├── venv/ (entorno virtual Python 3.10)
├── .gitignore
└── README.md (crear)

### Paquetes instalados (dentro del venv)
- ** kivy
- ** kivy_garden.matplotlib (para gráficos)
- ** Otras dependencias listadas en requirements.txt

### Comandos que funcionan
bash
# Activar entorno virtual
cd ~/proyectos/app_calculadora
source venv/bin/activate

# Ejecutar app
python main.py

# Salida esperada: ventana Kivy funcionando (con errores de MTDev/xclip que son normales en WSL)


# Usuario configurado (cambiar por datos reales)
git config --global user.name "Carlos Juarez"
git config --global user.email "juarezca@alu.frt.utn.edu.ar"

# Commits pendientes
- commit inicial: "Primera versión de mi calculadora Kivy" (solo local, no pusheado)

$$$3) Mejorar GUI con CSS-like en Kivy (colores, fuente, botones)
