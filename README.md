# 📱 Mobile Automation - My Demo App

## 🎯 Objetivo
Automatización de pruebas móviles para la app **My Demo App** en Android e iOS, usando **Page Object Model (POM)** y ejecutables en local o nube (SauceLabs).

## 📂 Estructura del proyecto
mobile-python/
│
├── tests/              # Casos de prueba (login, carrito, etc.)
├── pages/              # Page Objects
├── config/             # Caps Android/iOS
├── drivers/            # Driver factory
├── utils/              # Utilidades (screenshots)
├── evidence/           # Evidencias de ejecución
├── conftest.py         # Configuración pytest
├── requirements.txt    # Dependencias
├── pytest.ini          # Configuración pytest
├── Jenkinsfile         # Pipeline CI/CD
└── Readme.md           # Documentación


## ⚙️ Instalación
1. Clonar el repositorio:
   
   git clone https://github.com/jnvictorq/mobile-python.git
   cd mobile-python
2. appium
3. python -m pip install -r requirements.txt 
4. python -m pytest -v --html=evidence/report.html --self-contained-html


Validar instalación

python --version
pytest --version
appium --version

Appium (Node.js requerido)

npm install -g appium
appium driver install uiautomator2
appium -v

Android SDK
Instala Android Studio desde https://developer.android.com/studio
En SDK Manager activa:
Android SDK Build-Tools
Android SDK Platform-Tools
Android SDK Command-line Tools (latest)
Configura variables de entorno:

ANDROID_HOME = C:\Users\USUARIO\AppData\Local\Android\Sdk

Path (agregar):
  %ANDROID_HOME%\platform-tools
  %ANDROID_HOME%\emulator
  %ANDROID_HOME%\cmdline-tools\latest\bin

Valida:
adb devices
emulator -list-avds
