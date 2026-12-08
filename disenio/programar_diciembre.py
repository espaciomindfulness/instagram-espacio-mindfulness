#!/usr/bin/env python3
"""Programa diciembre de @espaciomindfulness: 08/12 al 30/12.

Carruseles 19:00 e imagenes 09:30, el reparto de siempre. La cuenta estuvo
sin publicar del 02/12 al 08/12: las piezas estaban escritas pero no llegaron
a generarse, y por eso el mes arranca el 8 y no el 4.

El saludo del 24 lleva "solo_ese_dia": si se atrasa, se cae en vez de salir
el 25 diciendo "esta noche".

Sin montos, sin matricula bonificada (vencio) y sin horas (ver gen_diciembre).
"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RUTA = RAIZ / "contenido" / "calendario.json"

HT = ("#Mindfulness #MBSR #MindfulnessArgentina #SaludMental #Ansiedad "
      "#ReduccionDeEstres #EspacioMindfulness")
HT_PRO = ("#Mindfulness #MBSR #Psicologia #ACT #Psicoterapia "
          "#FormacionProfesional #SaludMental #EspacioMindfulness")

P = [
 ("2026-12-08", "19:00", "post67-lista", "carrusel",
  [f"post67_lista_{i}.jpg" for i in range(1, 7)], HT, False,
  "Diciembre no entra en una agenda 👉 deslizá.\n\n"
  "A esta altura del año la lista crece más rápido de lo que se tacha. Y "
  "buena parte de lo que tiene adentro no es urgente: es costumbre.\n\n"
  "Cuatro cosas que podés sacar sin que pase nada:\n\n"
  "1. Lo que en realidad es de enero\n"
  "2. Ver a todo el mundo antes de las fiestas\n"
  "3. El regalo perfecto\n"
  "4. Cerrar el año «bien»\n\n"
  "Sacar algo de la lista no es fallar. Es elegir dónde poner la energía "
  "que queda.\n\n"
  "Guardalo para esta semana y mandáselo a quien esté corriendo 🌿"),

 ("2026-12-10", "09:30", "post68-frase-fecha", "imagen",
  ["post68_frase_fecha.jpg"], HT, False,
  "El 31 es una fecha, no un examen.\n\n"
  "No hay que llegar con todo resuelto. El calendario cambia de número y "
  "vos seguís siendo la misma persona, con el mismo derecho a ir de a "
  "poco.\n\n"
  "¿Qué te estás exigiendo terminar antes de fin de año que podría "
  "esperar? 🌿"),

 ("2026-12-12", "19:00", "post69-pausa", "carrusel",
  [f"post69_pausa_{i}.jpg" for i in range(1, 7)], HT, False,
  "Una pausa de un minuto, para usar en medio del apuro 👉 deslizá.\n\n"
  "Cuatro pasos: frenar, respirar una vez entera, mirar qué hay, seguir.\n\n"
  "No es una técnica para relajarse. Es un minuto para darte cuenta de "
  "dónde estás antes de seguir. Se puede hacer en la fila del súper, en el "
  "auto antes de bajar o antes de contestar un mensaje que te enojó.\n\n"
  "Guardalo y probalo hoy 🌿"),

 ("2026-12-14", "09:30", "post70-instructorado-dic", "imagen",
  ["post70_instructorado.jpg"], HT_PRO, False,
  "¿Hiciste el MBSR y pensaste alguna vez en enseñarlo?\n\n"
  "El Instructorado en Mindfulness 2027 arranca el sábado 10 de abril.\n\n"
  "Un sábado al mes, de abril a diciembre: cinco encuentros en vivo por "
  "Zoom y cuatro presenciales en Villa Urquiza.\n\n"
  "El requisito es haber hecho el programa MBSR de ocho semanas.\n\n"
  "Escribinos por WhatsApp y te pasamos el temario completo 🌿"),

 ("2026-12-16", "19:00", "post71-ausencias", "carrusel",
  [f"post71_ausencias_{i}.jpg" for i in range(1, 7)], HT, False,
  "Cuando las fiestas duelen 👉 deslizá.\n\n"
  "Para mucha gente diciembre no es una fiesta: es la primera mesa sin "
  "alguien, o la décima, que también pesa.\n\n"
  "Cuatro cosas que pueden ayudar:\n\n"
  "1. No tenés que estar bien\n"
  "2. Se puede cambiar el ritual\n"
  "3. Nombrar ayuda\n"
  "4. Quedarte un rato también es ir\n\n"
  "No hay una forma correcta de pasar las fiestas con una ausencia. Hay la "
  "que podés este año.\n\n"
  "Si conocés a alguien que va a tener una silla vacía, mandale esto 🌿"),

 ("2026-12-18", "09:30", "post72-frase-presente", "imagen",
  ["post72_frase_presente.jpg"], HT, False,
  "Estar presente no es estar contento.\n\n"
  "Es estar acá con lo que hay, también cuando lo que hay no es lindo.\n\n"
  "La atención plena no busca buen ánimo: busca menos pelea con lo que ya "
  "está pasando 🌿"),

 ("2026-12-20", "09:30", "post73-diplomado-dic", "imagen",
  ["post73_diplomado.jpg"], HT_PRO, False,
  "Diplomado en Psicoterapia Basada en Procesos — cohorte 2027.\n\n"
  "Para profesionales de la salud mental. Mindfulness, ACT y compasión "
  "integrados en un solo marco.\n\n"
  "Nueve encuentros en vivo por Zoom, un martes por mes, más el cierre "
  "presencial. Arranca el martes 13 de abril.\n\n"
  "Escribinos por WhatsApp y te pasamos el programa completo 🌿"),

 ("2026-12-22", "19:00", "post74-escuchar", "carrusel",
  [f"post74_escuchar_{i}.jpg" for i in range(1, 6)], HT, False,
  "El regalo que no se compra 👉 deslizá.\n\n"
  "Tres formas de escuchar de verdad en la mesa del 24:\n\n"
  "1. El celular, en otro cuarto\n"
  "2. Escuchar sin preparar la respuesta\n"
  "3. No arreglar lo que te cuentan\n\n"
  "No hace falta sostenerlo toda la noche. Diez minutos de atención entera "
  "con una persona ya es mucho.\n\n"
  "Guardalo para el 24 🌿"),

 ("2026-12-24", "09:30", "post75-nochebuena", "imagen",
  ["post75_nochebuena.jpg"], HT, True,
  "Felices fiestas.\n\n"
  "Que esta noche haya un rato, aunque sea corto, en el que no tengas que "
  "estar en ningún otro lado.\n\n"
  "Gracias por acompañarnos este año 🌿"),

 ("2026-12-27", "19:00", "post76-vacaciones", "carrusel",
  [f"post76_vacaciones_{i}.jpg" for i in range(1, 7)], HT, False,
  "Por qué cuesta desenchufarse 👉 deslizá.\n\n"
  "Los primeros días de vacaciones no descansan a nadie, y es normal:\n\n"
  "1. El cuerpo llega antes que la cabeza\n"
  "2. El celular viaja con vos\n"
  "3. No hacer nada da culpa\n"
  "4. No hay que aprovechar cada minuto\n\n"
  "Dale unos días. Guardalo para la primera mañana de vacaciones 🌿"),

 ("2026-12-30", "09:30", "post77-gracias", "imagen",
  ["post77_gracias.jpg"], HT, False,
  "Gracias por este año.\n\n"
  "A cada persona que se sentó a practicar con nosotros, en una sala o "
  "frente a una pantalla.\n\n"
  "Nos vemos en 2027 🌿"),
]


def main():
    d = json.load(open(RUTA, encoding="utf-8"))
    existentes = {p["id"] for p in d["posts"]}
    nuevos = 0
    for fecha, hora, pid, tipo, arch, ht, solo_ese_dia, cuerpo in P:
        if pid in existentes:
            continue
        faltan = [a for a in arch
                  if not (RAIZ / "contenido" / "publicar" / a).exists()]
        if faltan:
            print(f"  ! {pid}: faltan {faltan[:2]}")
            continue
        post = dict(id=pid, tipo=tipo, estado="pendiente", fecha=fecha,
                    hora=hora, caption=cuerpo + "\n\n" + ht)
        if solo_ese_dia:
            post["solo_ese_dia"] = True
        if tipo == "carrusel":
            post["archivos"] = arch
        else:
            post["archivo"] = arch[0]
        d["posts"].append(post)
        nuevos += 1
    d["posts"].sort(key=lambda p: (p["fecha"], p["hora"]))
    open(RUTA, "w", encoding="utf-8").write(
        json.dumps(d, ensure_ascii=False, indent=2) + "\n")

    print(f"{nuevos} publicaciones nuevas\n")
    for p in d["posts"]:
        if p["estado"] == "pendiente":
            n = len(p.get("archivos", [])) or 1
            print(f"  {p['fecha']} {p['hora']}  {p['tipo']:<9} {n:^3}  {p['id']}")


if __name__ == "__main__":
    main()
