# YamaControl v1.0.0

[English](README.md) | **Español**

Utilidad libre y no oficial para Windows que permite configurar la iluminación RGB y las macros del teclado **Redragon K550RGB-1 (Yama)**.

## Créditos y estado

Esta es una bifurcación de [aldoboomer/redragon-yama-control](https://github.com/aldoboomer/redragon-yama-control), mantenida por [JSekellick](https://github.com/JSekellick). El autor original, aldoboomer, desarrolló la aplicación y descifró el protocolo del teclado. Se conserva el copyright y la [licencia MIT](LICENSE) originales. OpenRGB aportó información sobre los efectos EVision según el proyecto original. No existe afiliación ni respaldo de Redragon.

La versión 1.0.0 incorpora una interfaz bilingüe, distribuciones ANSI e ISO, configuración inicial, protección de datos y un ejecutable portátil. Las 44 pruebas automatizadas pasaron en el entorno de desarrollo de Windows. Falta comprobar el paquete en otro equipo sin Python instalado.

## Inicio rápido — Windows x64 portátil

1. Abra [GitHub Releases](https://github.com/JSekellick/redragon-yama-control/releases) y seleccione una versión disponible.
2. Descargue el ZIP portátil y extráigalo en una carpeta con permisos de escritura.
3. Cierre completamente el software oficial de Redragon, incluido el icono de la bandeja del sistema.
4. Conecte el teclado y ejecute `YamaControl.exe`.
5. Seleccione el idioma y la distribución física del teclado en el primer inicio. Conserve la copia de seguridad inicial.

No se requiere instalar Python para ejecutar el paquete portátil. El ejecutable no está firmado; Windows puede mostrar una advertencia. Compruebe la procedencia y la suma SHA-256 publicada antes de ejecutarlo. No desactive las protecciones del sistema.

La carpeta `Data`, junto al ejecutable, contiene los ajustes, diseños y copias de seguridad. Para trasladar la aplicación conservando sus datos, copie toda la carpeta. No comparta los datos personales.

## Funciones

- Interfaz en inglés y español, con selección independiente de la distribución física.
- Visualización ISO latinoamericana y ANSI estadounidense. Se verificaron 22 posiciones LED en ANSI (dos sin LED); las restantes se deducen del mapa original.
- Programación de G1–G12 por perfil P1, P2 y P3, con 3072 bytes de memoria compartida para macros.
- Grabación, edición y generación de macros desde texto según la distribución activa de Windows.
- 19 efectos de iluminación, colores por tecla, pincel, rectángulo, grupos, degradados, deshacer y rehacer.
- Diseños guardados, vista previa animada y copia de iluminación entre perfiles.
- Copia de seguridad y restauración de la configuración del teclado.

## Uso

Seleccione el perfil que desee modificar. Los cambios de idioma y distribución se guardan entre sesiones; no modifican la distribución de entrada de Windows.

### Iluminación

Seleccione un efecto. Los controles de velocidad, dirección, color y multicolor dependen del efecto seleccionado. La dirección está disponible para ola corta, ola larga, rueda de color y arcoíris vertical. En modo personalizado, pinte las teclas con el pincel o rectángulo, use los grupos o aplique degradados. El clic derecho permite tomar el color de una tecla. Ctrl+Z y Ctrl+Y deshacen y rehacen cambios. Seleccione aplicar al teclado para guardar los cambios. Los colores personalizados son estáticos; las animaciones personalizadas no están implementadas.

### Macros G1–G12

Cree una macro, grabe pulsaciones o introduzca texto, edite los eventos y seleccione la macro en la tecla G correspondiente. Guarde las macros en el teclado. La opción de fábrica conserva el comportamiento original de la tecla Rec. La configuración guardada funciona sin mantener abierta la aplicación. La reasignación de teclas normales todavía no está implementada.

### Copias de seguridad

En el primer inicio correcto con el teclado conectado se intenta crear `Data/respaldo-inicial.json` (modo portátil) o `%APPDATA%/yama-control/respaldo-inicial.json` (desde código fuente), si no existe. Puede guardar otras copias desde la pestaña de respaldo. Restaurar reemplaza la configuración almacenada; no desconecte el teclado durante la escritura.

## Ejecutar desde el código fuente

Se ha utilizado Windows 11 y Python 3.12 en el desarrollo. Desde la raíz del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m yama
```

Para las pruebas:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Compatibilidad y advertencias

- El modelo previsto es K550RGB-1, USB `320F:5000`. Otros teclados pueden compartir ese identificador sin ser compatibles.
- Guarde una copia de seguridad antes de escribir cambios. La memoria no volátil tiene una vida útil de escritura limitada; evite escrituras repetitivas innecesarias.
- Las macros y copias pueden contener contraseñas o datos privados legibles. No publique esos archivos ni use macros para almacenar contraseñas de forma segura.
- El software se proporciona tal cual, sin garantía, conforme a la licencia MIT.
- Si no se detecta el teclado, compruebe la conexión USB y cierre el software oficial. Si la rueda de volumen no funciona, revise otras aplicaciones que intercepten las teclas multimedia.

## Desarrollo

Consulte el [README en inglés](README.md) para los detalles del protocolo y la información técnica, [CHANGELOG.md](CHANGELOG.md) para los cambios y [ROADMAP.md](ROADMAP.md) para los planes futuros. Se agradecen informes de errores y contribuciones; no adjunte macros o copias de seguridad privadas.
