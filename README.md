# Plantilla de conector abierto

Esta carpeta es una plantilla para conectar **otro servicio con API** a Muse,
de la misma forma que se conectó Claude. No es un conector que funcione por
sí solo: hay que copiarla, ponerle los datos del servicio nuevo y registrar
la clave.

## Qué hay dentro

- `connector.yaml`: la descripción del conector (nombre, qué hace).
- `CONNECTOR.md`: el documento con las instrucciones de uso, los comandos y
  cómo recuperarse de errores.
- `bin/template.py`: el programa que habla con la API del servicio.

## Cómo usarla, paso a paso

1. **Copia la carpeta** con un nombre nuevo, por ejemplo:
   `custom-connectors/custom.mi-servicio/`
2. **Rellena los PLACEHOLDER** en los tres archivos: el nombre del
   proveedor, el host de la API (por ejemplo `api.ejemplo.com`), dónde lee
   la clave el proveedor y las rutas de la API para leer y para escribir.
   Borra los comentarios de la plantilla cuando termines.
3. **Registra la clave con el formulario seguro.** La clave de la API se
   crea en la página del proveedor y se escribe solo en el formulario
   seguro que da `credentials.request_api_access`. **Nunca pegues la clave
   en el chat, ni la guardes en un archivo.**
4. **Prueba con la lectura inofensiva**, que no cambia nada:
   `python3 bin/template.py list`
   Si responde con los datos del servicio, la conexión funciona. Si da 401,
   la clave no fue aceptada; si da 403, la clave no tiene permiso para eso.
5. **Usa la escritura solo cuando te la pidan**:
   `python3 bin/template.py call --payload '{"clave": "valor"}'`

## Lo que esta plantilla NO hace

- **No guarda claves en archivos.** La clave vive solo en el formulario
  seguro; el programa usa un sustituto temporal que Muse cambia por la
  clave real al hacer la petición.
- **No se salta aprobaciones.** Cada petición va solo a los hosts
  registrados y con los permisos que se le dieron.
- **No funciona sin rellenarla.** Con los PLACEHOLDER puestos, no llama a
  ningún servicio real.

## Si algo falla

- Error 401: la clave es incorrecta o está revocada. Crea una nueva en el
  proveedor y vuelve a registrarla.
- Error 403: la clave es válida, pero no tiene permiso para esa operación.
- Después de un fallo, revisa el estado con `list` antes de reintentar,
  porque la primera petición pudo haberse completado.

## Licencia

MIT — ver el archivo `LICENSE`.
