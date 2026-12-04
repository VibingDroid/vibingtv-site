# Política de Privacidad — VibingTV

**Última actualización:** Diciembre 2026  
**Desarrollador:** VibingDroid  
**Contacto:** vibingdroid@gmail.com

## 1. Principio general: sin servidores propios
VibingTV es un reproductor multimedia local para Android y Android TV. **No operamos servidores propios** para recopilar, almacenar ni vender tus listas de reproducción, historial de visionado ni datos personales.

## 2. Datos almacenados localmente en tu dispositivo
- Listas de reproducción (URLs M3U/XMLTV o credenciales Xtream introducidas por el usuario).
- Categorías, favoritos, progreso de reproducción y preferencias (reproductor, User-Agent, Control Parental con PIN almacenado únicamente como hash SHA-256).
- Todos estos datos permanecen en el almacenamiento privado de tu dispositivo y están excluidos del backup automático en claro de Android.

## 3. Sincronización opcional con Google Drive
Si decides activar voluntariamente la sincronización entre dispositivos:
- La app solicita el permiso no sensible `drive.file`, que únicamente permite acceder al archivo de configuración creado por la propia app en la carpeta `VibingStream` de **tu propio Google Drive**.
- Las contraseñas de proveedores y claves API se cifran con **AES-256-GCM** antes de guardarse en tu Drive.
- Puedes desconectar tu cuenta en cualquier momento desde **Ajustes > Cuenta Google** y eliminar la carpeta `VibingStream` directamente desde Google Drive.

## 4. Metadatos opcionales (TMDB)
Si decides configurar tu propia clave API de The Movie Database (TMDB), la app realiza consultas directas desde tu dispositivo a la API de TMDB para mostrar sinopsis, reparto y carátulas. Este producto utiliza la API de TMDB pero no está respaldado ni certificado por TMDB.

## 5. Compras integradas (Google Play Billing)
Las suscripciones y compras vitalicias de **VibingTV Pro** son procesadas íntegramente por Google Play. VibingTV nunca tiene acceso a tus datos bancarios ni de tarjeta.

## 6. Publicidad y seguimiento
VibingTV **no contiene anuncios** ni SDKs de rastreo publicitario de terceros.

## 7. Aviso legal sobre contenido
VibingTV no proporciona ni aloja ningún contenido audiovisual. El usuario es responsable exclusivo de las fuentes multimedia que configure.
