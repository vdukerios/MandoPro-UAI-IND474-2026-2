# Experiencia de uso

## Qué alcanzamos a evaluar

**No hicimos pruebas de uso a fondo.** La experiencia se evaluó solo **a nivel de concepto**: nadie jugó con el mando terminado en una prueba, y no tenemos tiempos, errores ni fotos de agarre de personas usándolo.

Por eso esta carpeta **no trae** el perfil de 5 personas, ni la tabla de tiempos y errores, ni las fotos de agarre. Preferimos decirlo antes que entregar datos que no medimos.

## Lo que sí hicimos (evaluación de concepto)

1. **Definimos para quién es:** un jugador competitivo de PC (juegos de disparos y de pelea) que ya usa mando y busca precisión. Es el perfil de la propuesta del proyecto.
2. **Estudiamos mandos de referencia:** comparamos la silueta y las proporciones del nuestro con un mando comercial conocido y con dibujos de su patente (`estudio_de_concepto/01_estudio_referencias.md`).
3. **Usamos medidas de manos reales tomadas de estudios publicados** para definir el grosor de los mangos, el alcance del pulgar y el tamaño total (`estudio_de_concepto/02_criterios_de_diseno.md`).
4. **Comparamos varias versiones de la forma** y descartamos las que no cumplían esos criterios. Vista desde arriba, la silueta coincide en un 93 % con la de la referencia; las versiones siguientes solo cambiaron alturas y mangos (`estudio_de_concepto/forma_final_vs_referencia_planta.png`).
5. **Probamos que el mando funciona**, no que sea cómodo: cada botón, los sticks y el menú en pantalla, conectado al computador. Esto está en `../hardware/bringup/BRINGUP.md`.

## Lo que aprendimos y cambiamos durante el diseño

Estos cambios salieron de nuestra propia revisión del concepto y de manipular las piezas, no de una prueba con jugadores:

| Qué cambiamos | Antes | Después |
| :-- | :-- | :-- |
| Forma del mando | Una placa plana, incómoda de sostener | Cuerpo redondeado con mangos para la mano |
| Cómo se abre el menú | Con el botón Home, que también abría el menú de Windows | Con Select + Start juntos |
| Combinaciones de botones de fábrica | Al apretar Select + Start + una flecha, la cruceta cambiaba sola sin querer | Esas combinaciones se quitaron |
| Respuesta de los sticks | Se actualizaban unas 30 veces por segundo | Se puede subir a unas 80 veces por segundo |
| Encaje de los botones | Tamaño del agujero calculado, sin probar | Se imprimieron 5 tamaños para elegir el que encaja firme |

## Qué faltaría para validar la experiencia

Una prueba con unas 5 personas jugando, de unos 10 minutos cada una:
- tomar el mando y ver si llegan a todo sin acomodar la mano (con fotos);
- apretar botones dictados y cambiar un ajuste en el menú, midiendo cuánto tardan y cuántas veces se equivocan;
- jugar 5 minutos y decir qué tan cómodo les resultó.
