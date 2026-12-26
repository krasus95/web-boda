# Web de la boda de Alberto y María

23 de octubre de 2027, Granada.

| Qué | Dónde |
| --- | --- |
| Web para los invitados | `https://krasus95.github.io/web-boda/` |
| Formulario directo | la misma dirección con `#confirmar` al final |
| Panel privado | la misma dirección con `admin.html` al final (pide contraseña) |

## Cómo funciona

- La web es estática (HTML, CSS y JavaScript, sin compilar) y se publica con GitHub Pages.
- Las respuestas se guardan en una hoja de cálculo de Google privada, a través de `backend/Code.gs`.
- **Mientras `api` esté vacío en `js/config.js`, el formulario está en pruebas y no guarda nada.** El panel enseña datos de ejemplo.
- Una misma persona no puede constar en dos respuestas, ni como titular ni como acompañante: se compara el nombre sin tildes ni mayúsculas. Quien ya respondió puede corregir su respuesta desde el mismo dispositivo.
- La contraseña del panel nunca se guarda en este repositorio.

## Conectar las respuestas (una sola vez, unos 10 minutos)

1. Crea una hoja en <https://sheets.new> y ponle nombre.
2. Menú **Extensiones > Apps Script**. Borra lo que haya, pega todo `backend/Code.gs` y guarda.
3. Arriba, elige la función `configurar` y pulsa **Ejecutar**. Acepta los permisos (Google avisa de que la aplicación no está verificada: es tu propio código). La contraseña del panel aparece en el **Registro de ejecución**: guárdala.
4. **Implementar > Nueva implementación > Aplicación web**. Ejecutar como: **Yo**. Quién tiene acceso: **Cualquier usuario**.
5. Copia la dirección que termina en `/exec` y pégala en `api`, dentro de `js/config.js`.
6. Envía una respuesta de prueba, compruébala en el panel y elimínala.

Para cambiar la contraseña: en Apps Script, **Configuración del proyecto > Propiedades del script > `CLAVE_ADMIN`**.
Si cambias `Code.gs`: **Implementar > Gestionar implementaciones > Editar > Nueva versión** (así la dirección no cambia).

## Publicar

En GitHub: **Settings > Pages > Deploy from a branch > `main` / root**. Con una cuenta gratuita, el repositorio tiene que ser público.

## Cambiar datos

- Teléfonos, cuenta bancaria y fecha límite: `js/config.js`.
- Textos: `index.html`. Fotos: carpeta `img/`.
- Ilustraciones: se generan con `python3 tools/arte.py`.

Después de la boda, borra la hoja de cálculo: contiene alergias y teléfonos de los invitados.
