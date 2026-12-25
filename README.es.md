<p align="center"><a href="README.md">English</a> · <strong>Español</strong></p>

<div align="center">
  <img src="logo_solo.png" alt="PeruSpatial Hub" width="112">

# PeruSpatial Hub

**Servicios geoespaciales oficiales del Perú, desde QGIS**

Explora directorios ArcGIS REST y WMS de instituciones públicas, busca en
un catálogo local y carga servicios ráster o vectoriales con proveedores nativos.

[![Source 1.4.1](https://img.shields.io/badge/source-1.4.1-2563eb)](metadata.txt)
[![Release](https://img.shields.io/github/v/release/jordan-zav/Peruspatial-Hub?color=7c3aed)](https://github.com/jordan-zav/Peruspatial-Hub/releases/latest)
[![Tests](https://img.shields.io/github/actions/workflow/status/jordan-zav/Peruspatial-Hub/tests.yml?branch=main&label=tests)](https://github.com/jordan-zav/Peruspatial-Hub/actions/workflows/tests.yml)
[![QGIS 3.34–3.x · 4.4–4.x](https://img.shields.io/badge/QGIS-3.34%2B%20%7C%204.4%2B-589632?logo=qgis&logoColor=white)](https://qgis.org/)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-0f766e)](LICENSE)

</div>

La release 1.4.0 de GitHub se reemitió con un lector XML WMS incremental y
restricciones de seguridad después del bloqueo del archivo original en el portal
QGIS. Consulte la [corrección de seguridad XML](docs/SECURITY_XML_20261028.md).
El portal QGIS exige un número nuevo para otra subida; actualizar los archivos
de GitHub no levanta allí el bloqueo de la versión original.

> [!IMPORTANT]
> El catálogo describe servicios externos cuya disponibilidad, esquema y
> condiciones pueden cambiar. Conserva la atribución institucional y comprueba
> datum y CRS antes del análisis.

PeruSpatial Hub centraliza el acceso a infraestructuras de datos espaciales de
instituciones públicas del Perú para geología, geografía, teledetección,
ambiente, hidrocarburos, hidrogeología, arqueología y gestión territorial.

La versión **1.4.1** admite QGIS 3.34 o posterior de la serie 3.x (Qt5) y
QGIS 4.4 o posterior de la serie 4.x (Qt6). Conserva el catálogo auditado, las columnas de tipo de dato
y fuente, la carga de mapas ráster y las correcciones de navegación, favoritos y teclado.
Consulte la [campaña de pruebas de uso y estrés](docs/USER_STRESS_AUDIT_20261028.md).

## Flujo general

~~~text
Catálogo local de instituciones y servicios
                    │
                    ▼
 Búsqueda instantánea sin consultar internet
                    │
                    ▼
 Expansión explícita ──► consulta REST/WMS en vivo
                    │
                    ▼
 Subcapa raster/vector ──► proveedor nativo de QGIS
                    │
                    ▼
 Proyecto QGIS + atribución + control de datum/CRS
~~~

## Búsqueda local instantánea

El plugin incluye un inventario de más de 8,000 servicios y capas oficiales. Escribir en el buscador filtra únicamente ese archivo local, con un breve debounce y un máximo de 200 resultados visibles. **La búsqueda no realiza solicitudes HTTP** y no depende de la velocidad de los geoportales.

Las consultas en vivo ocurren solamente cuando el usuario expande explícitamente un servidor o servicio, o cuando añade una capa al mapa. El inventario puede regenerarse fuera de QGIS con:

~~~bash
python scripts/build_catalog.py
~~~

Los servidores con errores de certificado, autenticación o disponibilidad permanecen accesibles desde el explorador en vivo, pero nunca bloquean el cuadro de búsqueda.

## Descarga

Descarga el ZIP instalable desde la [última release](https://github.com/jordan-zav/Peruspatial-Hub/releases/latest) y cárgalo mediante **Complementos → Administrar e instalar complementos → Instalar a partir de ZIP**.

## Licencia de código abierto

PeruSpatial Hub se distribuye bajo la GNU General Public License v3.0. Puede usar, estudiar, modificar y redistribuir el código de acuerdo con los términos incluidos en el archivo LICENSE.

---

## Funciones

1. **Catálogo Unificado**: Directorios GIS oficiales verificados y clasificados por institución y temática. Cada directorio descubre dinámicamente los servicios que la institución publica en ese momento.
2. **Búsqueda local**: Filtra el inventario por palabras clave (por ejemplo, "sismos", "concesiones" o "cuencas") y por categoría.
3. **Carga de capas**: Expande un servicio ArcGIS REST o WMS y haz doble clic en una capa para añadirla al mapa mediante el proveedor de QGIS correspondiente.
4. **Integración con el Explorador de QGIS**: Registra de forma individual o masiva todas las conexiones oficiales del catálogo directamente en el panel **Explorador** nativo de QGIS (bajo las categorías WMS/WMTS y ArcGIS REST).
5. **Avisos de datum**: Las fuentes marcadas con posibles capas en **PSAD56** muestran un recordatorio para revisar el CRS y la transformación al sistema del proyecto. El aviso no sustituye la validación espacial de los datos.
6. **Fuentes y acceso**: El botón **Fuentes** muestra las notas de disponibilidad incluidas en el catálogo. En **Herramientas** puede verificar servidores y configurar el acceso privado mediante el administrador de autenticación de QGIS.
---

## Servidores de información integrados y verificados

La auditoría de servicios se repitió el 28 de octubre de 2026. Cada fuente del inventario registra su fecha de revisión. Las entradas anteriores se conservan y se marcan si una rama no pudo verificarse de nuevo. Como son servicios externos, su disponibilidad puede cambiar.

*   **INGEMMET (GEOCATMIN)**: dos directorios ArcGIS REST activos con catastro minero, geología, geoquímica y otros servicios publicados por la institución.
*   **IGN e IDEP**: cartografía nacional y directorios institucionales publicados mediante ArcGIS REST.
*   **ANA mediante IDEP**: servicio institucional con humedales costeros, manantiales, glaciares, estaciones hidrometeorológicas y unidades hidrográficas.
*   **IGP**: directorio ArcGIS REST oficial, catálogo WMS general y accesos WMS directos a Condición NDVI y Anomalías NDVI de los últimos 30 días. Incluye las capas empleadas por Zonifica Perú, estaciones isotópicas, monitoreo sísmico y volcánico, mapas base y otras colecciones públicas. Tanto las capas REST como las WMS pueden explorarse y añadirse directamente al mapa.
*   **MINAM**: directorio ArcGIS REST del Geoservidor MINAM, con servicios ambientales y de zonificación publicados actualmente.
*   **SERNANP**: directorio ArcGIS REST con gestión, monitoreo y cartografía de áreas naturales protegidas.
*   **SERFOR**: nuevo directorio oficial de GeoSERFOR con servicios forestales, imágenes, geoprocesamiento y visor.
*   **Ministerio de Cultura**: directorio oficial SIGDA con los servicios que la institución mantiene publicados.
*   **OSINERGMIN**: Mapa Energético Minero con servicios de electricidad, gas natural, hidrocarburos, minería y cartografía.
*   **OEFA**: directorio PIFA con servicios públicos de monitoreo, fiscalización, emergencias ambientales, vigilancia y datos interoperables.
*   **ANA/SNIRH**: directorio directo de recursos hídricos nacionales, adicional al espejo de IDEP.
*   **CENEPRED/SIGRID**: directorio público de riesgos, peligros y gestión de desastres.
*   **MTC/Provías Nacional**: red vial e infraestructura de transportes.
*   **MIDAGRI**: servicios públicos interoperables del catastro rural.
*   **SENAMHI**: siete WMS temáticos de clima, precipitación, cambio de precipitación, zonas de vida, erosión e incendios.
*   **SENACE**: directorios públicos de interoperabilidad y GeoSENACE para certificaciones ambientales y áreas de influencia.

Consulte el [informe de auditoría y mantenimiento](docs/AUDIT_20261028.md) para conocer el alcance de la comprobación y sus límites.

### Fuentes no integradas actualmente

*   **INEI y catálogo general SENAMHI**: los endpoints generales evaluados agotaron el plazo. Los siete WMS temáticos SENAMHI sí respondieron y están incorporados. Un timeout no demuestra una baja permanente.
*   **COFOPRI**: el endpoint evaluado presentó un problema de certificado TLS. No se integró desactivando su validación.
*   **SUNARP**: el Visor BGR requiere DNI vigente, fecha de emisión y captcha. No existe un directorio REST anónimo verificado que el plugin pueda registrar responsablemente.

El botón de información de la interfaz mantiene este diagnóstico visible dentro de QGIS. El plugin no incluye credenciales, no elude captchas y no desactiva la validación de certificados.

---

## Instalación Manual

Para instalar la versión publicada, descargue el ZIP de la [última release](https://github.com/jordan-zav/Peruspatial-Hub/releases/latest) y abra **Complementos → Administrar e instalar complementos → Instalar a partir de ZIP** en QGIS. Active PeruSpatial Hub y abra su panel desde el menú o el icono de la barra.

También puede instalar manualmente una carpeta extraída del ZIP:

1. Localice la carpeta de plugins de su perfil de QGIS. Normalmente se encuentra en:
   * **Windows**: C:\Users\TuUsuario\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins\
   * **Linux**: ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   * **macOS**: /Users/TuUsuario/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/
2. Copie la carpeta completa peruspatial_hub dentro del directorio plugins anterior.
3. Abra QGIS, vaya al menú superior **Complementos** > **Administrar e instalar complementos...**
4. Busque **PeruSpatial Hub** en la sección "Instalados" y active la casilla correspondiente.
5. Verá el ícono del complemento en la barra de herramientas de complementos y una opción en el menú **Complementos** > **PeruSpatial Hub** para abrir el panel.

---

## Reglas Críticas de Precisión Espacial (Datum y CRS)

Si está trabajando con datos arqueológicos o geofísicos en el Perú, siga rigurosamente estas reglas:

*   **No asuma WGS84 como único datum**: Las capas antiguas y planos arqueológicos heredados suelen estar en **PSAD56 (Provisional South American 1956)**. Si simplemente "define" la proyección como WGS84, sufrirá un **desfase de hasta 200 metros** en el terreno.
*   **Use transformaciones de datum oficiales**: Al importar datos de instituciones como el Ministerio de Cultura en PSAD56, aplique siempre herramientas de reproyección utilizando los coeficientes oficiales de transformación hacia WGS84/SIRGAS.
*   **Mantenga un CRS Maestro de Proyecto**: Realice el procesamiento geofísico y mapeo en un único CRS proyectado (generalmente UTM Huso 17S, 18S o 19S dependiendo de la ubicación regional en el Perú).

## Soporte y código fuente

Desarrollado por [Jordan Zavaleta](https://gisgeo.dev).

El código fuente y el seguimiento de incidencias se encuentran en [GitHub](https://github.com/jordan-zav/peruspatial-hub).

## Desarrollo

Las funciones de construcción de URLs se prueban sin depender de una instalación de QGIS:

~~~bash
python -m pip install -r requirements-dev.txt
python -m pytest
python scripts/package_plugin.py
~~~

El empaquetador crea un ZIP con la carpeta <code>peruspatial_hub</code> requerida por QGIS.

## Estado del proyecto

La fuente 1.4.1 se encuentra en revisión continua. El catálogo local y las
funciones puras tienen pruebas automatizadas; antes de cada release también se
deben verificar el ZIP, la carga del complemento y una muestra de servicios en
QGIS. Que un endpoint responda no garantiza que todas sus subcapas, metadatos o
políticas permanezcan sin cambios.

## Licencia y atribución

PeruSpatial Hub se distribuye bajo la [GNU General Public License v3.0](LICENSE).
Los datos y servicios consultados no cambian de licencia: conservan la autoría,
atribución y condiciones de cada institución pública proveedora.

Jordan Zavaleta — GisGeo Dev<br>
[jordanzav@gisgeo.dev](mailto:jordanzav@gisgeo.dev) · [gisgeo.dev](https://gisgeo.dev)

### Organización del panel

El buscador y el filtro de categorías están sobre el catálogo. Al seleccionar un servicio o una capa, sus detalles aparecen debajo. **Añadir al mapa** es la acción principal; **Registrar conexión** guarda la selección en el navegador de QGIS. El menú **Herramientas** reúne copiar URL, abrir en el navegador, configurar acceso privado, registrar todas las conexiones, verificar servidores y consultar la información del complemento. **Fuentes** muestra la disponibilidad documentada de las instituciones.

La columna **Tipo de dato** muestra **Ráster**, **Vectorial** o **Tabla**. La columna **Fuente** identifica la conexión: MapServer, FeatureServer, ImageServer, WMS o REST. Los servicios MapServer aparecen como Ráster y permiten añadir el mapa completo con la simbología publicada por la institución. También se pueden expandir para cargar sus subcapas vectoriales. En una subcapa MapServer, el menú de clic derecho ofrece **Añadir como mapa ráster**. Los resultados mantienen visible el mapa completo antes de sus numerosas subcapas. Una imagen renderizada de MapServer conserva el estilo del servidor; para analizar valores de píxel originales, use el servicio de imagen o dataset que publique la fuente.

El panel utiliza la tipografía y la paleta de QGIS. El aviso de datum aparece al seleccionar una fuente marcada con posibles capas históricas en PSAD56; la ausencia del aviso no certifica el CRS de las capas.

[Documentaci?n y empaquetado de versiones](docs/README.md)
