<p align="center"><strong>English</strong> · <a href="README.es.md">Español</a></p>

<div align="center">
  <img src="logo_solo.png" alt="PeruSpatial Hub" width="112">

# PeruSpatial Hub

**Find official Peruvian geospatial services and load them directly in QGIS.**

Search a bundled offline catalogue, explore public ArcGIS REST and WMS
directories, and load native raster or vector services without copying viewer URLs.

MapServer services can be added as complete rendered raster maps, preserving the
server's styling, or expanded to load individual vector sublayers. Right-click a
MapServer sublayer to choose **Añadir como mapa ráster**. Rendered maps are distinct
from original pixel datasets published through an image service.

[![Source 1.4.1](https://img.shields.io/badge/source-1.4.1-2563eb)](metadata.txt)
[![Release](https://img.shields.io/github/v/release/jordan-zav/Peruspatial-Hub?color=7c3aed)](https://github.com/jordan-zav/Peruspatial-Hub/releases/latest)
[![QGIS 3.34–3.x · 4.4–4.x](https://img.shields.io/badge/QGIS-3.34%2B%20%7C%204.4%2B-589632?logo=qgis&logoColor=white)](https://qgis.org/)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-0f766e)](LICENSE)

</div>

The 1.4.0 GitHub release was reissued with a hardened streaming WMS XML reader
after the QGIS portal blocked the original archive. See the
[XML security correction](docs/SECURITY_XML_20261028.md).
The blocked QGIS portal version requires a new version number for another upload;
updating GitHub assets does not clear that portal status.

## Install and start

1. Download the ZIP from the [latest release](https://github.com/jordan-zav/Peruspatial-Hub/releases/latest).
2. Open Plugins → Manage and Install Plugins → Install from ZIP.
3. Enable PeruSpatial Hub and open Plugins → PeruSpatial Hub, or use its toolbar icon.
4. Search a keyword or choose a category.
5. Expand a service and double-click a layer, or use Add to map.
6. Review institutional attribution and the layer's datum/CRS before analysis.

Version **1.4.1** supports QGIS 3.34 or later in the 3.x series (Qt5) and QGIS 4.4
or later in the 4.x series (Qt6). It retains the audited catalogue, separate data
type and source columns, rendered raster maps and fixes for browsing, favourites and keyboard
activation. See the [user workflow and stress audit](docs/USER_STRESS_AUDIT_20261028.md).

## Fast local search

The bundled inventory contains over 12,000 official services and layers. Typing
filters this local file with a short debounce and at most 200 visible results.
**Search does not send HTTP requests.** Live requests occur only when you
explicitly expand a server/service or add a layer.

Unavailable or authentication-protected servers do not block local search.
The inventory can be regenerated outside QGIS:

~~~powershell
python scripts/build_catalog.py
~~~

## Main features

| Feature | What you can do |
| --- | --- |
| Unified catalogue | Browse official directories by institution and topic |
| Local search | Search keywords such as sismos, concesiones or cuencas |
| Native layers | Add REST or WMS sublayers through the corresponding QGIS provider |
| Browser integration | Register one or all connections in the native QGIS Browser |
| Datum reminders | Review sources marked as possibly containing PSAD56 layers |
| Sources | Read availability notes recorded in the catalogue |
| Tools | Copy URLs, open browser pages, verify servers and configure private access |

The project covers geology, geography, remote sensing, environment,
hydrocarbons, hydrogeology, archaeology and territorial management. It does not
change the ownership or terms of the services it accesses.

## Institutions and recorded availability

The service audit was repeated on **28 October 2026**. External services can
change or become unavailable at any time. The inventory records each source's
check time and retains older entries with an explicit stale flag when a branch fails.

| Institution | Directory / recorded contents |
| --- | --- |
| INGEMMET / GEOCATMIN | Two ArcGIS REST directories with mining cadastre, geology and geochemistry |
| IGN / IDEP | National mapping and institutional ArcGIS directories |
| ANA through IDEP | Wetlands, springs, glaciers, stations and hydrographic units |
| IGP | REST, general WMS, direct recent NDVI condition/anomaly services and other public layers |
| MINAM | Environmental and zoning services in Geoservidor MINAM |
| SERNANP | Protected-area management, monitoring and mapping |
| SERFOR | GeoSERFOR forest services, imagery and geoprocessing |
| Ministry of Culture | Official SIGDA directory |
| OSINERGMIN | Electricity, gas, hydrocarbons, mining and mapping |
| OEFA | PIFA monitoring, inspections, environmental emergencies and interoperable data |
| ANA / SNIRH | Direct national water-resources directory, in addition to the IDEP mirror |
| CENEPRED / SIGRID | Public risk and disaster service directory |
| MTC / Provías Nacional | Road-network and infrastructure services |
| MIDAGRI | Public rural-cadastre interoperability services |
| SENAMHI | Seven thematic WMS endpoints: climate classification/sectors, precipitation, precipitation change, life zones, erosion and fires |
| SENACE | Public interoperability and GeoSENACE environmental-certification/influence-area directories |

IGP includes services used by Zonifica Perú, isotope stations, seismic/volcanic
monitoring and base maps. REST and WMS layers can be explored directly.

### Sources not currently integrated

- INEI and the general SENAMHI catalogue: the tested endpoints timed out.
  The seven direct SENAMHI thematic endpoints did respond and are integrated.
  A timeout does not establish permanent unavailability.
- COFOPRI: the historical domain had an incomplete certificate chain and its
  REST endpoint returned 404. The plugin does not disable TLS verification.
- SUNARP: Visor BGR requires DNI, issue date and captcha. No anonymous REST
  directory was verified for responsible registration.

The Sources information keeps these notes visible. The plugin does not bundle
credentials, bypass captchas or turn off certificate validation.

See [audit and maintenance](docs/AUDIT_20261028.md) for the verification scope,
corrections and the distinction between a reachable directory and loadable layers.

## Manual installation

Copy the complete peruspatial_hub folder into python/plugins in your active
QGIS profile. Typical profile plugin directories are:

| System | Location |
| --- | --- |
| Windows | %APPDATA%/QGIS/QGIS3/profiles/default/python/plugins |
| Linux | ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins |
| macOS | ~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins |

Restart QGIS, enable the installed plugin and open its toolbar or Plugins menu
entry. Use your actual profile directory if it is not named default.

## Datum and spatial accuracy

Do not assume that historical layers are WGS84. Legacy Peruvian maps may use
PSAD56; merely assigning WGS84 can misplace the data, with shifts of up to
200 metres noted in the original guidance. Inspect source metadata and use an
appropriate documented datum transformation instead of relabelling coordinates.

Keep a consistent projected project CRS, typically UTM 17S, 18S or 19S according
to location. The PSAD56 reminder is a prompt to review the data, not a verified
transformation. Absence of the reminder does not certify a layer's CRS.

## Panel layout

Search and category controls sit above the catalogue. Details for the selected
service or layer appear below it. Add to map is the primary action; Register
connection saves the choice in the QGIS Browser. Tools groups URL copying,
browser opening, authentication, connection registration and server checks.
The panel follows the QGIS font and palette.

## Development and project status

~~~powershell
python -m pip install -r requirements-dev.txt
python -m pytest
python scripts/package_plugin.py
~~~

The packager creates a ZIP with the peruspatial_hub directory QGIS expects.
Pure URL-building functions can be tested without QGIS. Before a release,
also check the ZIP, plugin loading and a sample of real services in QGIS.
A responsive endpoint does not prove that all its sublayers, metadata or
access policies remain unchanged.

## Licensing and contact

[GNU GPL v3](LICENSE) applies to the software. Public-service data retain each
institution's authorship, attribution and access conditions.
Jordan Zavaleta — [GisGeo Dev](https://gisgeo.dev) ·
[jordanzav@gisgeo.dev](mailto:jordanzav@gisgeo.dev) ·
[Source and issues](https://github.com/jordan-zav/Peruspatial-Hub).

[Documentation and release packaging](docs/README.md)
