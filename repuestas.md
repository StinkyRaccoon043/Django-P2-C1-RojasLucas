## Pregunta 1 Explique el recorrido de una solicitud desde /resumen-zonas/ hasta la respuesta HTML. Mencione la URL, la View, el contexto y el Template. 

url.py la ruta /resumen-zonas/ se relaciona con views.
Posteriormente en views se ejecutan los json de zona y dispositivos en services.py a través de las funciones cargar_dispositivos() y  cargar_zonas() para llamar los datos.
Luego en views dentro de la función resumen_zonas se construye el contexto para enseñar la información del limite de los kwh limite, el consumo total y los dispositivos por zona.
Finalmente, con un return render se envía el contexto al html para mostrar la información.

## Pregunta 2 Indique el archivo y la parte de su código donde cuenta dispositivos y suma consumo_kwh por zona. Explique brevemente cómo funciona.

La lógica se encuentra en la View resumen_zonas, dentro de views.py.
El conteo de dispositivos por zona se realiza filtrando los dispositivos en los cuales zona_id coincide con el id de la zona

## Pregunta 3 Indique la condición utilizada para definir el estado de una zona y explique qué ocurre cuando una zona no tiene dispositivos.

Se usa un if y un else en el que si consumo_total es mayor a limite_khw se envía la alerta de limite superado, y cuando no hay dispositivos se muestra el mensaje de dentro del limite 
