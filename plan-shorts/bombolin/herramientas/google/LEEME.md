# Impresiones y clics de YouTube, solos y gratis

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
