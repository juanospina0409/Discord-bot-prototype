# Discord Bot - Prototype

Este proyecto es un bot de Discord simple escrito en Python. A continuación se detallan los pasos para configurarlo y ejecutarlo correctamente.

## Requisitos Previos

- **Python 3.8** o superior.
- Una cuenta de Discord y un Token de Bot (obtenido en el [Discord Developer Portal](https://discord.com/developers/applications)).

## Instalación y Configuración

Sigue estos pasos para preparar el entorno:

### 1. Entorno Virtual
Es altamente recomendable usar un entorno virtual para no afectar la instalación de Python de tu sistema ni tener conflictos de librerías.

**Crear el entorno virtual:**
```bash
python3 -m venv venv
```

**Activar el entorno virtual:**
- **Linux/Mac:**
  ```bash
  source venv/bin/activate
  ```
- **Windows:**
  ```powershell
  .\venv\Scripts\Activate
  ```
*(Verás que tu terminal muestra `(venv)` al principio de la línea)*.

### 2. Instalar Librerías
Las librerías necesarias son principalmente `discord.py` y `python-dotenv`. Puedes instalarlas todas usando el archivo `requirements.txt` incluido.

Asegúrate de tener el entorno activado y ejecuta:
```bash
pip install -r requirements.txt
```

Si prefieres instalarlas manualmente:
```bash
pip install discord.py python-dotenv requests
```

### 3. Configurar el Token
El bot necesita un token para conectarse. El código busca este token en un archivo de variables de entorno.

1. Crea un archivo llamado `.env` en la misma carpeta que `main.py`.
2. Escribe tu token dentro del archivo `.env` de la siguiente manera:
   ```env
   TOKEN=TU_TOKEN_SECRETO_AQUI
   ```

## Ejecución del Bot

Una vez instalado todo y configurado el `.env`:

1. **Asegúrate de que el entorno virtual esté activado** (debes ver `(venv)`).
2. Ejecuta el archivo principal:
   ```bash
   python main.py
   ```

Alternativamente, sin activar el entorno, puedes usar la ruta directa al ejecutable de Python del entorno virtual:
```bash
./venv/bin/python main.py
```

## Comandos Disponibles

- **Prefijo:** `$`
- **Comandos de texto:**
  - `$test <texto>`: El bot repetirá el texto que escribas y mostrará tu nombre de usuario.
- **Comandos Slash (/):**
  - `/hello`: El bot te saludará mencionándote.

## Solución de Problemas Comunes

- **Error: `ModuleNotFoundError: No module named 'discord'`**:
  Esto ocurre si intentas ejecutar el bot con el Python de tu sistema en lugar del entorno virtual. Asegúrate de activar el entorno (`source venv/bin/activate`) o usar la ruta completa (`./venv/bin/python`).
