<h1 align="center">GarlicTransfer iOS</h1>

<p align="center">
  <strong>Gestión de partidas guardadas de PS5 para iPhone y iPad.</strong><br>
  Descarga, organiza, descifra, cifra, reasigna y transfiere tus partidas guardadas.
</p>

> [!IMPORTANT]
> **Este repositorio está archivado.**
>
> Hola a todos: dejo el mantenimiento de la versión de GarlicTransfer para iOS y archivo el repositorio. Le hice jailbreak a mi propia PS5, así que este proyecto ya no me despierta interés. Seguiré por aquí, pero ya no crearé ni publicaré más versiones de la app para iOS.
>
> El IPA final verificado es la versión **0.4.30, build 587**, de la [ejecución #64 de Actions](https://github.com/jxzvyy/GarlicTransfer-iOS/actions/runs/51930207036). Puedes descargarlo desde la [versión preliminar final](https://github.com/jxzvyy/GarlicTransfer-iOS/releases/tag/v0.4.30-beta.1). El archivo tiene firma ad hoc, así que vuelve a firmarlo antes de instalarlo.
>
> Dejé [.github/MAINTAINER_GUIDE.md](https://github.com/jxzvyy/GarlicTransfer-iOS/blob/developer/.github/MAINTAINER_GUIDE.md) en la rama `developer` para que cualquiera pueda continuar el proyecto. Gracias por toda la ayuda y paciencia. Con gusto responderé preguntas cuando esté por aquí, pero ya no mantendré la versión para iOS.

<p align="center">
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/github/v/release/jxzvyy/GarlicTransfer-ios?style=flat" alt="Release"></a>
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/github/downloads/jxzvyy/GarlicTransfer-ios/total?style=flat&amp;color=brightgreen" alt="Downloads"></a>
  <img src="https://img.shields.io/badge/iOS%20%2F%20iPadOS-17%2B-3478F6?style=flat" alt="iOS and iPadOS 17+">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/jxzvyy/GarlicTransfer-ios?style=flat&amp;color=blueviolet" alt="License"></a>
</p>

<p align="center">
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/badge/Download-IPA-24292f?style=for-the-badge" alt="Download IPA from Releases"></a>
  <a href="https://garlicsaves.com"><img src="https://img.shields.io/badge/GarlicSaves-Website-475569?style=for-the-badge" alt="GarlicSaves"></a>
</p>

<p align="center">
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=feather"><img src="https://img.shields.io/badge/Feather-Add%20Source-3478F6?style=flat-square" alt="Add source to Feather"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=sidestore"><img src="https://img.shields.io/badge/SideStore-Add%20Source-6854D9?style=flat-square" alt="Add source to SideStore"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=altstore"><img src="https://img.shields.io/badge/AltStore%20Classic-Add%20Source-198754?style=flat-square" alt="Add source to AltStore Classic"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=livecontainer"><img src="https://img.shields.io/badge/LiveContainer-Add%20Source-475569?style=flat-square" alt="Add source to LiveContainer"></a>
</p>

<p align="center">
  <a href="https://ko-fi.com/G3D32BVGRW"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support jxzvyy on Ko-fi"></a>
</p>

<p align="center">
  <a href="#installation">Instalación</a> · <a href="#features">Funciones</a> · <a href="#getting-started">Primeros pasos</a> · <a href="#credits">Créditos</a>
  <br>
  <sub><a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.pt-BR.md">Português (Brasil)</a> · <a href="README.zh-CN.md">简体中文</a></sub>
</p>

<a id="features"></a>
## Funciones

| Función | Descripción |
| --- | --- |
| **Transferencias PS5** | Detecta y vincula tu PS5, descarga partidas originales y sube partidas compatibles. |
| **Procesamiento** | Descifra, cifra y reasigna partidas mediante servicios autorizados. |
| **Biblioteca** | Organiza partidas, importa y exporta archivos ZIP, edita partidas descifradas en Archivos y conserva las copias originales. |
| **Cuentas PSN** | Detecta perfiles, guarda identificadores de cuenta y selecciona la cuenta de destino. |
| **ReRegion** | Prepara partidas para diferentes identificadores de título PPSA. |
| **Trabajador JB local (experimental)** | Utiliza una PS5 compatible con jailbreak para procesar partidas o conseguir claves de transferencia. |
| **Personalización** | Skins, fuentes, apariencia y modo de privacidad. |
| **Actualizaciones y actividad** | Comprueba actualizaciones, administra la cola y consulta registros y diagnósticos. |

<a id="installation"></a>
## Instalación

> [!WARNING]
> **Requisitos de firmware y red de PS5**
>
> La transferencia de datos de PS5 funciona con los firmwares **14.40** y **14.42**, incluso con el bloqueo DNS de actualizaciones de PlayStation activado.
>
> Si utilizas bloqueo DNS:
>
> - **Permite:** `fus01.ps5.update.playstation.net`
> - **Mantén bloqueado:** `dXX01.ps5.update.playstation.net` (URL de descarga del firmware)
>
> No actualices otra consola con jailbreak utilizada como trabajador solo para cumplir estos requisitos.

### Requisitos

- iPhone o iPad con iOS o iPadOS 17 o posterior.
- Una PS5 compatible en la misma red local, mediante Wi-Fi o Ethernet.
- Una cuenta GarlicSaves con la autorización necesaria para los servicios remotos.
- Una aplicación de firma de confianza, como [SideStore](https://sidestore.io/), [AltStore Classic](https://faq.altstore.io/altstore-classic/your-altstore) o [Sideloadly](https://sideloadly.io/).

La consola de transferencia no necesita jailbreak. El trabajador local experimental requiere una PS5 compatible con jailbreak.

### Instalación manual

1. Descarga el IPA desde [Releases](https://github.com/jxzvyy/GarlicTransfer-ios/releases).
2. Fírmalo e instálalo con el método de firma que prefieras.
3. Abre GarlicTransfer y permite el acceso a la red local.

El IPA necesita una firma válida para tu dispositivo. Al actualizar, conserva los datos de la aplicación para no perder partidas ni ajustes.

### Fuentes para instalación alternativa

Usa los botones de la parte superior para añadir la fuente mediante [AltDirect](https://github.com/StikDebug/altdirect), o copia esta dirección en una aplicación compatible:

```text
https://github.com/jxzvyy/GarlicTransfer-ios/releases/latest/download/sideload-source.json
```

La fuente contiene versiones estables publicadas. La compatibilidad con ESign, KSign, Scarlet, LiveContainer y otras aplicaciones puede variar.

**AltStore PAL:** No es compatible. Esta fuente es para AltStore Classic y otras aplicaciones de firma compatibles.

<a id="getting-started"></a>
## Primeros pasos

### 1. Conectar y autorizar

Busca tu PS5 o introduce su dirección IP manualmente. Sigue las instrucciones de vinculación de la consola.

Abre **Settings → Oracle** y autoriza GarlicSaves con tu cuenta y el código de aprobación mostrado.

El procesamiento local y el Oracle de transferencia se configuran por separado.

### 2. Descargar partidas

Abre **Download Saves**, selecciona las partidas que deseas respaldar y sigue las instrucciones de PS5. Termina la sesión al completar la descarga.

Las partidas originales se guardan en la biblioteca y pueden abrirse desde Archivos. También puedes guardar perfiles PSN sin descargar partidas.

### 3. Procesar partidas

En **Saves**, elige una operación:

- **Decrypt:** Descifra una partida cifrada para editarla.
- **Encrypt:** Cifra una partida descifrada para una cuenta PSN de destino.
- **Resign:** Reasigna una partida cifrada compatible a otra cuenta.

> [!TIP]
> **No** necesitas reasignar una partida después de cifrarla con tu ID de cuenta PSN.

Importa archivos compatibles o selecciona partidas existentes, elige la cuenta PSN de destino cuando corresponda y comienza la cola desde **Activity**. Puedes editar las partidas descifradas desde Archivos.

Los trabajos compatibles de GarlicSaves se agrupan automáticamente, con un máximo de 20 partidas por lote. Los trabajos del trabajador local se procesan individualmente.

| Límites de procesamiento | Máximo |
| --- | --- |
| Entrada de procesamiento remoto | 1 GiB |
| Entrada del trabajador JB local | 80 MiB |

Las entradas remotas mayores de 80 MiB utilizan subidas por partes. Los servidores pueden aplicar límites inferiores.

#### Cola remota

La disponibilidad del procesamiento de GarlicSaves depende de la capacidad del servidor y del acceso de tu cuenta.

Administra los trabajos y reanuda las colas interrumpidas desde **Activity**. Los trabajos aceptados y las partidas locales se conservan para recuperarlos.

### 4. Subir partidas

Consulta los [requisitos de firmware y red](#installation) antes de transferir.

Abre **Upload Saves** y selecciona partidas cifradas o reasignadas compatibles con la cuenta de destino, o copias originales aptas de la misma sesión de descarga.

También puedes importar imágenes PS5 cifradas o archivos ZIP cifrados directamente (hasta 80 MiB por imagen). La importación directa conserva los datos cifrados, pero no comprueba la cuenta ni el título ni reasigna las partidas. Confirma la propiedad y la compatibilidad antes de subirlas.

Comprueba el título y la cuenta de destino y sigue las instrucciones de PS5 en **Settings → System → System Software → Data Transfer**. Mantén GarlicTransfer abierto hasta terminar.

> **Importante:** Las subidas pueden sobrescribir o eliminar partidas de la consola. Conserva copias de seguridad y verifica el resultado dentro del juego antes de borrar originales.

## ReRegion

Selecciona una partida descifrada, un identificador PPSA de destino y la cuenta de destino. La aplicación crea un espacio de trabajo separado, pone el cifrado en cola y conserva el original.

El método predeterminado cambia los metadatos regionales y mantiene la keystone original. Puedes proporcionar una muestra o keystone de destino cuando sea necesario.

La compatibilidad de ReRegion depende del juego y no garantiza la conversión de todos los títulos.

## Funciones experimentales

<details>
<summary><strong>Configuración y compatibilidad del trabajador JB local</strong></summary>

El [trabajador de servidor GarlicSaves](https://github.com/earthonion/garlic-worker) (`garlic-worker-ps5.elf`) no es el asistente local. GarlicTransfer iOS incluye el [asistente local GarlicTransfer](https://github.com/earthonion/GarlicTransfer/tree/dad7aa1d01efaa408ffa85910e44985a1c5a0b11/poc/local_worker) (`garlic-local-worker.elf`). Cargar solo el trabajador de servidor no permite detectar el backend local. El trabajador voluntario oficial permanece sin cambios.

1. Inicia un cargador ELF en tu PS5 compatible con jailbreak.
2. Abre **Configure JB Worker**, busca la consola o introduce su IP y firmware, y selecciona **Connect directly by IP**.
3. Activa el despliegue automático y selecciona **Start local helper**. La aplicación despliega el asistente incluido si se rechaza la conexión al trabajador.
4. Ejecuta de nuevo los diagnósticos JB. TCP 9023 verifica el protocolo del trabajador y TCP 9022 y 9024 comprueban el Oracle y el apagado.

Si TCP 9021 (o el puerto del cargador configurado) responde pero TCP 9023 no se verifica, el cargador está accesible, pero no se ha comprobado el asistente correcto. Los diagnósticos no envían ejecutables. Exporta el informe de diagnóstico con el resultado de inicio si el asistente no responde.

**Local save processing** controla descifrar, cifrar y reasignar. **Local transfer Oracle** controla la vinculación y la derivación de claves de sesión para descargar y subir. Al desactivar el Oracle local, las claves de transferencia proceden de GarlicSaves autorizado sin desactivar el procesamiento local.

En firmware 5.50 están verificados el descifrado y la reasignación local, además de subir a una PS5 con firmware oficial usando claves GarlicSaves. La derivación local de claves y el cifrado CoW no están verificados. No existe un cambio automático al servicio remoto.

</details>

## Compatibilidad y privacidad

- No todos los modelos, firmwares y juegos están verificados. Las funciones experimentales tienen compatibilidad limitada.
- Mantén la aplicación abierta durante la transferencia. iOS limita la ejecución en segundo plano.
- **Privacy Mode** oculta información sensible compatible en la interfaz y los informes, pero no cifra las partidas ni protege todas las pantallas externas.
- Eliminar una partida local no elimina la copia de PS5, los archivos exportados ni cancela trabajos remotos.
- Los registros de Activity se conservan tres horas de forma predeterminada, con la opción **Keep Forever**. Las partidas, el historial de subidas y la recuperación de colas se administran por separado.

[Política de privacidad](PRIVACY.md) · [Condiciones de uso](TERMS.md) · [Seguridad](SECURITY.md) · [Avisos de terceros](THIRD_PARTY_NOTICES.md)

## Soporte

Informa de errores mediante [GitHub Issues](https://github.com/jxzvyy/GarlicTransfer-ios/issues). Incluye versión de la aplicación, sistema del dispositivo, firmware de PS5, operación y registros pertinentes sin datos privados.

No compartas credenciales, IDs de cuenta o consola ni direcciones IP. Informa de vulnerabilidades de forma privada mediante [SECURITY.md](SECURITY.md).

<a id="credits"></a>
## Créditos

- [GarlicSaves](https://garlicsaves.com) — Servicio y API de procesamiento de partidas.
- [GarlicTransfer](https://github.com/earthonion/GarlicTransfer) — Proyecto original de earthonion y colaboradores.
- [GarlicTransfer iOS](https://github.com/jxzvyy/GarlicTransfer-ios) — Versión para iOS y iPadOS de jxzvyy.
- [GarlicTransfer Enhanced](https://github.com/Rival99900/GarlicTransferEnhanced) — Inspiración adicional para el proyecto y su distribución.
- [ReRegion Web](https://github.com/m2k7m/re-region-web) — Inspiración para el flujo de ReRegion.
- [PlayStation-Titles](https://github.com/andshrew/PlayStation-Titles) — Metadatos de títulos PS5.

## Licencia

GarlicTransfer iOS se distribuye bajo [GPL-3.0](LICENSE). Los componentes incluidos conservan sus propias licencias y avisos. Consulta [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Las carátulas, ilustraciones, logotipos y marcas pertenecen a sus propietarios. GarlicTransfer iOS es un proyecto comunitario no oficial y no está afiliado a Sony Interactive Entertainment.

<details>
<summary><strong>Compilar desde el código fuente</strong></summary>

El proyecto utiliza SwiftUI y un paquete Swift para la lógica compartida de protocolos, archivos, cuentas y colas.

| Ruta | Función |
| --- | --- |
| `App/` | Aplicación iOS, transporte nativo y vistas SwiftUI |
| `Sources/GarlicCore/` | Biblioteca Swift de protocolos y procesamiento |
| `Tests/GarlicCoreTests/` | Pruebas automatizadas |
| `Scripts/` | Generación de recursos |
| `project.yml` | Proyecto XcodeGen |
| `.github/` | Plantillas de incidencias y metadatos de contribución |

En macOS con Xcode y XcodeGen compatibles:

```sh
swift test
brew install xcodegen
swift Scripts/GenerateAppIcon.swift
xcodegen generate
xcodebuild -project GarlicTransferIOS.xcodeproj -scheme GarlicTransferIOS \
  -configuration Release -sdk iphoneos -destination 'generic/platform=iOS' \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO ARCHS=arm64 build
```

Los scripts de compilación incorporan el asistente local GPL y verifican su SHA-256. Se incluyen licencias y avisos. El comando anterior compila sin firmar.

La integración inicial coloca iOS junto a las versiones de escritorio y Android. Los cambios independientes necesitan una revisión antes de considerarse sincronizados con el proyecto original.

</details>
