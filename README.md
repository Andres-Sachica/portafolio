# Portafolio · Andrés Ramírez

**🌐 En vivo: [imagenes.loan](https://imagenes.loan)**

Mi portafolio como desarrollador backend: quién soy, mis proyectos con casos de estudio (arquitectura, decisiones técnicas y capturas reales) y mi hoja de vida en PDF.

## Cómo está hecho

- **HTML, CSS y JavaScript puros**, sin frameworks ni dependencias.
- Barra de navegación flotante que marca la sección activa (`IntersectionObserver`).
- Tema claro / oscuro guardado en el navegador.
- Casos de estudio en ventanas nativas `<dialog>` y paleta de comandos con **⌘K**.
- Respeta `prefers-reduced-motion`.
- Desplegado en **Cloudflare** (archivos estáticos) con dominio propio y HTTPS.

## Estructura

| Ruta | Qué es |
|---|---|
| `index.html` | La página completa |
| `img/` | Capturas de los proyectos |
| `cv-andres-ramirez.pdf` | Hoja de vida |
| `herramientas/cv.html` | Fuente del CV (se imprime a PDF con Chrome) |
| `publicar/` | Copia exacta de lo que se sube a Cloudflare |
| `propuesta/`, `propuesta2/` | Versiones anteriores del diseño |

## Contacto

[LinkedIn](https://www.linkedin.com/in/andres-ramirez-662350345) · [woncraf@gmail.com](mailto:woncraf@gmail.com)
