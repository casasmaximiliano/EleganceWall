# Impresiones y clics de YouTube, solos y gratis

## Vía simple, desde el celular (29/12, sin probar)
La documentación de YouTube Analytics ya lista las métricas `videoThumbnailImpressions` y `videoThumbnailImpressionsClickRate`. **Falta confirmar** que se puedan pedir por video en un canal común: se sabe al ejecutarlo. Solo lectura.
1. En Safari, entra a **script.google.com** con la cuenta **dueña del canal Bombolín** y toca **Nuevo proyecto** (si se ve mal: «Solicitar sitio web de escritorio»).
2. Borra lo que haya y pega todo `impresiones_simple.gs`.
3. En la columna izquierda, **Servicios → +**, elige **YouTube Analytics API** y **Agregar**.
4. Guarda, elige la función **empezar** y toca **Ejecutar**. Acepta el permiso (avisa «app no verificada»: es tu propio código).
5. Si dice LISTO, conecta **Google Drive** en claude.ai con esa misma cuenta: desde ahí leo la hoja «Datos YouTube Bombolín». Si da error, mandar la captura.
Riesgo: si el canal es una «cuenta de marca», puede leer otro canal o ninguno.

No usar una máquina virtual con la extensión de vidIQ: habría que iniciar sesión en Google en un equipo ajeno que se borra solo.

## Vía larga, con computadora (sin probar)
Sin probar todavía: falta hacerlo una vez con la cuenta del canal. Es solo lectura. Hace falta una computadora y unos 10 minutos.
Usa la cuenta de Google **dueña del canal Bombolín**.

1. Entra a console.cloud.google.com, elige el proyecto donde está la clave de YouTube (o crea uno), busca **YouTube Reporting API** y toca **Habilitar**. Anota el **número del proyecto** (está en el inicio).
2. En ese mismo sitio, busca **Pantalla de consentimiento** (Google Auth Platform): tipo «Externo», nombre «Datos Bombolín», tu correo, y **publícala** («En producción»). Es solo para ti; Google va a mostrar un aviso de «app no verificada», porque la hiciste tú.
3. Crea una hoja de cálculo nueva llamada **Datos YouTube Bombolín**. Menú **Extensiones → Apps Script**.
4. En **Configuración del proyecto**: marca «Mostrar el archivo de manifiesto appsscript.json» y, en «Proyecto de Google Cloud», pega el número del paso 1.
5. Pega `impresiones_youtube.gs` en el archivo de código y `appsscript.json` en el manifiesto. Guarda.
6. Elige la función **empezar**, toca **Ejecutar** y acepta el permiso.
7. Conecta **Google Drive** en claude.ai con la cuenta donde está la hoja. Desde ahí la leo.

Los primeros datos aparecen en 1 o 2 días, con hasta 30 días para atrás.
