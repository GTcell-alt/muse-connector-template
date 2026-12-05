# PLACEHOLDER — Nombre del servicio

> Plantilla genérica. Sustituye cada `PLACEHOLDER` por los datos reales del
> proveedor antes de usarla. No hay ninguna clave, token ni dato de ninguna
> cuenta real en este archivo.

- `custom.PLACEHOLDER` conecta Muse con PLACEHOLDER — Nombre del servicio a
  través de su API REST. Se autentica con la credencial `api_key` registrada
  y llama solo a `PLACEHOLDER — host de la API, por ejemplo api.ejemplo.com`.

- Los helpers viven en `~/workspace/custom-connectors/custom.PLACEHOLDER/bin/`.
  `template.py` hace una lectura inofensiva y una llamada de escritura.

## Connect

- La conexión se registra con `credentials.request_api_access` y estos
  datos. Reutilízalos para reconectar:

```json
{
  "provider": "PLACEHOLDER — slug del proveedor en minúsculas",
  "auth_scheme": "api_key",
  "placement": "PLACEHOLDER — dónde lee la clave el proveedor: bearer_header, custom_header:Nombre-Del-Header, query_param:nombre o url_path_segment",
  "api_hosts": ["PLACEHOLDER — host de la API, por ejemplo api.ejemplo.com"]
}
```

- Antes del primer cambio en una conversación, comprueba el acceso con una
  lectura inofensiva:

```text
python3 ~/workspace/custom-connectors/custom.PLACEHOLDER/bin/template.py list
```

- Anota aquí el resultado de la primera prueba real (fecha, comando y
  respuesta), para que la próxima persona no tenga que adivinar si funciona.

## Credentials

- La conexión registrada guarda la credencial. Los helpers importan
  `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, que
  devuelve un sustituto `hsurr:` y lo coloca donde el proveedor lee la clave.
  Muse cambia ese sustituto por la credencial real solo en una petición
  aprobada a un host registrado.

- Nunca pongas una clave, token, contraseña o cookie en este documento, en
  un helper, en un argumento de un comando, en una variable de entorno ni en
  un registro. Nunca pidas al usuario que pegue una clave en el chat. La
  clave se escribe solo en el formulario seguro que devuelve
  `credentials.request_api_access`.

- Mantén los redireccionamientos desactivados en las peticiones autenticadas.

- Con un 401 o 403, revisa primero la petición. Confirma que el helper
  adjuntó la credencial, que el host está registrado y que la colocación y
  los permisos coinciden con lo que pide el proveedor.

- Solo cuando una petición que llevaba la credencial siga siendo rechazada,
  llama a `credentials.request_api_access` con los datos de arriba y
  `"reconnect": true`.

## Harmless read — `list`

- Hace una lectura GET que no cambia nada. Es la prueba para comprobar que
  la conexión funciona antes de hacer cualquier cambio.

```text
python3 ~/workspace/custom-connectors/custom.PLACEHOLDER/bin/template.py list
```

- PLACEHOLDER — Describe aquí qué devuelve esa lectura (por ejemplo, la
  lista de recursos de la cuenta) y si consume créditos o no.

## Write — `call`

- Envía una llamada POST con un cuerpo JSON. Es una escritura: puede crear
  o cambiar algo en la cuenta, así que úsala solo cuando el usuario lo haya
  pedido.

```text
python3 ~/workspace/custom-connectors/custom.PLACEHOLDER/bin/template.py call --payload '{"PLACEHOLDER": "valor"}'
```

- PLACEHOLDER — Describe aquí qué hace esta llamada (qué recurso crea o
  cambia) y qué necesita el cuerpo JSON.

## Recover from errors

- HTTP 401 Unauthorized significa que el proveedor rechazó la clave.
  Revisa primero el valor de la clave y luego su colocación. Crea una clave
  nueva, vuelve a escribirla con reconnect y prueba con `list` antes de
  cualquier otra llamada.

- HTTP 403 Forbidden suele significar que la clave es válida pero no tiene
  permiso para esa operación. Revisa los permisos o alcances concedidos.

- Después de un cambio fallido o con tiempo agotado, comprueba el estado
  actual con una lectura antes de intentarlo de nuevo, porque la primera
  petición puede haberse completado.

## Limits

- PLACEHOLDER — Anota aquí los límites del proveedor: si tiene nivel gratis
  o no, cuánto cuesta cada llamada, si hay cuota diaria, si los créditos
  caducan, y cualquier otra cosa que decida si una llamada funciona o no.

- Una llamada de escritura necesita saldo o permiso suficiente. La lectura
  `list` PLACEHOLDER — indica si consume créditos o no.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
