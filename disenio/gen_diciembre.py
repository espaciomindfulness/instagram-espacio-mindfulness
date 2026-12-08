#!/usr/bin/env python3
"""Diciembre de @espaciomindfulness: 11 publicaciones del 04/12 al 30/12.

Que dice la medicion de noviembre (rendimiento.md del 30/11/2026):

  - Lo unico que se guardo y se compartio fue el carrusel del balance (157 de
    alcance, 3 guardadas, 4 compartidos). Resuelve un problema concreto de la
    epoca y se le puede mandar a alguien.
  - Las piezas comerciales alcanzaron 75-140 con 0 guardadas.

Por eso el mes va cargado a lo primero: cinco carruseles sobre lo que le pasa
a la gente en diciembre (la lista imposible, el apuro, las ausencias, la mesa,
las vacaciones), cada uno cerrando con un motivo para guardarlo o mandarlo.
Las formaciones 2027 aparecen dos veces y nada mas.

Lo que NO se dice, a proposito:
  - Matricula bonificada: vencio el 30/11.
  - Horas certificadas: el Diplomado figuro con 250 y con 200 segun el dia.
  - Cupos que quedan: el dato de la landing es de principios de noviembre.
  - Fecha de la proxima cohorte de MBSR: no la tengo verificada.
  - Montos, como siempre.

Fechas de inicio verificadas en las landings: Instructorado 10/04/2027,
Diplomado 13/04/2027.
"""
from piezas import *


# ── 04/12 · la lista imposible ────────────────────────────────────────────
def p67_lista():
    return [
        ("post67_lista_1.png", cubierta(
            "Diciembre no entra", "en una agenda",
            "Cuatro cosas que podés sacar de la lista sin que pase nada.")),
        ("post67_lista_2.png", punto(
            None, "Lo que en realidad es de enero.",
            "Buena parte de lo que «tiene que estar antes de fin de año» no "
            "vence el 31. Vence cuando vos decidiste que vencía. Preguntate "
            "qué cambia si lo hacés el 10 de enero.", 1)),
        ("post67_lista_3.png", punto(
            None, "Ver a todo el mundo antes de las fiestas.",
            "El «tenemos que vernos antes de fin de año» junta en tres semanas "
            "los encuentros de tres meses. Con febrero también se llega, y "
            "con más ganas.", 2)),
        ("post67_lista_4.png", punto(
            None, "El regalo perfecto.",
            "Nadie se acuerda en marzo de lo que le regalaron. Sí de si "
            "estuviste o no estuviste cuando te sentaste a su lado.", 3)),
        ("post67_lista_5.png", punto(
            None, "Cerrar el año «bien».",
            "El año no necesita un cierre prolijo para terminar. Termina "
            "igual, con cosas resueltas y cosas abiertas, como terminaron "
            "todos los anteriores.", 4)),
        ("post67_lista_6.png", cierre_cta(
            "Sacar no es fallar",
            "Es elegir a qué le vas a poner la poca energía que queda. "
            "Mandáselo a quien esté corriendo detrás de una lista que no "
            "termina nunca.",
            "GUARDALO PARA ESTA SEMANA")),
    ]


# ── 06/12 · frase ─────────────────────────────────────────────────────────
def p68_frase_fecha():
    return texto_suelto(
        "PARA PENSAR",
        "El 31 es una fecha, no un examen.",
        "No hay que llegar con todo resuelto. El calendario cambia de número "
        "y vos seguís siendo la misma persona, con el mismo derecho a "
        "ir de a poco.",
        None, claro=True)


# ── 09/12 · una pausa de un minuto ────────────────────────────────────────
def p69_pausa():
    return [
        ("post69_pausa_1.png", cubierta(
            "Una pausa", "de un minuto",
            "Cuatro pasos para usar en medio del apuro, sin que nadie lo note.",
            claro=True)),
        ("post69_pausa_2.png", punto(
            "PASO 1", "Frená.",
            "Lo que estés haciendo, dejalo un momento. No hace falta cerrar "
            "los ojos ni irte a otro lado: alcanza con no hacer lo siguiente "
            "todavía.")),
        ("post69_pausa_3.png", punto(
            "PASO 2", "Respirá una vez, entera.",
            "Una sola respiración, sin cambiarla. Seguila desde que entra el "
            "aire hasta que termina de salir. Es más larga de lo que parece.")),
        ("post69_pausa_4.png", punto(
            "PASO 3", "Mirá qué hay.",
            "Cómo está el cuerpo, qué estás pensando, qué estás sintiendo. "
            "Sin arreglar nada. Solo ponerle nombre: «apuro», «bronca», "
            "«cansancio».")),
        ("post69_pausa_5.png", punto(
            "PASO 4", "Seguí.",
            "Volvé a lo que estabas haciendo, o no. La diferencia es que "
            "ahora lo elegís vos, en vez de que te arrastre el envión.")),
        ("post69_pausa_6.png", cierre_cta(
            "No te calma: te devuelve",
            "No es una técnica para relajarse. Es un minuto para darte cuenta "
            "de dónde estás antes de seguir. Se puede hacer en la fila del "
            "súper.",
            "GUARDALO Y PROBALO HOY", claro=True)),
    ]


# ── 11/12 · Instructorado ─────────────────────────────────────────────────
def p70_instructorado():
    return texto_suelto(
        "FORMACIÓN · 2027",
        "Instructorado en Mindfulness",
        "Para quienes ya hicieron el MBSR y quieren enseñarlo. Un sábado al "
        "mes, de abril a diciembre: cinco encuentros por Zoom y cuatro "
        "presenciales en Villa Urquiza. Arranca el 10 de abril.",
        "ESCRIBINOS POR WHATSAPP", claro=False)


# ── 14/12 · cuando las fiestas duelen ─────────────────────────────────────
def p71_ausencias():
    return [
        ("post71_ausencias_1.png", cubierta(
            "Cuando las fiestas", "duelen",
            "Para quien llega a diciembre con una ausencia en la mesa.")),
        ("post71_ausencias_2.png", punto(
            None, "No tenés que estar bien.",
            "La tristeza en la mesa no le arruina la noche a nadie. Lo que "
            "cansa es sostener durante horas una cara que no es la tuya.", 1)),
        ("post71_ausencias_3.png", punto(
            None, "Se puede cambiar el ritual.",
            "Otra casa, otro horario, otra comida. Hacerlo distinto no es "
            "traicionar a quien falta: a veces es la única forma de poder "
            "hacerlo.", 2)),
        ("post71_ausencias_4.png", punto(
            None, "Nombrar ayuda.",
            "Decir su nombre, contar una anécdota, brindar por esa persona. "
            "Casi siempre los demás también lo están pensando y nadie se "
            "anima a empezar.", 3)),
        ("post71_ausencias_5.png", punto(
            None, "Quedarte un rato también es ir.",
            "Avisá de antemano que quizás te vas temprano. Saber que podés "
            "irte suele ser lo que te permite quedarte.", 4)),
        ("post71_ausencias_6.png", cierre_cta(
            "No hay una forma correcta",
            "Hay la que podés este año. Si conocés a alguien que va a tener "
            "una silla vacía, mandale esto.",
            "COMPARTILO CON QUIEN LO NECESITE")),
    ]


# ── 16/12 · frase ─────────────────────────────────────────────────────────
def p72_frase_presente():
    return texto_suelto(
        "PARA PENSAR",
        "Estar presente no es estar contento.",
        "Es estar acá con lo que hay, también cuando lo que hay no es lindo. "
        "La atención plena no busca buen ánimo: busca menos pelea con lo que "
        "ya está pasando.",
        None, claro=False)


# ── 18/12 · Diplomado ─────────────────────────────────────────────────────
def p73_diplomado():
    return texto_suelto(
        "FORMACIÓN PROFESIONAL · 2027",
        "Diplomado en Psicoterapia Basada en Procesos",
        "Para profesionales de la salud mental. Mindfulness, ACT y compasión "
        "integrados en un solo marco. Nueve encuentros en vivo por Zoom, un "
        "martes por mes, más el cierre presencial. Arranca el 13 de abril.",
        "ESCRIBINOS POR WHATSAPP", claro=True)


# ── 21/12 · escuchar en la mesa ───────────────────────────────────────────
def p74_escuchar():
    return [
        ("post74_escuchar_1.png", cubierta(
            "El regalo", "que no se compra",
            "Tres formas de escuchar de verdad en la mesa del 24.",
            claro=True)),
        ("post74_escuchar_2.png", punto(
            None, "El celular, en otro cuarto.",
            "No boca abajo sobre la mesa: en otro cuarto. Boca abajo sigue "
            "estando ahí, y una parte tuya sigue pendiente de él.", 1)),
        ("post74_escuchar_3.png", punto(
            None, "Escuchá sin preparar la respuesta.",
            "Mientras el otro habla solemos estar armando lo que vamos a "
            "decir. Probá esperar a que termine y recién ahí pensar qué "
            "contestás. Se nota del otro lado.", 2)),
        ("post74_escuchar_4.png", punto(
            None, "No arregles lo que te cuentan.",
            "Cuando alguien cuenta algo que le pesa, casi nunca pide una "
            "solución. Un «qué difícil» suele hacer más que tres consejos.", 3)),
        ("post74_escuchar_5.png", cierre_cta(
            "Diez minutos alcanzan",
            "No hace falta sostenerlo toda la noche. Diez minutos de atención "
            "entera con una persona es más de lo que la mayoría recibe en "
            "todo el mes.",
            "GUARDALO PARA EL 24", claro=True)),
    ]


# ── 24/12 · saludo ────────────────────────────────────────────────────────
def p75_nochebuena():
    return texto_suelto(
        "FELICES FIESTAS",
        "Que esta noche haya un rato en el que no tengas que estar en ningún otro lado.",
        "Aunque sea corto. Gracias por acompañarnos este año.",
        "ESPACIO MINDFULNESS", claro=False)


# ── 27/12 · vacaciones ────────────────────────────────────────────────────
def p76_vacaciones():
    return [
        ("post76_vacaciones_1.png", cubierta(
            "Por qué cuesta", "desenchufarse",
            "Los primeros días de vacaciones no descansan a nadie. Es normal.")),
        ("post76_vacaciones_2.png", punto(
            None, "El cuerpo llega antes que la cabeza.",
            "Venís de meses a un ritmo y no se corta por cambiar de paisaje. "
            "Los primeros días la cabeza sigue trabajando sola. No lo estás "
            "haciendo mal: hace falta tiempo.", 1)),
        ("post76_vacaciones_3.png", punto(
            None, "El celular viaja con vos.",
            "Si el mail y los grupos de trabajo están a un dedo de distancia, "
            "una parte tuya no se fue. Sacá las notificaciones, aunque sea "
            "las del trabajo.", 2)),
        ("post76_vacaciones_4.png", punto(
            None, "No hacer nada da culpa.",
            "Después de un año midiendo el día por lo que rindió, un día que "
            "no rinde se siente perdido. Esa incomodidad es parte de "
            "descansar, no una señal de que algo anda mal.", 3)),
        ("post76_vacaciones_5.png", punto(
            None, "No hay que aprovechar cada minuto.",
            "Unas vacaciones con agenda llena son otro trabajo. Dejá mañanas "
            "enteras sin plan y mirá qué aparece.", 4)),
        ("post76_vacaciones_6.png", cierre_cta(
            "Dale unos días",
            "El descanso llega solo cuando dejás de exigirle que llegue. "
            "Guardalo para la primera mañana de vacaciones.",
            "GUARDALO PARA ENERO")),
    ]


# ── 30/12 · cierre del año ────────────────────────────────────────────────
def p77_gracias():
    return texto_suelto(
        "CIERRE DE AÑO",
        "Gracias por este año.",
        "A cada persona que se sentó a practicar con nosotros, en una sala o "
        "frente a una pantalla. Nos vemos en 2027.",
        "ESPACIO MINDFULNESS", claro=True)


def main():
    placas = []
    placas += p67_lista()
    placas.append(("post68_frase_fecha.png", p68_frase_fecha()))
    placas += p69_pausa()
    placas.append(("post70_instructorado.png", p70_instructorado()))
    placas += p71_ausencias()
    placas.append(("post72_frase_presente.png", p72_frase_presente()))
    placas.append(("post73_diplomado.png", p73_diplomado()))
    placas += p74_escuchar()
    placas.append(("post75_nochebuena.png", p75_nochebuena()))
    placas += p76_vacaciones()
    placas.append(("post77_gracias.png", p77_gracias()))
    guardar(placas, "preview_diciembre.jpg", cols=7)


if __name__ == "__main__":
    main()
