"""Situation diagrams for each daily tip: original SVG, portrait court, mobile first.

Court in metres: x across 0..6.10, y along 0..13.41.
Top half = opponents, bottom half = you. Net at y=6.705, kitchen lines at 4.575 and 8.835.
"""

S = 34          # px per metre
OX, OY = 46, 62  # court origin in the SVG
CW, CL = 6.10, 13.41
NET, KT, KB = 6.705, 4.575, 8.835
W = int(CW * S + 2 * OX)
H = int(CL * S + 2 * OY)
FONT = "font-family:Inter,system-ui,sans-serif"
LIME, BLUE, DEEP, KIT = "#d6f03f", "#1f5fbf", "#0e3a78", "#2f74d6"


def X(x): return OX + x * S
def Y(y): return OY + y * S


ES = {'Down the line': 'Paralelo', '1 m inside the line': '1 m dentro de la línea', 'Close to the net': 'Cerca de la red', 'Deep': 'Profundo', 'Middle': 'Al centro', '3 the same, then 1 different': '3 iguales y luego 1 distinto', 'Feet here': 'Pies aquí', 'Foot on the line = fault': 'Pie en la línea = falta', 'Possible returns': 'Devoluciones posibles', 'Middle of the possible returns': 'En medio de las devoluciones posibles', 'Recover': 'Recupera', 'Easy win vs weaker': 'Victoria fácil ante alguien más débil', 'Close loss vs stronger': 'Derrota ajustada ante alguien más fuerte', 'rating barely moves': 'el nivel apenas cambia', 'rating can go up': 'el nivel puede subir', 'Play close matches': 'Juega partidos igualados', 'Turn around': 'Date la vuelta', 'One slow breath': 'Respira lento una vez', 'Look at your paddle': 'Mira tu pala', 'One cue: “deep”': 'Una consigna: «al fondo»', '5 seconds after an error': '5 segundos tras un fallo', "You": "Tú", "Partner": "Compañero", "Opponent": "Rival", "Target": "Objetivo", "Short = attacked": "Corta = atacada", "Move up!": "¡Sube!",
      "Their kitchen": "Su cocina", "Paddle up, chest high": "Pala arriba, al pecho", "Wait for the high ball": "Espera la pelota alta",
      "“Mine!”": "«¡Mía!»", "“Yours!”": "«¡Tuya!»", "Kitchen": "Cocina", "Volley then step in = fault": "Volea y luego pisar = falta", "At the feet": "A los pies",
      "Shuffles · lunges · shoulders": "Laterales · zancadas · hombros", "5 minutes": "5 minutos", "“4 – 2 – 1”": "«4 – 2 – 1»", "us · them · server": "nosotros · ellos · sacador",
      "Backhand": "Revés", "Too short = smash": "Demasiado corto = remate", "Fast ball → soft ball": "Pelota rápida → pelota suave", "Transition zone": "Zona de transición",
      "A 3 m rope": "Una cuerda de 3 m", "High ball": "Pelota alta", "Wind": "Viento", "Server": "Sacador", "Only the server scores": "Solo puntúa quien saca",
      "Next point": "Siguiente punto", "Around the kitchen, outside": "Por fuera de la cocina", "“Yours? Mine?”": "«¿Tuya? ¿Mía?»",
      "Side steps and sudden stops": "Pasos laterales y frenadas", "Backhand corner": "Esquina del revés", "Shade to the ball": "Ladéate hacia la pelota", "You cross": "Tú cruzas",
      "Indoor": "Interior", "Outdoor": "Exterior", "big holes, softer": "agujeros grandes, blanda", "40 small holes, harder": "40 agujeros, dura",
      "Hammer grip": "Empuñadura martillo", "edge pointing at the target": "el canto hacia el objetivo", "forehand, backhand, volley": "derecha, revés, volea",
      "Beginner": "Principiante", "Experienced": "Jugador avanzado", "forgiving, easy on the elbow": "perdona, cuida el codo", "more power": "más potencia",
      "Let it bounce": "Deja que bote", "Speed-up": "Aceleración", "Short block": "Bloqueo corto", "Paddle out front, no swing": "Pala delante, sin armar", "Split step": "¡Parada!", "Too far in": "Demasiado adelantado", "Low ball": "Pelota baja", "Bend your knees, back straight": "Rodillas flexionadas, espalda recta",
      "Fast ball": "Pelota rápida", "Out front": "Delante de ti", "Feet, hip": "Pies, cadera", "Short punch, no backswing": "Golpe corto, sin armar",
      "Slides over": "Se desliza", "Volley down": "Volea hacia abajo", "Pool play: every point counts": "Grupos: cada punto cuenta", "Lost 11 – 9": "Perdido 11 – 9", "Lost 11 – 2": "Perdido 11 – 2",
      "differential": "diferencia", "Sharp cross-court dink": "Dejada muy cruzada", "Around the post": "Por fuera del poste",
      "Below the net top: allowed": "Bajo el borde de la red: válido", "Fewer angles": "Menos ángulos", "Deep, to the middle": "Profunda, al centro", "Tied? Often the differential": "¿Empate? A menudo, la diferencia",
      "Backhand dink": "Dejada al revés", "Deep ball": "Pelota profunda", "One weakness per player": "Un punto débil por jugador", "Short ball": "Pelota corta", "Deep approach": "Aproximación profunda", "Hit on the move, then go up": "Golpea avanzando y sube", "3: drive": "3: drive", "Slower block": "Bloqueo más lento", "5: drop": "5: dejada", "The drive sets up, the drop moves you in": "El drive prepara, la dejada te hace subir", "Paddle low: dink": "Pala baja: dejada", "Paddle back: fast": "Pala atrás: rápida", "The paddle, then the ball": "La pala, luego la pelota", "Wide": "Abierto", "Same depth, new direction": "Misma profundidad, otra dirección",
      "3 points lost in a row?": "¿3 puntos perdidos seguidos?", "Call a time-out": "Pide tiempo muerto", "Don't replay the points": "No repases los puntos", "Change just one thing": "Cambia una sola cosa", "Back to your routine": "Vuelve a tu rutina",
      "Good": "Buena", "Fault": "Falta", "On the serve: kitchen = fault": "Al sacar: cocina = falta",
      "The starter kit": "El kit para empezar", "2 mid-weight paddles": "2 palas de peso medio", "3 or 4 suitable balls": "3 o 4 pelotas adecuadas", "A bag or a cover": "Una bolsa o una funda", "And a try-out session at a club": "Y una sesión de prueba en un club",
      "1st bounce": "1.er bote", "2nd bounce": "2.º bote", "From the 4th shot: volley OK": "Desde el 4.º golpe: volea sí",
      "Straight": "Recta", "Cross-court": "Cruzada", "Lower net, more room": "Red más baja, más espacio",
      "Cold weather": "Cuando hace frío", "10-minute warm-up": "Calienta 10 minutos", "Slow dinks first": "Primero, dejadas lentas", "Keep a layer on at first": "Al principio, abrigado", "A spare ball in the bag": "Una pelota de repuesto",
      "“Leave it!”": "«¡Déjala!»", "Shoulder high": "Altura del hombro", "Out": "Fuera", "Don't touch it": "No la toques",
      "Forehand in the middle": "Derecha al centro",
      "Drink before you are thirsty": "Bebe antes de tener sed", "Match 1": "Partido 1", "Match 2": "Partido 2", "Match 3": "Partido 3", "a few sips": "unos sorbos", "Bottle at the side of the court": "Botella al borde de la pista",
      "One goal, with a number": "Un objetivo, con una cifra", "“Play better”": "«Jugar mejor»", "7 third shots out of 10": "7 terceros golpes de 10", "Measure it at your next session": "Mídelo en tu próxima sesión",
      "My play journal": "Mi cuaderno de juego", "What worked": "Lo que funcionó", "What cost me points": "Lo que me costó puntos", "One thing to work on": "Una cosa por trabajar", "3 lines after each session": "3 líneas tras cada sesión",
      "Clears the net": "Pasa alta sobre la red", "Dips": "Cae rápido", "Brush low to high": "Cepilla de abajo arriba",
      "High ball": "Pelota alta", "Down, no need to force it": "Hacia abajo, sin forzar", "Between them": "Entre los dos",
      "Last 2 meters": "Últimos 2 metros", "Contact out in front": "Contacto por delante", "Service court: good": "Zona de saque: buena", "Kitchen: fault": "Cocina: falta", "No let: play on!": "Sin let: ¡a jugar!", "“Switch!”": "«¡Cambio!»", "Net height": "A la altura de la red", "Brush up, short swing": "Cepilla hacia arriba, gesto corto", "Banger": "Pegador", "Soft ball": "Pelota suave", "Block, don't swing": "Bloquea, no pegues", "Net is lower here": "Red más baja al centro", "Time to move up": "Tiempo para subir", "Two hands, short swing": "Dos manos, gesto corto", "Shorter return": "Resto más corto", "Deep serve to the backhand": "Saque profundo al revés", "Cross-court dink": "Dejada cruzada", "Drive: fault": "Golpe fuerte: falta", "A dink, not a drive": "Una dejada, no un golpe fuerte", "Same setup for both": "La misma preparación", "Blinded": "Deslumbrado", "The sun behind you": "El sol a tu espalda", "Hit every ball": "Lo jugó todo", "Cold player": "Jugador frío", "Fewer touches: aim there": "Ha jugado menos: búscalo", "Smash": "Remate", "Reset": "Reset", "Step back once or twice": "Retrocede un paso o dos", "At the body": "Al cuerpo", "Dink too high": "Dejada muy alta", "Roll the forearm, short move": "Gira el antebrazo, gesto breve", "Safe target": "Zona segura", "Too risky": "Arriesgado", "No second serve": "No hay segundo saque", "Easing back in": "Vuelta con calma", "Long rallies and dinks": "Peloteos largos y dejadas", "20 min without scoring": "20 min sin contar", "Week 2: speed up": "Semana 2: acelera", "Any pain? Stop": "¿Dolor? Para", "Changing your overgrip": "Cambiar el overgrip", "Smooth, shiny? Worn out": "¿Liso y brillante? Gastado", "Wrap with an overlap": "Enrolla solapando", "Keep an even tension": "Mantén la tensión", "Secure it with the tape": "Fija con la cinta", "Net cord against you?": "¿La cinta te hizo perder?", "A word to your partner": "Una palabra al compañero", "Walk back slowly": "Vuelve despacio", "Your usual routine": "Tu rutina habitual", "Play the next point": "Juega el siguiente punto", "5 minutes, no forcing": "5 minutos, sin forzar", "Calves, against a wall": "Gemelos, contra la pared", "Forearms and wrists": "Antebrazos y muñecas", "Shoulders, 20 seconds": "Hombros, 20 segundos", "Back, gently": "Espalda, con suavidad", "Tournament week": "La semana del torneo", "One last normal session": "Última sesión normal", "Then half as long": "Luego, la mitad", "Day before: light or off": "Víspera: suave o nada", "Match day: you are fresh": "El día D: llegas fresco", "Arrive 45 minutes early": "Llega 45 minutos antes", "Footwork": "Desplazamientos", "Dinks": "Dejadas", "Volleys": "Voleas", "Serves": "Saques", "Forearms, twice a week": "Antebrazos, 2 veces por semana", "A 50 cl water bottle": "Una botella de 50 cl", "2 × 12 slow wrist curls": "2 × 12 flexiones lentas", "2 × 12 slow extensions": "2 × 12 extensiones lentas", "The drop serve": "El saque con bote", "Behind the baseline": "Detrás de la línea de fondo", "Drop it, don't throw it": "Suéltala, sin lanzarla", "The ball bounces": "La pelota bota", "Hit it cross-court": "Golpea en diagonal", "While they are hitting": "Cuando el rival golpea", "“Leave it!” to partner": "«¡Déjala!» al compañero", "Shouting to distract": "Gritar para molestar", "Waving your paddle": "Agitar la pala", "Distraction = rally lost": "Distracción = punto perdido", "The finger test": "La prueba del dedo", "One finger fits: good": "Cabe un dedo: bien", "Too thin: add an overgrip": "Muy fino: un overgrip", "Too thick: change paddle": "Muy grueso: otra pala", "Between fingertips and palm": "Entre los dedos y la palma", "Protect your eyes at the net": "Protege tus ojos en la red", "They stay in place": "Se sujetan bien", "Little fogging": "Se empañan poco", "Clear side vision": "Buena visión lateral", "Indoors, play lower": "En pabellón, juega bajo", "Ceiling": "Techo", "Lob: fault": "Globo: falta", "Low ball: good": "Pelota baja: bien", "The same drill, twice": "El mismo ejercicio, dos veces", "Start of month": "Inicio de mes", "End of month": "Fin de mes", "Same number of balls": "Mismo número de pelotas", "Compare the two numbers": "Compara las dos cifras"}


def tr(v, lang):
    if isinstance(v, str):
        return v
    if lang == "fr":
        return v[0]
    return ES.get(v[1], v[1]) if lang == "es" else v[1]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def court():
    o = [f'<rect x="0" y="0" width="{W}" height="{H}" rx="18" fill="#2a8a57"/>',
         f'<rect x="{X(0)}" y="{Y(0)}" width="{CW*S}" height="{CL*S}" fill="{BLUE}"/>',
         f'<rect x="{X(0)}" y="{Y(KT)}" width="{CW*S}" height="{(KB-KT)*S}" fill="{KIT}"/>']
    st = 'stroke="#fff" stroke-width="3" fill="none"'
    o.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{CW*S}" height="{CL*S}" {st}/>')
    for y in (KT, KB):
        o.append(f'<line x1="{X(0)}" y1="{Y(y)}" x2="{X(CW)}" y2="{Y(y)}" {st}/>')
    o.append(f'<line x1="{X(CW/2)}" y1="{Y(0)}" x2="{X(CW/2)}" y2="{Y(KT)}" {st}/>')
    o.append(f'<line x1="{X(CW/2)}" y1="{Y(KB)}" x2="{X(CW/2)}" y2="{Y(CL)}" {st}/>')
    o.append(f'<line x1="{X(-0.5)}" y1="{Y(NET)}" x2="{X(CW+0.5)}" y2="{Y(NET)}" stroke="#0f1c2e" stroke-width="5" stroke-dasharray="2 4"/>')
    return o


def player(x, y, label, team, lang):
    fill, ink = (LIME, "#0f1c2e") if team == "us" else ("#ffffff", DEEP)
    lab = tr(label, lang)
    o = [f'<circle cx="{X(x)}" cy="{Y(y)}" r="12" fill="{fill}" stroke="#0f1c2e" stroke-width="2.5"/>']
    ty = Y(y) + (27 if y > NET else -18)
    if lab:
        o.append(f'<text x="{X(x)}" y="{ty}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff" style="paint-order:stroke;stroke:#0f1c2e;stroke-width:3.5px">{esc(lab)}</text>')
    return o


def arrow(x1, y1, x2, y2, kind="ball", bend=0.0, color=None):
    """kind: ball (lime dashed arc), fast (lime solid straight), move (white), bad (red dashed)."""
    ax, ay, bx, by = X(x1), Y(y1), X(x2), Y(y2)
    mx, my = (ax + bx) / 2, (ay + by) / 2
    dx, dy = bx - ax, by - ay
    cx, cy = mx - dy * bend, my + dx * bend
    col = color or {"ball": LIME, "fast": LIME, "move": "#ffffff", "bad": "#ff5a5a"}[kind]
    dash = {"ball": 'stroke-dasharray="7 6"', "bad": 'stroke-dasharray="7 6"', "fast": "", "move": 'stroke-dasharray="2 5"'}[kind]
    wdt = 4 if kind in ("ball", "fast", "bad") else 3
    mid = f"m{abs(hash((x1, y1, x2, y2, kind))) % 99999}"
    return [f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{col}"/></marker></defs>',
            f'<path d="M{ax:.1f} {ay:.1f} Q{cx:.1f} {cy:.1f} {bx:.1f} {by:.1f}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linecap="round" {dash} marker-end="url(#{mid})"/>']


def bounce(x, y, color=LIME):
    return [f'<circle cx="{X(x)}" cy="{Y(y)}" r="7" fill="{color}" stroke="#0f1c2e" stroke-width="2"/>']


def zone(x1, y1, x2, y2, color=LIME, label=None, lang="fr", op=0.35, at=None):
    o = [f'<rect x="{X(x1)}" y="{Y(y1)}" width="{(x2-x1)*S}" height="{(y2-y1)*S}" fill="{color}" fill-opacity="{op}" stroke="{color}" stroke-width="2" stroke-dasharray="5 4"/>']
    if label:
        lx, ly = at if at else ((x1 + x2) / 2, (y1 + y2) / 2)
        o.append(f'<text x="{X(lx)}" y="{Y(ly)+4}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#fff" style="paint-order:stroke;stroke:#0f1c2e;stroke-width:3.5px">{esc(tr(label, lang))}</text>')
    return o


def bubble(x, y, text, lang, color="#ffffff", ink="#0f1c2e"):
    t = tr(text, lang)
    w = 8 + 7.2 * len(t)
    bx, by = X(x) - w / 2, Y(y) - 15
    return [f'<rect x="{bx:.1f}" y="{by:.1f}" width="{w:.1f}" height="26" rx="13" fill="{color}" stroke="#0f1c2e" stroke-width="2"/>',
            f'<text x="{X(x):.1f}" y="{Y(y)+3:.1f}" text-anchor="middle" font-size="12.5" font-weight="800" fill="{ink}">{esc(t)}</text>']


def label(x, y, text, lang, size=12, color="#fff"):
    return [f'<text x="{X(x):.1f}" y="{Y(y):.1f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{color}" style="paint-order:stroke;stroke:#0f1c2e;stroke-width:3.5px">{esc(tr(text, lang))}</text>']


def cross(x, y, color="#ff5a5a"):
    a, b = X(x), Y(y)
    return [f'<path d="M{a-8} {b-8}L{a+8} {b+8}M{a+8} {b-8}L{a-8} {b+8}" stroke="{color}" stroke-width="4.5" stroke-linecap="round"/>']


YOU, PART, OPP = ("Vous", "You"), ("Partenaire", "Partner"), ("Adversaire", "Opponent")


def kitchen4(lang, labels=True):
    o = []
    o += player(1.5, KT - 0.4, OPP if labels else "", "them", lang)
    o += player(4.6, KT - 0.4, "", "them", lang)
    o += player(1.5, KB + 0.4, YOU if labels else "", "us", lang)
    o += player(4.6, KB + 0.4, PART if labels else "", "us", lang)
    return o


def scene(i, lang):
    """Return the drawing for tip number i (0-based, same order in FR and EN)."""
    o = []
    if i == 0:  # service profond
        o += zone(0, 0, CW / 2, 2.2, LIME, ("Zone visée", "Target"), lang, at=(1.5, 1.85))
        o += player(1.5, -0.6, OPP, "them", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += arrow(4.6, CL + 0.3, 2.2, 0.8, "ball", 0.18)
        o += bounce(2.2, 0.8)
        o += arrow(4.6, CL - 1, 2.2, NET + 1.6, "bad", -0.1)
        o += label(3.6, NET + 2.4, ("Court = attaqué", "Short = attacked"), lang, 11, "#ffd0d0")
    elif i == 1:  # retour puis monter
        o += player(4.6, -0.6, OPP, "them", lang)
        o += player(1.5, CL + 0.6, YOU, "us", lang)
        o += arrow(1.5, CL + 0.2, 4.4, 1.2, "ball", 0.15)
        o += bounce(4.4, 1.2)
        o += arrow(1.9, CL - 0.2, 1.9, KB + 0.6, "move")
        o += bubble(3.6, KB + 2.2, ("Montez !", "Move up!"), lang, LIME)
    elif i == 2:  # troisième coup drop
        o += zone(0, KT, CW, NET, LIME, ("Cuisine adverse", "Their kitchen"), lang, 0.3, at=(1.4, 6.2))
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(4.6, KT - 0.4, "", "them", lang)
        o += player(1.5, CL + 0.6, YOU, "us", lang)
        o += player(4.6, CL + 0.6, PART, "us", lang)
        o += arrow(4.6, CL + 0.2, 3.6, 5.5, "ball", 0.22)
        o += bounce(3.6, 5.5)
        o += arrow(1.2, CL - 0.3, 1.2, KB + 1.2, "move")
        o += arrow(4.9, CL - 0.3, 4.9, KB + 1.2, "move")
    elif i == 3:  # raquette haute
        o += kitchen4(lang)
        o += arrow(1.7, KB - 0.1, 4.3, KT + 0.1, "fast", 0.02)
        o += arrow(4.3, KT + 0.3, 1.9, KB - 0.3, "fast", 0.02)
        o += bubble(CW / 2, NET + 0.1, ("Raquette devant la poitrine", "Paddle up, chest high"), lang, "#fff")
    elif i == 4:  # patience dink
        o += kitchen4(lang)
        pts = [(1.6, KB - 0.2), (1.9, KT + 0.9), (2.6, KB - 0.9), (3.4, KT + 0.8), (4.2, KB - 0.8)]
        for a, b in zip(pts, pts[1:]):
            o += arrow(a[0], a[1], b[0], b[1], "ball", 0.25 if a[1] > NET else -0.25)
        o += bubble(CW / 2, CL - 1.2, ("Attendez la balle haute", "Wait for the high ball"), lang, LIME)
    elif i == 5:  # communiquer
        o += player(3.05, KT - 0.4, OPP, "them", lang)
        o += player(1.6, KB + 0.4, YOU, "us", lang)
        o += player(4.5, KB + 0.4, PART, "us", lang)
        o += arrow(3.05, KT, 3.05, KB + 1.2, "fast")
        o += bounce(3.05, KB + 1.2)
        o += bubble(1.3, KB + 2.6, ("« Moi ! »", "“Mine!”"), lang, LIME)
        o += bubble(4.8, KB + 2.6, ("« Toi ! »", "“Yours!”"), lang, "#fff")
    elif i == 6:  # pieds cuisine
        o += zone(0, NET, CW, KB, "#ff5a5a", ("Cuisine", "Kitchen"), lang, 0.28, at=(1.2, 7.3))
        o += player(3.0, KB + 0.4, YOU, "us", lang)
        o += arrow(3.6, KT + 0.2, 3.3, KB + 0.1, "fast")
        o += arrow(3.0, KB + 0.1, 4.2, KB - 1.2, "bad")
        o += cross(4.5, KB - 1.5)
        o += label(CW / 2, KB + 2.8, ("Volée puis pied dedans = faute", "Volley then step in = fault"), lang, 11.5, "#ffd0d0")
    elif i == 7:  # viser les pieds
        o += kitchen4(lang)
        o += zone(1.0, KT - 0.3, 2.0, KT + 0.5, LIME, None, lang, 0.5)
        o += arrow(1.6, KB, 1.5, KT + 0.2, "fast", 0.04)
        o += label(1.5, KT + 1.4, ("Dans les pieds", "At the feet"), lang, 12, LIME)
    elif i == 8:  # échauffement
        o += player(3.05, KB + 0.4, YOU, "us", lang)
        o += arrow(3.05, KB + 1.4, 0.6, KB + 1.4, "move")
        o += arrow(3.05, KB + 1.4, 5.5, KB + 1.4, "move")
        o += bubble(CW / 2, CL - 1.4, ("Pas chassés · fentes · épaules", "Shuffles · lunges · shoulders"), lang, LIME)
        o += bubble(CW / 2, 2.6, ("5 minutes", "5 minutes"), lang, "#fff")
    elif i == 9:  # annoncer le score
        o += player(1.5, -0.6, OPP, "them", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += bubble(CW / 2, NET + 3.4, ("« 4 – 2 – 1 »", "“4 – 2 – 1”"), lang, LIME)
        o += label(CW / 2, NET + 4.6, ("nous · eux · serveur", "us · them · server"), lang, 11.5)
    elif i == 10:  # revers adverse
        o += kitchen4(lang)
        o += zone(3.4, KT - 0.1, CW, NET, LIME, ("Son revers", "Backhand"), lang, 0.35, at=(4.75, 6.3))
        o += arrow(1.6, KB - 0.1, 4.5, KT + 0.8, "ball", 0.18)
        o += bounce(4.5, KT + 0.8)
    elif i == 11:  # lob
        o += kitchen4(lang)
        o += arrow(1.6, KB, 2.4, 0.8, "ball", 0.28)
        o += bounce(2.4, 0.8)
        o += arrow(4.4, KB, 4.4, KT - 1.4, "bad", -0.25)
        o += cross(4.4, KT - 1.8)
        o += label(4.4, KT - 2.7, ("Trop court = smash", "Too short = smash"), lang, 11, "#ffd0d0")
    elif i == 12:  # reset
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(4.6, KT - 0.4, "", "them", lang)
        o += player(2.0, KB + 2.6, YOU, "us", lang)
        o += arrow(1.6, KT, 2.1, KB + 2.0, "fast", 0.0, "#ff8a3d")
        o += arrow(2.2, KB + 2.2, 3.0, KT + 1.1, "ball", 0.25)
        o += bounce(3.0, KT + 1.1)
        o += label(CW / 2, CL - 0.5, ("Balle rapide → balle douce", "Fast ball → soft ball"), lang, 11)
    elif i == 15:  # milieu du terrain
        o += zone(0, KB, CW, CL - 1.0, "#ff8a3d", ("Zone de transition", "Transition zone"), lang, 0.35, at=(CW / 2, CL - 1.15))
        o += player(3.05, KB + 2.0, YOU, "us", lang)
        o += arrow(3.05, KB + 1.6, 3.05, KB + 0.5, "move")
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += arrow(1.6, KT, 3.4, KB + 2.3, "fast", 0.0, "#ff8a3d")
    elif i == 16:  # bouger ensemble
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(4.6, KT - 0.4, "", "them", lang)
        o += player(0.9, KB + 0.4, YOU, "us", lang)
        o += player(3.6, KB + 0.4, PART, "us", lang)
        o += [f'<path d="M{X(1.3)} {Y(KB+0.4)} Q{X(2.25)} {Y(KB+1.3)} {X(3.2)} {Y(KB+0.4)}" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="4 4"/>']
        o += arrow(1.5, KT, 0.6, KB - 0.6, "ball", 0.1)
        o += label(2.25, KB + 2.2, ("Une corde de 3 m", "A 3 m rope"), lang, 12, LIME)
    elif i == 17:  # accélérer la bonne balle
        o += kitchen4(lang)
        o += arrow(1.6, KT + 0.1, 2.2, KB - 0.6, "ball", 0.32, "#ffffff")
        o += label(3.6, KB - 1.1, ("Balle haute", "High ball"), lang, 11.5)
        o += arrow(2.2, KB - 0.5, 4.5, KT - 0.1, "fast", 0.03)
    elif i == 18:  # vent
        for yy in (2.0, 5.0, 8.0, 11.0):
            o += arrow(-0.3, yy, CW + 0.3, yy - 0.6, "move", 0.05)
        o += bubble(CW / 2, NET, ("Vent", "Wind"), lang, "#fff")
        o += player(3.05, CL + 0.6, YOU, "us", lang)
    elif i == 19:  # un point à la fois
        o += player(4.6, CL + 0.6, ("Serveur", "Server"), "us", lang)
        o += player(1.5, -0.6, OPP, "them", lang)
        o += bubble(CW / 2, NET + 3.0, ("Seul le serveur marque", "Only the server scores"), lang, LIME)
        o += bubble(CW / 2, 3.0, ("Point suivant", "Next point"), lang, "#fff")
    elif i == 20:  # erne
        o += zone(0, NET, CW, KB, "#ff5a5a", None, lang, 0.18)
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(5.4, KB + 0.4, YOU, "us", lang)
        o += arrow(5.6, KB + 0.2, 6.6, NET + 0.8, "move", -0.3)
        o += arrow(1.8, KT, 5.9, NET + 0.6, "ball", -0.06)
        o += label(3.4, CL - 1.2, ("Par l'extérieur de la cuisine", "Around the kitchen, outside"), lang, 11)
    elif i == 22:  # jouer au centre
        o += kitchen4(lang)
        o += arrow(3.05, KB, 3.05, KT - 0.2, "fast")
        o += bubble(CW / 2, KT - 1.6, ("« À toi ? À moi ? »", "“Yours? Mine?”"), lang, "#fff")
    elif i == 23:  # chaussures
        o += player(3.05, KB + 0.6, YOU, "us", lang)
        o += arrow(3.05, KB + 1.6, 0.5, KB + 1.6, "move")
        o += arrow(3.05, KB + 1.6, 5.6, KB + 1.6, "move")
        o += cross(0.4, KB + 2.4, LIME)
        o += cross(5.7, KB + 2.4, LIME)
        o += bubble(CW / 2, CL - 1.0, ("Appuis latéraux et freinages", "Side steps and sudden stops"), lang, LIME)
    elif i == 24:  # simple : retour profond puis monter
        o += zone(3.6, 0, CW, 2.2, LIME, ("Coin revers", "Backhand corner"), lang, at=(4.85, -0.55))
        o += player(1.5, -0.6, ("Serveur", "Server"), "them", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += arrow(4.6, CL + 0.2, 4.8, 0.9, "ball", -0.08)
        o += bounce(4.8, 0.9)
        o += arrow(4.3, CL - 0.3, 3.7, KB + 0.5, "move")
        o += label(1.8, KB + 1.6, ("Décalé côté balle", "Shade to the ball"), lang, 11.5, LIME)
    elif i == 25:  # stacking : service puis on traverse
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(4.6, -0.6, "", "them", lang)
        o += player(0.8, CL + 0.6, YOU, "us", lang)
        o += player(2.6, CL + 0.6, PART, "us", lang)
        o += arrow(0.9, CL + 0.2, 4.4, 1.3, "ball", -0.06)
        o += bounce(4.4, 1.3)
        o += arrow(1.0, CL - 0.3, 4.5, KB + 1.2, "move", 0.08)
        o += arrow(2.6, CL - 0.3, 1.3, KB + 1.2, "move", -0.08)
        o += label(4.6, CL - 1.3, ("Vous traversez", "You cross"), lang, 11.5, LIME)
    elif i == 26:  # simple : servir long, rester au fond
        o += zone(0, 0, CW / 2, 1.2, LIME, ("Zone visée", "Target"), lang, at=(1.0, 1.8))
        o += player(1.5, -0.6, OPP, "them", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += arrow(4.6, CL + 0.3, 2.0, 0.6, "ball", 0.18)
        o += bounce(2.0, 0.6)
        o += arrow(1.3, -0.2, 4.0, CL - 1.4, "ball", -0.12)
        o += bounce(4.0, CL - 1.4)
        o += label(2.2, CL - 1.0, ("Laissez rebondir", "Let it bounce"), lang, 11.5, LIME)
        o += cross(5.3, KB + 0.9)
        o += label(5.0, KB + 0.1, ("Trop avancé", "Too far in"), lang, 11, "#ffd0d0")
    elif i == 27:  # zone de transition : arrêt au moment de la frappe adverse
        o += zone(0, KB, CW, CL - 1.0, "#ff8a3d", ("Zone de transition", "Transition zone"), lang, 0.35, at=(1.5, KB + 1.0))
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(4.6, KT - 0.4, "", "them", lang)
        o += arrow(4.3, CL - 0.1, 4.3, KB + 3.7, "move")
        o += player(4.3, KB + 2.5, YOU, "us", lang)
        o += arrow(1.7, KT, 3.6, KB + 1.6, "ball", 0.05)
        o += bounce(3.6, KB + 1.6)
        o += bubble(1.7, KB + 2.6, ("Arrêt !", "Split step"), lang, LIME)
    elif i == 28:  # bloquer une accélération
        o += kitchen4(lang)
        o += arrow(4.5, KT + 0.1, 1.8, KB, "fast", 0.0, "#ff8a3d")
        o += label(4.3, NET + 0.9, ("Accélération", "Speed-up"), lang, 11, "#ffd9b8")
        o += arrow(1.4, KB - 0.1, 2.4, KT + 1.0, "ball", -0.3)
        o += bounce(2.4, KT + 1.0)
        o += label(2.0, KT + 0.4, ("Bloc court", "Short block"), lang, 11.5, LIME)
        o += bubble(CW / 2, KB + 2.6, ("Raquette devant, sans armer", "Paddle out front, no swing"), lang, LIME)
    elif i == 29:  # dink genoux fléchis
        o += kitchen4(lang)
        o += arrow(4.6, KT - 0.1, 1.9, KB - 0.7, "ball", 0.2)
        o += bounce(1.9, KB - 0.7)
        o += label(0.85, NET + 0.45, ("Balle basse", "Low ball"), lang, 11.5, LIME)
        o += arrow(1.5, KB + 0.1, 4.3, KT + 0.8, "ball", 0.2)
        o += bounce(4.3, KT + 0.8)
        o += bubble(CW / 2, KB + 2.6, ("Genoux fléchis, dos droit", "Bend your knees, back straight"), lang, LIME)
    elif i == 30:  # simple : passing le long de la ligne
        o += zone(4.6, 0.3, 5.6, 2.2, LIME, ("Cible", "Target"), lang, 0.3, at=(4.1, 0.75))
        o += player(3.05, KT - 0.4, OPP, "them", lang)
        o += player(5.3, CL + 0.6, YOU, "us", lang)
        o += arrow(5.3, CL + 0.2, 5.1, 1.4, "ball", 0.0)
        o += bounce(5.1, 1.4)
        o += arrow(3.05, KT - 0.1, 4.2, KT + 0.4, "move")
        o += label(4.2, NET + 1.6, ("Long de la ligne", "Down the line"), lang, 12, LIME)
        o += bubble(2.4, CL - 1.6, ("1 m à l'intérieur de la ligne", "1 m inside the line"), lang, LIME)
    elif i == 31:  # varier le rythme des dinks
        o += kitchen4(lang)
        o += arrow(1.5, KB - 0.1, 1.8, NET - 0.5, "ball", -0.25)
        o += bounce(1.8, NET - 0.5)
        o += label(0.9, NET - 0.9, ("Près du filet", "Close to the net"), lang, 11, LIME)
        o += arrow(1.6, KB - 0.1, 2.6, KT + 0.35, "ball", -0.2)
        o += bounce(2.6, KT + 0.35)
        o += label(3.75, KT + 0.2, ("Fond de cuisine", "Deep"), lang, 11, LIME)
        o += arrow(1.7, KB - 0.1, 3.5, NET - 1.2, "ball", -0.2)
        o += bounce(3.5, NET - 1.2)
        o += label(4.45, NET - 0.85, ("Au milieu", "Middle"), lang, 11, LIME)
        o += bubble(CW / 2, KB + 2.6, ("3 pareils, puis 1 différent", "3 the same, then 1 different"), lang, LIME)
    elif i == 32:  # service : position des pieds
        o += zone(3.05, CL + 0.05, CW, CL + 1.3, LIME, ("Pieds ici", "Feet here"), lang, 0.3, at=(5.3, CL + 0.75))
        o += [f'<line x1="{X(3.05)}" y1="{Y(CL)}" x2="{X(3.05)}" y2="{Y(CL + 1.35)}" stroke="#fff" stroke-width="2" stroke-dasharray="4 4"/>']
        o += player(3.9, CL + 0.55, YOU, "us", lang)
        o += player(1.5, -0.6, OPP, "them", lang)
        o += arrow(3.9, CL + 0.25, 1.5, 2.3, "ball", 0.12)
        o += bounce(1.5, 2.3)
        o += cross(5.6, CL)
        o += label(4.6, CL - 0.45, ("Pied sur la ligne = faute", "Foot on the line = fault"), lang, 11, "#ffd0d0")
    elif i == 33:  # simple : se replacer après chaque coup
        o += player(5.1, 0.6, OPP, "them", lang)
        o += arrow(5.5, CL - 0.3, 5.1, 1.0, "ball", 0.0)
        o += bounce(5.1, 1.0)
        o += player(5.5, CL - 0.1, "", "us", lang)
        o += arrow(5.2, CL - 0.15, 2.85, CL - 0.15, "move")
        o += player(2.6, CL - 0.15, YOU, "us", lang)
        o += arrow(4.9, 1.0, 0.8, CL - 2.2, "bad", 0.05, "#ffffff")
        o += arrow(5.2, 1.0, 5.3, CL - 2.6, "bad", 0.0, "#ffffff")
        o += label(1.4, NET + 1.5, ("Retours possibles", "Possible returns"), lang, 11, "#ffffff")
        o += bubble(CW / 2, CL - 1.3, ("Au milieu des retours possibles", "Middle of the possible returns"), lang, LIME)
    elif i == 37:  # contre-attaque au filet, devant soi
        o += kitchen4(lang)
        o += arrow(4.5, KT + 0.1, 2.0, KB - 1.0, "fast", 0.0, "#ff8a3d")
        o += label(4.25, NET + 0.75, ("Balle rapide", "Fast ball"), lang, 11, "#ffd9b8")
        o += zone(0.9, KB - 1.15, 2.4, KB - 0.35, LIME, None, lang, 0.3)
        o += label(3.35, KB - 0.5, ("Devant vous", "Out front"), lang, 10.5, LIME)
        o += arrow(1.6, KB - 1.0, 1.4, KT - 0.05, "fast", 0.0)
        o += bounce(1.4, KT - 0.05)
        o += label(2.95, KT + 0.65, ("Pieds, hanche", "Feet, hip"), lang, 11, LIME)
        o += bubble(CW / 2, KB + 2.6, ("Geste court, sans armer", "Short punch, no backswing"), lang, LIME)
    elif i == 38:  # poach en double
        o += kitchen4(lang)
        o += arrow(1.5, KT - 0.1, 3.5, KB - 0.35, "ball", 0.12)
        o += label(0.95, NET - 0.75, ("Balle haute", "High ball"), lang, 11, LIME)
        o += arrow(1.65, KB + 0.4, 3.0, KB + 0.4, "move")
        o += player(3.25, KB + 0.4, "", "us", lang)
        o += arrow(3.0, KB - 0.9, 2.85, KT - 0.05, "fast", 0.0)
        o += bounce(2.85, KT - 0.05)
        o += label(4.3, KT + 0.7, ("Volée vers le bas", "Volley down"), lang, 10.5, LIME)
        o += arrow(4.1, KB + 1.65, 2.0, KB + 1.65, "move")
        o += label(3.05, KB + 2.15, ("Il glisse", "Slides over"), lang, 11, "#ffffff")
        o += bubble(CW / 2, KB + 3.0, ("Vous traversez", "You cross"), lang, LIME)
    elif i == 39:  # tour de poteau
        o += player(4.6, KT - 0.4, OPP, "them", lang)
        o += arrow(4.4, KT - 0.1, 0.45, KB - 0.9, "ball", -0.12)
        o += bounce(0.45, KB - 0.9)
        o += arrow(0.45, KB - 0.9, -0.75, NET + 0.75, "bad", 0.0, "#ffffff")
        o += label(3.7, NET + 1.0, ("Dink très croisé", "Sharp cross-court dink"), lang, 11, "#ffffff")
        o += player(1.5, KB + 0.9, "", "us", lang)
        o += arrow(1.3, KB + 0.75, -0.75, NET + 1.15, "move")
        o += player(-0.85, NET + 1.25, YOU, "us", lang)
        o += arrow(-1.0, NET + 0.7, 0.7, KT - 1.4, "fast", 0.0)
        o += bounce(0.7, KT - 1.4)
        o += label(1.75, NET - 0.6, ("À côté du poteau", "Around the post"), lang, 11.5, LIME)
        o += bubble(CW / 2 + 0.6, KB + 2.8, ("Sous le haut du filet : permis", "Below the net top: allowed"), lang, LIME)
    elif i == 40:  # simple : profond au centre
        o += zone(2.05, 0.05, 4.05, 2.0, LIME, ("Cible", "Target"), lang, 0.3, at=(4.95, 1.0))
        o += player(3.05, -0.55, OPP, "them", lang)
        o += player(3.05, CL + 0.55, YOU, "us", lang)
        o += arrow(3.05, CL + 0.2, 3.05, 1.0, "ball", 0.08)
        o += bounce(3.05, 1.0)
        o += arrow(2.9, 0.0, 1.4, CL - 1.4, "bad", 0.0, "#ffffff")
        o += arrow(3.2, 0.0, 4.7, CL - 1.4, "bad", 0.0, "#ffffff")
        o += label(CW / 2, NET + 1.6, ("Moins d'angles", "Fewer angles"), lang, 11.5, "#ffffff")
        o += bubble(CW / 2, CL - 0.9, ("Profond, au centre", "Deep, to the middle"), lang, LIME)
    elif i == 41:  # tournoi : observer l'adversaire à l'échauffement
        o += player(1.5, KT - 0.4, "", "them", lang)
        o += player(4.6, KT - 0.4, "", "them", lang)
        o += player(1.5, KB + 0.4, YOU, "us", lang)
        o += player(4.6, KB + 0.4, PART, "us", lang)
        o += arrow(1.6, KB - 0.1, 2.9, NET - 0.6, "ball", -0.15)
        o += bounce(2.9, NET - 0.6)
        o += label(3.0, KT + 0.65, ("Dink revers", "Backhand dink"), lang, 10, LIME)
        o += arrow(1.35, KB - 0.1, 0.45, 1.0, "ball", -0.03)
        o += bounce(0.45, 1.0)
        o += label(1.2, 0.45, ("Balle haute", "High ball"), lang, 11, LIME)
        o += arrow(4.6, KB - 0.1, 5.6, 0.9, "ball", 0.04)
        o += bounce(5.6, 0.9)
        o += label(4.6, 0.35, ("Balle profonde", "Deep ball"), lang, 11, LIME)
        o += bubble(CW / 2, KB + 2.6, ("Une faiblesse par joueur", "One weakness per player"), lang, LIME)
    elif i == 42:  # simple : sur une balle courte, attaquer et monter
        o += player(2.0, -0.55, OPP, "them", lang)
        o += arrow(2.0, -0.2, 4.0, NET + 3.3, "ball", 0.1)
        o += bounce(4.0, NET + 3.3)
        o += label(2.0, NET + 3.5, ("Balle courte", "Short ball"), lang, 11, "#ffffff")
        o += player(4.4, CL + 0.55, YOU, "us", lang)
        o += arrow(4.4, CL + 0.2, 4.4, KB + 0.45, "move")
        o += arrow(4.3, NET + 2.6, 5.4, 1.0, "ball", 0.05)
        o += bounce(5.4, 1.0)
        o += label(3.6, 1.7, ("Approche profonde", "Deep approach"), lang, 11, LIME)
        o += bubble(CW / 2, CL - 0.9, ("Frappez en avançant, puis montez", "Hit on the move, then go up"), lang, LIME)
    elif i == 43:  # drive au 3e coup, puis drop au 5e
        o += zone(0, KT, CW, NET, LIME, None, lang, 0.25)
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(4.6, KT - 0.4, "", "them", lang)
        o += player(1.5, CL + 0.6, YOU, "us", lang)
        o += player(4.6, CL + 0.6, PART, "us", lang)
        o += arrow(1.5, CL + 0.2, 1.7, KT - 0.15, "fast", 0.0, "#ff8a3d")
        o += label(0.85, NET + 2.1, ("3 : drive", "3: drive"), lang, 11, "#ffd9b8")
        o += arrow(1.9, KT - 0.1, 2.6, CL - 1.6, "ball", -0.1, "#ffffff")
        o += bounce(2.6, CL - 1.6)
        o += label(4.5, CL - 2.4, ("Bloc plus lent", "Slower block"), lang, 11, "#ffffff")
        o += arrow(2.6, CL - 1.6, 3.4, 5.6, "ball", 0.25)
        o += bounce(3.4, 5.6)
        o += label(4.3, KT + 0.5, ("5 : drop", "5: drop"), lang, 11, LIME)
        o += bubble(CW / 2, CL - 0.6, ("Le drive prépare, le drop fait monter", "The drive sets up, the drop moves you in"), lang, LIME)
    elif i == 44:  # lire la raquette adverse au filet
        o += kitchen4(lang)
        o += arrow(1.5, KT - 0.1, 2.0, KB - 0.9, "ball", -0.25)
        o += bounce(2.0, KB - 0.9)
        o += arrow(4.6, KT - 0.1, 4.1, KB + 0.3, "fast", 0.0, "#ff8a3d")
        o += label(CW / 2, KT - 2.6, ("Raquette basse : dink", "Paddle low: dink"), lang, 11, LIME)
        o += label(CW / 2, KT - 1.7, ("Raquette en arrière : vite", "Paddle back: fast"), lang, 11, "#ffd9b8")
        o += bubble(CW / 2, KB + 2.6, ("La raquette, puis la balle", "The paddle, then the ball"), lang, LIME)
    elif i == 45:  # simple : varier la direction du service
        o += zone(0.15, 0.45, 1.25, 1.55, LIME, ("Extérieur", "Wide"), lang, 0.3, at=(0.75, 0.05))
        o += zone(1.85, 0.45, 2.95, 1.55, LIME, ("Centre", "Middle"), lang, 0.3, at=(3.95, 1.0))
        o += player(2.6, -0.55, OPP, "them", lang)
        o += player(4.6, CL + 0.55, YOU, "us", lang)
        o += arrow(4.5, CL + 0.2, 0.7, 1.0, "ball", -0.08)
        o += bounce(0.7, 1.0)
        o += arrow(4.6, CL + 0.2, 2.4, 1.0, "ball", 0.06)
        o += bounce(2.4, 1.0)
        o += bubble(CW / 2, CL - 0.9, ("Même profondeur, autre direction", "Same depth, new direction"), lang, LIME)
    elif i == 47:  # règles : balle sur la ligne, exception de la cuisine au service
        o += player(2.6, -0.6, OPP, "them", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += arrow(4.4, CL + 0.2, 0.9, 0.0, "ball", -0.06)
        o += bounce(0.9, 0.0)
        o += label(0.9, 0.75, ("Bonne", "Good"), lang, 12, LIME)
        o += arrow(4.6, CL + 0.2, 2.2, KT, "bad", 0.05)
        o += bounce(2.2, KT, "#FF6B5A")
        o += label(3.6, KT + 0.6, ("Faute", "Fault"), lang, 12, "#ffb3a8")
        o += bubble(CW / 2, CL - 1.6, ("Au service : cuisine = faute", "On the serve: kitchen = fault"), lang, LIME)
    elif i == 49:  # règles : deux rebonds
        o += player(2.4, -0.6, OPP, "them", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += arrow(4.6, CL + 0.2, 1.1, 1.5, "ball", 0.0)
        o += bounce(1.1, 1.5)
        o += label(1.1, 0.7, ("1er rebond", "1st bounce"), lang, 12, LIME)
        o += arrow(2.7, -0.2, 2.1, CL - 2.4, "ball", -0.06, "#ffffff")
        o += bounce(2.1, CL - 2.4)
        o += label(1.7, CL - 1.6, ("2e rebond", "2nd bounce"), lang, 12, LIME)
        o += bubble(CW / 2, NET + 0.1, ("Dès le 4e coup : volée permise", "From the 4th shot: volley OK"), lang, LIME)
    elif i == 50:  # dink croisé plutôt que droit
        o += kitchen4(lang)
        o += arrow(1.35, KB - 0.1, 1.2, KT + 1.45, "ball", -0.12, "#ffffff")
        o += bounce(1.2, KT + 1.45, "#ffffff")
        o += label(1.2, KT + 0.6, ("Droit", "Straight"), lang, 11, "#ffffff")
        o += arrow(1.7, KB - 0.1, 4.8, KT + 1.45, "ball", 0.08)
        o += bounce(4.8, KT + 1.45)
        o += label(4.8, KT + 0.6, ("Croisé", "Cross-court"), lang, 11, LIME)
        o += label(3.05, NET - 0.6, "86 cm", lang, 11.5, "#ffffff")
        o += label(6.2, NET + 0.7, "91 cm", lang, 11.5, "#ffffff")
        o += bubble(CW / 2, KB + 2.6, ("Filet plus bas, plus de place", "Lower net, more room"), lang, LIME)
    elif i == 52:  # laisser sortir une balle haute et longue
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(1.5, CL - 2.2, PART, "us", lang)
        o += player(4.9, CL - 2.2, YOU, "us", lang)
        o += arrow(1.7, KT - 0.1, 4.0, CL + 0.9, "fast", 0.0, "#ff8a3d")
        o += bounce(4.0, CL + 0.9)
        o += label(2.6, CL + 0.9, ("Dehors", "Out"), lang, 12, LIME)
        o += label(4.75, NET + 1.0, ("À hauteur d'épaule", "Shoulder high"), lang, 11, "#ffd9b8")
        o += bubble(1.5, CL - 3.4, ("« Laisse ! »", "“Leave it!”"), lang, "#fff")
        o += bubble(CW / 2, NET - 4.9, ("N'y touchez pas", "Don't touch it"), lang, LIME)
    elif i == 53:  # double : la balle du milieu au coup droit
        o += player(1.5, KT - 0.4, "", "them", lang)
        o += player(4.6, KT - 0.4, OPP, "them", lang)
        o += player(1.3, KB + 0.5, YOU, "us", lang)
        o += player(4.8, KB + 0.5, PART, "us", lang)
        o += arrow(4.4, KT - 0.1, 3.0, KB - 0.6, "ball", 0.1)
        o += bounce(3.0, KB - 0.6)
        o += arrow(1.85, KB + 0.4, 2.65, KB + 0.1, "move")
        o += bubble(1.3, KB + 2.4, ("« Moi ! »", "“Mine!”"), lang, LIME)
        o += bubble(CW / 2, KB + 3.5, ("Coup droit au milieu", "Forehand in the middle"), lang, "#fff")
    elif i == 57:  # avancé : le dink lifté
        o += kitchen4(lang)
        o += arrow(1.7, KB - 0.1, 4.2, KT + 0.7, "ball", -0.3)
        o += bounce(4.2, KT + 0.7)
        o += label(4.6, NET + 1.3, ("Passe plus haut", "Clears the net"), lang, 11, LIME)
        o += label(5.3, KT + 0.75, ("Plonge", "Dips"), lang, 11, LIME)
        o += bubble(CW / 2, KB + 2.6, ("Brossez de bas en haut", "Brush low to high"), lang, LIME)
    elif i == 58:  # technique : smash vers le bas sur une balle haute
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(4.6, KT - 0.4, "", "them", lang)
        o += player(4.6, KB + 0.4, PART, "us", lang)
        o += player(1.6, KB + 1.6, YOU, "us", lang)
        o += arrow(1.4, KB + 0.4, 1.6, KB + 1.2, "move")
        o += arrow(4.4, KT - 0.1, 1.8, KB + 1.3, "ball", -0.25, "#ffffff")
        o += label(0.9, NET + 0.9, ("Balle haute", "High ball"), lang, 11, "#ffffff")
        o += arrow(1.8, KB + 1.2, 3.05, KT - 0.5, "fast", 0.0)
        o += bounce(3.05, KT - 0.5)
        o += label(3.05, KT - 1.6, ("Entre les deux", "Between them"), lang, 11, LIME)
        o += bubble(CW / 2, KB + 3.4, ("Vers le bas, sans forcer", "Down, no need to force it"), lang, LIME)
    elif i == 60:  # technique : drive de fond, contact devant soi
        o += zone(0, 0, CW, 2.0, LIME, ("2 derniers mètres", "Last 2 meters"), lang, 0.3, at=(5.1, 1.0))
        o += player(2.9, -0.6, OPP, "them", lang)
        o += player(2.6, CL - 0.6, YOU, "us", lang)
        o += arrow(2.9, -0.2, 3.4, CL - 3.0, "ball", 0.0, "#ffffff")
        o += bounce(3.4, CL - 3.0)
        o += arrow(3.0, CL - 1.5, 1.6, 1.0, "fast", 0.0)
        o += bounce(1.6, 1.0)
        o += arrow(1.7, CL - 0.6, 1.7, CL - 2.0, "move")
        o += bubble(CW / 2, KB - 0.6, ("Contact devant vous", "Contact out in front"), lang, LIME)
    elif i == 61:  # règles : service qui touche le filet
        o += player(1.5, -0.6, OPP, "them", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += arrow(4.4, CL + 0.2, 1.9, NET, "ball", 0.0)
        o += arrow(1.9, NET, 1.0, 2.4, "ball", 0.0)
        o += bounce(1.0, 2.4)
        o += label(1.4, 1.5, ("Zone de service : bon", "Service court: good"), lang, 12, LIME)
        o += arrow(4.7, CL + 0.2, 3.3, NET, "bad", 0.0)
        o += arrow(3.3, NET, 2.7, NET - 1.1, "bad", 0.0)
        o += bounce(2.7, NET - 1.1, "#FF6B5A")
        o += label(4.6, NET - 1.1, ("Cuisine : faute", "Kitchen: fault"), lang, 12, "#ffb3a8")
        o += bubble(2.3, KB + 2.4, ("Plus de let : jouez !", "No let: play on!"), lang, LIME)
    elif i == 62:  # double : le switch sur un lob
        o += player(1.5, KT - 0.4, OPP, "them", lang)
        o += player(4.6, KT - 0.4, "", "them", lang)
        o += arrow(1.7, KT - 0.1, 4.9, CL - 1.0, "ball", -0.12)
        o += player(1.5, KB + 0.4, YOU, "us", lang)
        o += player(4.6, KB + 0.4, PART, "us", lang)
        o += bounce(4.9, CL - 1.0)
        o += arrow(1.7, KB + 1.6, 4.3, CL - 1.2, "move", 0.1)
        o += arrow(4.0, KB + 0.4, 2.3, KB + 0.4, "move")
        o += bubble(1.6, CL - 0.7, ("« Switch ! »", "“Switch!”"), lang, LIME)
    elif i == 63:  # avancé : la volée roulée
        o += kitchen4(lang)
        o += arrow(4.4, KT, 1.9, KB, "ball", 0.12, "#ffffff")
        o += arrow(1.4, KB - 0.1, 1.5, KT + 0.15, "ball", -0.14)
        o += bounce(1.5, KT + 0.15)
        o += label(2.9, KT + 0.35, ("À ses pieds", "At the feet"), lang, 11, LIME)
        o += label(4.7, NET + 0.9, ("À hauteur du filet", "Net height"), lang, 11, "#ffffff")
        o += bubble(CW / 2, KB + 2.6, ("Brossez vers le haut, geste court", "Brush up, short swing"), lang, LIME)
    elif i == 65:  # stratégie : contre les frappeurs
        o += player(4.6, -0.6, ("Frappeur", "Banger"), "them", lang)
        o += player(1.5, -0.6, "", "them", lang)
        o += player(1.5, KB + 0.4, YOU, "us", lang)
        o += player(4.6, KB + 0.4, PART, "us", lang)
        o += arrow(4.4, -0.2, 1.8, KB, "fast", 0.0, "#ff8a3d")
        o += arrow(1.4, KB - 0.1, 1.0, NET - 1.0, "ball", -0.15)
        o += bounce(1.0, NET - 1.0)
        o += label(1.4, KT - 0.5, ("Balle amortie", "Soft ball"), lang, 11.5, LIME)
        o += bubble(CW / 2, KB + 2.6, ("Bloquez, ne frappez pas", "Block, don't swing"), lang, LIME)
    elif i == 67:  # retour croisé en double
        o += zone(0.1, 0.1, 2.95, 2.0, LIME, ("Profond", "Deep"), lang, 0.3, at=(2.2, 1.65))
        o += player(1.5, -0.6, ("Serveur", "Server"), "them", lang)
        o += player(4.6, -0.6, "", "them", lang)
        o += player(1.5, KB + 0.4, PART, "us", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += arrow(4.4, CL + 0.2, 1.0, 1.0, "ball", -0.04)
        o += bounce(1.0, 1.0)
        o += arrow(5.2, CL - 0.1, 5.2, KB + 0.6, "move")
        o += label(4.6, NET - 1.5, ("Filet plus bas au centre", "Net is lower here"), lang, 11, "#ffffff")
        o += bubble(1.95, CL - 1.4, ("Le temps de monter", "Time to move up"), lang, LIME)
    elif i == 68:  # technique : revers à deux mains au filet
        o += kitchen4(lang)
        o += arrow(4.4, KT, 1.1, KB, "fast", 0.0, "#ff8a3d")
        o += arrow(1.2, KB - 0.2, 1.7, NET - 1.0, "ball", -0.15)
        o += bounce(1.7, NET - 1.0)
        o += label(4.6, NET + 0.9, ("Balle rapide", "Fast ball"), lang, 11, "#ffd9b8")
        o += label(0.8, KB + 2.0, ("Côté revers", "Backhand"), lang, 11, LIME)
        o += bubble(CW / 2, KB + 3.2, ("Deux mains, geste court", "Two hands, short swing"), lang, LIME)
    elif i == 71:  # service sur le revers du receveur (droitier)
        o += zone(1.85, 0.3, 2.95, 1.7, LIME, ("Son revers", "Backhand"), lang, 0.3, at=(4.1, 1.0))
        o += player(1.4, -0.6, OPP, "them", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += arrow(4.6, CL + 0.2, 2.4, 0.9, "ball", 0.05)
        o += bounce(2.4, 0.9)
        o += arrow(1.9, -0.1, 1.4, KB + 1.0, "ball", -0.05, "#ffffff")
        o += bounce(1.4, KB + 1.0, "#ffffff")
        o += label(1.4, KB + 1.9, ("Retour plus court", "Shorter return"), lang, 11, "#ffffff")
        o += bubble(CW / 2, CL - 1.2, ("Service profond sur le revers", "Deep serve to the backhand"), lang, LIME)
    elif i == 72:  # répondre au drop par un dink
        o += player(1.5, -0.6, "", "them", lang)
        o += player(4.6, -0.6, OPP, "them", lang)
        o += player(1.5, KB + 0.4, YOU, "us", lang)
        o += player(4.6, KB + 0.4, PART, "us", lang)
        o += arrow(4.5, -0.2, 2.2, NET + 1.1, "ball", 0.08, "#ffffff")
        o += bounce(2.2, NET + 1.1, "#ffffff")
        o += arrow(1.8, KB - 0.1, 4.8, NET - 1.1, "ball", 0.1)
        o += bounce(4.8, NET - 1.1)
        o += label(4.9, KT - 0.5, ("Dink croisé", "Cross-court dink"), lang, 11, LIME)
        o += arrow(1.3, KB - 0.1, 0.8, NET + 0.25, "bad", 0.0)
        o += cross(0.8, NET + 0.1)
        o += label(0.75, NET - 0.9, ("Frappe : faute", "Drive: fault"), lang, 11, "#ffb3a8")
        o += bubble(CW / 2, KB + 2.6, ("Un dink, pas une frappe", "A dink, not a drive"), lang, LIME)
    elif i == 77:  # avancé : cacher la direction des volées
        o += kitchen4(lang)
        o += arrow(1.4, KB - 0.1, 1.1, KT + 0.2, "fast", 0.0)
        o += arrow(1.7, KB - 0.1, 4.3, KT + 0.2, "fast", 0.0)
        o += label(1.1, NET + 0.9, ("Droite", "Straight"), lang, 11, LIME)
        o += label(4.2, NET + 0.9, ("Croisée", "Cross-court"), lang, 11, LIME)
        o += bubble(CW / 2, KB + 2.6, ("Même préparation pour les deux", "Same setup for both"), lang, LIME)
    elif i == 78:  # extérieur : soleil bas dans le dos
        import math
        sx, sy = X(5.3), Y(CL + 0.95)
        for k in range(12):
            a = math.pi * k / 6
            o.append(f'<line x1="{sx+20*math.cos(a):.1f}" y1="{sy+20*math.sin(a):.1f}" x2="{sx+27*math.cos(a):.1f}" y2="{sy+27*math.sin(a):.1f}" stroke="#ffc83d" stroke-width="4" stroke-linecap="round"/>')
        o.append(f'<circle cx="{sx}" cy="{sy}" r="16" fill="#ffc83d" stroke="{INK}" stroke-width="2.5"/>')
        o += player(1.5, 1.6, OPP, "them", lang)
        o += player(4.6, 1.6, "", "them", lang)
        o += player(1.5, KB + 0.4, YOU, "us", lang)
        o += player(4.6, KB + 0.4, PART, "us", lang)
        o += arrow(1.6, KB, 3.1, 0.6, "ball", 0.16)
        o += bounce(3.1, 0.6)
        o += label(4.6, 2.9, ("Ébloui", "Blinded"), lang, 11.5, "#ffc83d")
        o += bubble(CW / 2, CL - 1.4, ("Le soleil dans votre dos", "The sun behind you"), lang, LIME)
    elif i == 80:  # double : jouer sur le joueur froid
        o += player(1.5, KT - 0.4, ("A tout joué", "Hit every ball"), "them", lang)
        o += player(4.6, KT - 0.4, ("Joueur froid", "Cold player"), "them", lang)
        o += player(1.5, KB + 0.4, YOU, "us", lang)
        o += player(4.6, KB + 0.4, PART, "us", lang)
        o += arrow(1.25, KT, 1.25, KB - 0.7, "ball", 0.1, "#ffffff")
        o += arrow(1.7, KB - 0.1, 4.4, KT + 0.5, "ball", 0.08)
        o += bounce(4.4, KT + 0.5)
        o += label(4.8, NET + 0.8, ("Dans les pieds", "At the feet"), lang, 11, LIME)
        o += bubble(CW / 2, KB + 2.6, ("Il a moins joué : visez-le", "Fewer touches: aim there"), lang, LIME)
    elif i == 81:  # défendre un smash
        o += player(1.5, KT - 0.4, "", "them", lang)
        o += player(4.6, KT - 0.4, OPP, "them", lang)
        o += player(1.6, KB + 1.9, YOU, "us", lang)
        o += player(4.6, KB + 1.9, PART, "us", lang)
        o += arrow(4.4, KT, 2.0, KB + 1.4, "fast", 0.0, "#ff8a3d")
        o += label(4.6, NET + 1.0, ("Smash", "Smash"), lang, 11, "#ffd9b8")
        o += arrow(0.7, KB + 0.2, 0.7, KB + 1.8, "move")
        o += arrow(1.6, KB + 1.3, 1.6, NET - 1.0, "ball", -0.1)
        o += bounce(1.6, NET - 1.0)
        o += label(2.6, NET - 1.4, ("Reset", "Reset"), lang, 11, LIME)
        o += bubble(CW / 2, KB + 3.8, ("Reculez d'un pas ou deux", "Step back once or twice"), lang, LIME)
    elif i == 84:  # avancé : flick de revers
        o += kitchen4(lang)
        o += arrow(4.4, KT, 1.0, KB - 0.5, "ball", 0.1, "#ffffff")
        o += arrow(1.0, KB - 0.6, 1.3, KT, "fast", 0.0)
        o += label(0.0, NET - 0.7, ("Vers le corps", "At the body"), lang, 11, LIME)
        o += label(4.6, NET + 0.9, ("Dink trop haut", "Dink too high"), lang, 11, "#ffffff")
        o += bubble(CW / 2, KB + 2.6, ("Roulez l'avant-bras, geste bref", "Roll the forearm, short move"), lang, LIME)
    elif i == 86:  # point important : service sûr
        o += zone(0.5, 0.5, 2.6, 2.6, LIME, ("Zone sûre", "Safe target"), lang, 0.3, at=(0.4, 2.95))
        o += player(1.5, -0.6, OPP, "them", lang)
        o += player(4.6, CL + 0.6, YOU, "us", lang)
        o += arrow(4.5, CL + 0.2, 1.6, 1.4, "ball", -0.05)
        o += bounce(1.6, 1.4)
        o += arrow(4.8, CL + 0.2, 3.0, -0.3, "bad", 0.0)
        o += cross(2.95, -0.45)
        o += label(4.6, -0.45, ("Trop risqué", "Too risky"), lang, 11, "#ffb3a8")
        o += bubble(CW / 2, KB + 1.5, ("Pas de deuxième service", "No second serve"), lang, LIME)
    else:
        return None
    return o


# ---- tips that are not about a court position ---------------------------------

def balls(lang):
    t = (("Intérieur", "Extérieur", "gros trous, souple", "40 petits trous, dure") if lang == "fr"
         else ("Indoor", "Outdoor", "big holes, softer", "40 small holes, harder"))
    if lang == "es":
        t = tuple(ES.get(x, x) for x in t)
    o = [f'<rect x="0" y="0" width="{W}" height="300" rx="18" fill="{BLUE}"/>']
    import math
    for cx, col, n, r, name, sub in ((W * 0.28, "#ffb347", 26, 9, t[0], t[2]), (W * 0.72, LIME, 40, 5.5, t[1], t[3])):
        o.append(f'<circle cx="{cx}" cy="130" r="62" fill="{col}" stroke="#0f1c2e" stroke-width="3"/>')
        k = 0
        for ring, cnt in ((0, 1), (24, 8), (46, max(n - 9, 8))):
            for j in range(cnt):
                if k >= n:
                    break
                a = 2 * math.pi * j / cnt
                if ring == 46 and abs(math.sin(a)) > 0.95:
                    continue
                o.append(f'<circle cx="{cx + ring*math.cos(a):.1f}" cy="{130 + ring*0.8*math.sin(a):.1f}" r="{r}" fill="#0f1c2e" fill-opacity=".55"/>')
                k += 1
        o.append(f'<text x="{cx}" y="228" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">{name}</text>')
        o.append(f'<text x="{cx}" y="250" text-anchor="middle" font-size="11" fill="#dbe6ff">{sub}</text>')
    return o, 300


def grip(lang):
    t = ("Prise marteau", "la tranche face à la cible", "coup droit, revers, volée") if lang == "fr" else ("Hammer grip", "edge pointing at the target", "forehand, backhand, volley")
    if lang == "es":
        t = tuple(ES.get(x, x) for x in t)
    o = [f'<rect x="0" y="0" width="{W}" height="320" rx="18" fill="{BLUE}"/>',
         # paddle seen from the edge, like a hammer
         f'<rect x="{W/2-9}" y="40" width="18" height="150" rx="9" fill="{LIME}" stroke="#0f1c2e" stroke-width="3"/>',
         f'<rect x="{W/2-11}" y="190" width="22" height="80" rx="8" fill="#0f1c2e"/>',
         # hand
         f'<path d="M{W/2-34} 200 q-6 30 6 58 h56 q12-28 6-58 q-8-12-20-4 q-6-12-16-4 q-8-10-18 0 q-10-6-14 8z" fill="#f2c9a0" stroke="#0f1c2e" stroke-width="2.5"/>',
         f'<path d="M{W/2-8} 202 l8 18 l8 -18" stroke="#0f1c2e" stroke-width="3" fill="none"/>',
         f'<text x="{W/2}" y="26" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">{t[0]}</text>',
         f'<text x="{W/2}" y="292" text-anchor="middle" font-size="12" fill="#fff">{t[1]}</text>',
         f'<text x="{W/2}" y="310" text-anchor="middle" font-size="11" fill="#dbe6ff">{t[2]}</text>']
    return o, 320


def weight(lang):
    t = ("Débutant", "Joueur confirmé", "pardonne, protège le coude", "plus de puissance") if lang == "fr" else ("Beginner", "Experienced", "forgiving, easy on the elbow", "more power")
    if lang == "es":
        t = tuple(ES.get(x, x) for x in t)
    o = [f'<rect x="0" y="0" width="{W}" height="300" rx="18" fill="{BLUE}"/>']
    for cx, g, name, sub, col, big in ((W * 0.28, "200–230 g", t[0], t[2], LIME, False), (W * 0.72, "230–250 g", t[1], t[3], "#ffffff", True)):
        w = 66 if not big else 74
        o.append(f'<rect x="{cx-w/2}" y="50" width="{w}" height="{w*1.2}" rx="{w/2.4}" fill="{col}" stroke="#0f1c2e" stroke-width="3"/>')
        o.append(f'<rect x="{cx-8}" y="{50+w*1.2-4}" width="16" height="56" rx="6" fill="#0f1c2e"/>')
        o.append(f'<text x="{cx}" y="{50+w*0.65}" text-anchor="middle" font-size="11" font-weight="800" fill="#0f1c2e">{g}</text>')
        o.append(f'<text x="{cx}" y="236" text-anchor="middle" font-size="16" font-weight="800" fill="#fff">{name}</text>')
        o.append(f'<text x="{cx}" y="256" text-anchor="middle" font-size="11" fill="#dbe6ff">{sub}</text>')
    return o, 300


def dupr(lang):
    t = [tr(x, lang) for x in (("Victoire large contre plus faible", "Easy win vs weaker"), ("Défaite serrée contre plus fort", "Close loss vs stronger"),
                                ("le niveau bouge peu", "rating barely moves"), ("le niveau peut monter", "rating can go up"), ("Jouez des matchs serrés", "Play close matches"))]
    o = [f'<rect x="0" y="0" width="{W}" height="320" rx="18" fill="{BLUE}"/>',
         f'<text x="{W/2}" y="34" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">DUPR</text>']
    for cx, score, name, sub, up in ((W * 0.27, "11 – 2", t[0], t[2], False), (W * 0.73, "9 – 11", t[1], t[3], True)):
        o.append(f'<rect x="{cx-58}" y="58" width="116" height="70" rx="14" fill="#ffffff" stroke="#0f1c2e" stroke-width="3"/>')
        o.append(f'<text x="{cx}" y="106" text-anchor="middle" font-size="26" font-weight="800" fill="#0f1c2e">{score}</text>')
        if up:
            o.append(f'<path d="M{cx} 150 l22 30 h-12 v34 h-20 v-34 h-12z" fill="{LIME}" stroke="#0f1c2e" stroke-width="2.5"/>')
        else:
            o.append(f'<rect x="{cx-26}" y="176" width="52" height="14" rx="7" fill="#dbe6ff" stroke="#0f1c2e" stroke-width="2.5"/>')
        a, b = name.rsplit(" ", 2)[0], " ".join(name.rsplit(" ", 2)[1:])
        o.append(f'<text x="{cx}" y="232" text-anchor="middle" font-size="12" font-weight="800" fill="#fff">{esc(a)}</text>')
        o.append(f'<text x="{cx}" y="247" text-anchor="middle" font-size="12" font-weight="800" fill="#fff">{esc(b)}</text>')
        o.append(f'<text x="{cx}" y="266" text-anchor="middle" font-size="11" fill="#dbe6ff">{esc(sub)}</text>')
    o.append(f'<text x="{W/2}" y="300" text-anchor="middle" font-size="13" font-weight="800" fill="{LIME}">{esc(t[4])}</text>')
    return o, 320


def routine(lang):
    steps = [tr(x, lang) for x in (("Se retourner", "Turn around"), ("Souffler une fois, lentement", "One slow breath"),
                                    ("Regarder sa raquette", "Look at your paddle"), ("Une consigne : « au fond »", "One cue: “deep”"))]
    title = tr(("5 secondes après une faute", "5 seconds after an error"), lang)
    o = [f'<rect x="0" y="0" width="{W}" height="330" rx="18" fill="{BLUE}"/>',
         f'<text x="{W/2}" y="36" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">{esc(title)}</text>']
    for k, st in enumerate(steps):
        y = 62 + k * 64
        o.append(f'<rect x="26" y="{y}" width="{W-52}" height="50" rx="14" fill="#ffffff" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<circle cx="56" cy="{y+25}" r="16" fill="{LIME}" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<text x="56" y="{y+31}" text-anchor="middle" font-size="16" font-weight="800" fill="#0f1c2e">{k+1}</text>')
        o.append(f'<text x="84" y="{y+30}" font-size="13.5" font-weight="800" fill="#0f1c2e">{esc(st)}</text>')
    return o, 330


def poules(lang):
    t = [tr(x, lang) for x in (("Poules : chaque point compte", "Pool play: every point counts"), ("Perdu 11 – 9", "Lost 11 – 9"), ("Perdu 11 – 2", "Lost 11 – 2"),
                                ("différence", "differential"), ("Égalité ? Souvent la différence", "Tied? Often the differential"))]
    o = [f'<rect x="0" y="0" width="{W}" height="320" rx="18" fill="{BLUE}"/>',
         f'<text x="{W/2}" y="36" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">{esc(t[0])}</text>']
    for cx, sc, diff, good in ((W * 0.27, t[1], "−2", True), (W * 0.73, t[2], "−9", False)):
        o.append(f'<rect x="{cx-62}" y="64" width="124" height="70" rx="14" fill="#ffffff" stroke="#0f1c2e" stroke-width="3"/>')
        o.append(f'<text x="{cx}" y="107" text-anchor="middle" font-size="19" font-weight="800" fill="#0f1c2e">{esc(sc)}</text>')
        col = LIME if good else "#ff8a8a"
        o.append(f'<circle cx="{cx}" cy="190" r="36" fill="{col}" stroke="#0f1c2e" stroke-width="3"/>')
        o.append(f'<text x="{cx}" y="199" text-anchor="middle" font-size="24" font-weight="800" fill="#0f1c2e">{diff}</text>')
        o.append(f'<text x="{cx}" y="248" text-anchor="middle" font-size="11.5" fill="#dbe6ff">{esc(t[3])}</text>')
    o.append(f'<text x="{W/2}" y="295" text-anchor="middle" font-size="13" font-weight="800" fill="{LIME}">{esc(t[4])}</text>')
    return o, 320


def _card(h, title):
    return [f'<rect x="0" y="0" width="{W}" height="{h}" rx="18" fill="{BLUE}"/>',
            f'<text x="{W/2}" y="36" text-anchor="middle" font-size="16" font-weight="800" fill="#fff">{esc(title)}</text>']


def _steps(lang, title, steps):
    """Fiche en 4 étapes numérotées, même présentation que routine."""
    o = _card(330, tr(title, lang))
    for k, st in enumerate(steps):
        y = 62 + k * 64
        o.append(f'<rect x="26" y="{y}" width="{W-52}" height="50" rx="14" fill="#ffffff" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<circle cx="56" cy="{y+25}" r="16" fill="{LIME}" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<text x="56" y="{y+31}" text-anchor="middle" font-size="16" font-weight="800" fill="#0f1c2e">{k+1}</text>')
        o.append(f'<text x="82" y="{y+30}" font-size="13" font-weight="800" fill="#0f1c2e">{esc(tr(st, lang))}</text>')
    return o, 330


def temps_mort(lang):
    return _steps(lang, ("3 points perdus de suite ?", "3 points lost in a row?"),
                  (("Demandez un temps mort", "Call a time-out"), ("Ne refaites pas les points", "Don't replay the points"),
                   ("Changez une seule chose", "Change just one thing"), ("Reprenez votre routine", "Back to your routine")))


def froid(lang):
    return _steps(lang, ("Par temps froid", "Cold weather"),
                  (("10 min d'échauffement", "10-minute warm-up"), ("D'abord des dinks lents", "Slow dinks first"),
                   ("Une couche au début", "Keep a layer on at first"), ("Une balle de rechange", "A spare ball in the bag")))


def cadeau(lang):
    t = [tr(x, lang) for x in (("Le kit pour débuter", "The starter kit"), ("2 raquettes, poids moyen", "2 mid-weight paddles"), ("3 ou 4 balles adaptées", "3 or 4 suitable balls"),
                                ("Un sac ou une housse", "A bag or a cover"), ("Et une séance découverte en club", "And a try-out session at a club"))]
    o = _card(330, t[0])
    for k in (1, 2, 3):
        y = 56 + (k - 1) * 78
        o.append(f'<rect x="20" y="{y}" width="{W-40}" height="66" rx="14" fill="#ffffff" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<text x="98" y="{y+38}" font-size="12" font-weight="800" fill="#0f1c2e">{esc(t[k])}</text>')
    for cx, col in ((45, LIME), (72, "#F97316")):
        o.append(f'<rect x="{cx-4}" y="90" width="8" height="24" rx="3.5" fill="#0f1c2e"/>')
        o.append(f'<rect x="{cx-11}" y="63" width="22" height="31" rx="9" fill="{col}" stroke="#0f1c2e" stroke-width="2.5"/>')
    for cx, cy in ((45, 157), (71, 157), (58, 178)):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="10.5" fill="{LIME}" stroke="#0f1c2e" stroke-width="2.5"/>')
        for dx, dy in ((-4, -3), (4, -3), (0, 4)):
            o.append(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="1.7" fill="#0f1c2e"/>')
    o.append(f'<path d="M48 236 v-6 q0-9 10-9 q10 0 10 9 v6" fill="none" stroke="#0f1c2e" stroke-width="3"/>')
    o.append(f'<rect x="36" y="234" width="44" height="32" rx="7" fill="#F97316" stroke="#0f1c2e" stroke-width="2.5"/>')
    o.append(f'<text x="{W/2}" y="310" text-anchor="middle" font-size="12.5" font-weight="800" fill="{LIME}">{esc(t[4])}</text>')
    return o, 330


def gourde(lang):
    t = [tr(x, lang) for x in (("Buvez avant d'avoir soif", "Drink before you are thirsty"), ("Match 1", "Match 1"), ("Match 2", "Match 2"), ("Match 3", "Match 3"),
                                ("quelques gorgées", "a few sips"), ("La gourde au bord du terrain", "Bottle at the side of the court"))]
    o = _card(330, t[0])
    o.append('<rect x="54" y="66" width="28" height="22" rx="5" fill="#0f1c2e"/>')
    o.append('<rect x="36" y="86" width="64" height="190" rx="18" fill="#ffffff" stroke="#0f1c2e" stroke-width="3"/>')
    o.append('<path d="M40 150 q14-9 28 0 t28 0 v108 q0 14-14 14 h-28 q-14 0-14-14z" fill="#8fd0ff"/>')
    for k in range(3):
        y = 66 + k * 74
        o.append(f'<rect x="126" y="{y}" width="148" height="34" rx="10" fill="#ffffff" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<text x="200" y="{y+22}" text-anchor="middle" font-size="13.5" font-weight="800" fill="#0f1c2e">{esc(t[k+1])}</text>')
        o.append(f'<path d="M142 {y+40} q-9 12 0 18 q9-6 0-18z" fill="#8fd0ff" stroke="#0f1c2e" stroke-width="1.5"/>')
        o.append(f'<text x="158" y="{y+56}" font-size="12" font-weight="700" fill="#fff">{esc(t[4])}</text>')
    o.append(f'<text x="{W/2}" y="310" text-anchor="middle" font-size="13" font-weight="800" fill="{LIME}">{esc(t[5])}</text>')
    return o, 330


def objectif(lang):
    t = [tr(x, lang) for x in (("Un objectif, avec un chiffre", "One goal, with a number"), ("« Mieux jouer »", "“Play better”"),
                                ("7 troisièmes coups sur 10", "7 third shots out of 10"), ("Mesurez-le à la prochaine séance", "Measure it at your next session"))]
    o = _card(320, t[0])
    o.append(f'<rect x="62" y="58" width="{W-124}" height="42" rx="14" fill="#dbe6ff" stroke="#0f1c2e" stroke-width="2.5"/>')
    o.append(f'<text x="{W/2}" y="84" text-anchor="middle" font-size="14" font-weight="800" fill="#0f1c2e">{esc(t[1])}</text>')
    o.append(f'<circle cx="{W-62}" cy="60" r="15" fill="#ffffff" stroke="#0f1c2e" stroke-width="2.5"/>')
    o.append(f'<path d="M{W-68} 54 l12 12 m0 -12 l-12 12" stroke="#e0402f" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<rect x="26" y="124" width="{W-52}" height="140" rx="14" fill="#ffffff" stroke="#0f1c2e" stroke-width="2.5"/>')
    o.append(f'<text x="{W/2}" y="152" text-anchor="middle" font-size="14" font-weight="800" fill="#0f1c2e">{esc(t[2])}</text>')
    for k in range(10):
        cx, cy = W / 2 + (k % 5 - 2) * 42, 184 + (k // 5) * 42
        o.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="{LIME if k < 7 else "#e3e8ef"}" stroke="#0f1c2e" stroke-width="2.5"/>')
        if k < 7:
            o.append(f'<path d="M{cx-6} {cy} l4.5 5 l8 -10" fill="none" stroke="#0f1c2e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<text x="{W/2}" y="298" text-anchor="middle" font-size="12.5" font-weight="800" fill="{LIME}">{esc(t[3])}</text>')
    return o, 320


def carnet(lang):
    t = [tr(x, lang) for x in (("Mon carnet de jeu", "My play journal"), ("Ce qui a marché", "What worked"), ("Ce qui m'a coûté des points", "What cost me points"),
                                ("Une chose à travailler", "One thing to work on"), ("3 lignes après chaque séance", "3 lines after each session"))]
    o = _card(330, t[0])
    o.append(f'<rect x="30" y="58" width="{W-56}" height="222" rx="12" fill="#ffffff" stroke="#0f1c2e" stroke-width="3"/>')
    for k in range(6):
        o.append(f'<circle cx="30" cy="{84+k*34}" r="6" fill="{BLUE}" stroke="#0f1c2e" stroke-width="2.5"/>')
    for k, (sign, col) in enumerate((("+", LIME), ("−", "#ff9c8f"), ("→", "#8fd0ff"))):
        y = 96 + k * 68
        o.append(f'<circle cx="64" cy="{y}" r="15" fill="{col}" stroke="#0f1c2e" stroke-width="2.5"/>')
        d = {"+": f"M57 {y}h14M64 {y-7}v14", "−": f"M57 {y}h14", "→": f"M56 {y}h14M65 {y-6}l6 6l-6 6"}[sign]
        o.append(f'<path d="{d}" fill="none" stroke="#0f1c2e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<text x="86" y="{y+4}" font-size="12" font-weight="800" fill="#0f1c2e">{esc(t[k+1])}</text>')
        o.append(f'<line x1="86" y1="{y+24}" x2="{W-42}" y2="{y+24}" stroke="#9fb3d1" stroke-width="2" stroke-dasharray="3 4"/>')
    o.append(f'<text x="{W/2}" y="310" text-anchor="middle" font-size="13" font-weight="800" fill="{LIME}">{esc(t[4])}</text>')
    return o, 330


def reprise(lang):
    return _steps(lang, ("Reprise en douceur", "Easing back in"),
                  (("Longs échanges et dinks", "Long rallies and dinks"), ("20 min sans compter", "20 min without scoring"),
                   ("Semaine 2 : accélérez", "Week 2: speed up"), ("Une douleur ? On arrête", "Any pain? Stop")))


def surgrip(lang):
    return _steps(lang, ("Changer son surgrip", "Changing your overgrip"),
                  (("Lisse et brillant ? Usé", "Smooth, shiny? Worn out"), ("Enroulez en chevauchant", "Wrap with an overlap"),
                   ("Gardez la même tension", "Keep an even tension"), ("Fixez avec le ruban", "Secure it with the tape")))


def coup_de_chance(lang):
    return _steps(lang, ("La balle a roulé sur la bande ?", "Net cord against you?"),
                  (("Un mot au partenaire", "A word to your partner"), ("On se replace lentement", "Walk back slowly"),
                   ("Sa routine habituelle", "Your usual routine"), ("On joue le point suivant", "Play the next point")))


def etirements(lang):
    return _steps(lang, ("5 minutes, sans forcer", "5 minutes, no forcing"),
                  (("Mollets, contre un mur", "Calves, against a wall"), ("Avant-bras et poignets", "Forearms and wrists"),
                   ("Épaules, 20 secondes", "Shoulders, 20 seconds"), ("Le dos, en douceur", "Back, gently")))


def semaine_tournoi(lang):
    return _steps(lang, ("La semaine du tournoi", "Tournament week"),
                  (("Dernière séance normale", "One last normal session"), ("Puis deux fois plus court", "Then half as long"),
                   ("La veille : léger ou rien", "Day before: light or off"), ("Jour J : vous êtes frais", "Match day: you are fresh")))


def matin_tournoi(lang):
    return _steps(lang, ("Arrivez 45 minutes avant", "Arrive 45 minutes early"),
                  (("Déplacements", "Footwork"), ("Dinks", "Dinks"), ("Volées", "Volleys"), ("Services", "Serves")))


def avant_bras(lang):
    return _steps(lang, ("Avant-bras, 2 fois par semaine", "Forearms, twice a week"),
                  (("Une bouteille de 50 cl", "A 50 cl water bottle"), ("2 × 12 flexions lentes", "2 × 12 slow wrist curls"),
                   ("2 × 12 extensions lentes", "2 × 12 slow extensions"), ("Une douleur ? On arrête", "Any pain? Stop")))


def service_tombe(lang):
    return _steps(lang, ("Le service tombé", "The drop serve"),
                  (("Derrière la ligne de fond", "Behind the baseline"), ("Lâchez, sans lancer", "Drop it, don't throw it"),
                   ("La balle rebondit", "The ball bounces"), ("Frappez en diagonale", "Hit it cross-court")))


def _marks(lang, title, rows, foot):
    """Fiche en 3 lignes cochées (True) ou barrées (False)."""
    o = _card(310, tr(title, lang))
    for k, (ok, st) in enumerate(rows):
        y, cy = 60 + k * 70, 60 + k * 70 + 27
        o.append(f'<rect x="26" y="{y}" width="{W-52}" height="54" rx="14" fill="#ffffff" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<circle cx="56" cy="{cy}" r="16" fill="{LIME if ok else "#ff9c8f"}" stroke="#0f1c2e" stroke-width="2.5"/>')
        d = f"M49 {cy} l5 6 l9 -11" if ok else f"M50 {cy-6} l12 12 m0 -12 l-12 12"
        o.append(f'<path d="{d}" fill="none" stroke="#0f1c2e" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<text x="82" y="{cy+5}" font-size="13" font-weight="800" fill="#0f1c2e">{esc(tr(st, lang))}</text>')
    o.append(f'<text x="{W/2}" y="289" text-anchor="middle" font-size="13" font-weight="800" fill="{LIME}">{esc(tr(foot, lang))}</text>')
    return o, 310


def distraction(lang):
    return _marks(lang, ("Quand l'adversaire frappe", "While they are hitting"),
                  ((True, ("« Laisse ! » au partenaire", "“Leave it!” to partner")), (False, ("Crier pour le gêner", "Shouting to distract")),
                   (False, ("Agiter sa raquette", "Waving your paddle"))), ("Distraction = point perdu", "Distraction = rally lost"))


def manche(lang):
    return _marks(lang, ("Le test du doigt", "The finger test"),
                  ((True, ("Un doigt passe : bon", "One finger fits: good")), (False, ("Trop fin : un surgrip", "Too thin: add an overgrip")),
                   (False, ("Trop gros : à changer", "Too thick: change paddle"))), ("Entre les doigts et la paume", "Between fingertips and palm"))


def lunettes(lang):
    t = [tr(x, lang) for x in (("Protégez vos yeux au filet", "Protect your eyes at the net"), ("Elles tiennent bien", "They stay in place"),
                                ("Peu de buée", "Little fogging"), ("Vision libre sur les côtés", "Clear side vision"))]
    o = _card(320, t[0])
    c = W / 2
    o.append(f'<path d="M{c-92} 92 L{c-118} 78 M{c+92} 92 L{c+118} 78" stroke="#0f1c2e" stroke-width="9" stroke-linecap="round"/>')
    for x in (c - 92, c + 12):
        o.append(f'<rect x="{x}" y="70" width="80" height="58" rx="22" fill="#cfe8ff" stroke="#0f1c2e" stroke-width="6"/>')
        o.append(f'<path d="M{x+18} 106 l20 -22" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<path d="M{c-12} 92 q12 -12 24 0" fill="none" stroke="#0f1c2e" stroke-width="7"/>')
    for k in range(3):
        y = 154 + k * 50
        o.append(f'<rect x="26" y="{y}" width="{W-52}" height="40" rx="13" fill="#ffffff" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<circle cx="52" cy="{y+20}" r="12" fill="{LIME}" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<path d="M47 {y+20} l4 5 l7 -9" fill="none" stroke="#0f1c2e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<text x="76" y="{y+25}" font-size="13" font-weight="800" fill="#0f1c2e">{esc(t[k+1])}</text>')
    return o, 320


def salle(lang):
    """Gymnase vu de côté : le lob touche le plafond, le drop passe bas."""
    t = [tr(x, lang) for x in (("En salle, jouez plus bas", "Indoors, play lower"), ("Plafond", "Ceiling"), ("Lob : faute", "Lob: fault"),
                                ("Balle basse : bon", "Low ball: good"))]
    o = _card(320, t[0])
    o.append(f'<rect x="16" y="56" width="{W-32}" height="16" rx="4" fill="#9fb3d1" stroke="#0f1c2e" stroke-width="2.5"/>')
    o.append(f'<text x="66" y="90" text-anchor="middle" font-size="12" font-weight="800" fill="#fff">{esc(t[1])}</text>')
    o.append(f'<rect x="16" y="262" width="{W-32}" height="8" rx="3" fill="#0f1c2e"/>')
    o.append(f'<rect x="{W/2-2.5}" y="222" width="5" height="40" fill="#ffffff" stroke="#0f1c2e" stroke-width="1.5"/>')
    for cx, col, d in ((46, LIME, 1), (W - 46, "#ffffff", -1)):
        o.append(f'<path d="M{cx} 226 v18 M{cx} 244 l-8 18 M{cx} 244 l8 18 M{cx} 230 l{16*d} 2" stroke="#0f1c2e" stroke-width="5" stroke-linecap="round" fill="none"/>')
        o.append(f'<circle cx="{cx}" cy="212" r="12" fill="{col}" stroke="#0f1c2e" stroke-width="2.5"/>')
        o.append(f'<rect x="{cx+16*d-6}" y="212" width="12" height="20" rx="5" fill="#F97316" stroke="#0f1c2e" stroke-width="2"/>')
    o.append('<path d="M70 210 Q104 104 146 76" fill="none" stroke="#FF6B5A" stroke-width="4" stroke-dasharray="8 7" stroke-linecap="round"/>')
    o.append('<path d="M139 69 l14 14 m0 -14 l-14 14" stroke="#FF6B5A" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<path d="M72 222 Q{W/2} 186 {W-108} 258" fill="none" stroke="{LIME}" stroke-width="5" stroke-dasharray="2 9" stroke-linecap="round"/>')
    o.append(f'<circle cx="{W-108}" cy="255" r="7" fill="{LIME}" stroke="#0f1c2e" stroke-width="2"/>')
    o.append(f'<text x="206" y="118" text-anchor="middle" font-size="13" font-weight="800" fill="#ffb3a8">{esc(t[2])}</text>')
    o.append(f'<text x="{W/2}" y="300" text-anchor="middle" font-size="13.5" font-weight="800" fill="{LIME}">{esc(t[3])}</text>')
    return o, 320


def progres(lang):
    t = [tr(x, lang) for x in (("Le même exercice, deux fois", "The same drill, twice"), ("Début du mois", "Start of month"), ("Fin du mois", "End of month"),
                                ("Même nombre de balles", "Same number of balls"), ("Comparez les deux chiffres", "Compare the two numbers"))]
    o = _card(300, t[0])
    for cx, name, col in ((W * 0.27, t[1], "#ffffff"), (W * 0.73, t[2], LIME)):
        o.append(f'<rect x="{cx-58}" y="66" width="116" height="116" rx="14" fill="{col}" stroke="#0f1c2e" stroke-width="3"/>')
        o.append(f'<text x="{cx}" y="92" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0f1c2e">{esc(name)}</text>')
        o.append(f'<text x="{cx}" y="146" text-anchor="middle" font-size="30" font-weight="800" fill="#0f1c2e">… / 20</text>')
    o.append(f'<path d="M{W/2-7} 124 h12 m-6 -7 l7 7 l-7 7" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<text x="{W/2}" y="218" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">{esc(t[3])}</text>')
    o.append(f'<text x="{W/2}" y="262" text-anchor="middle" font-size="13.5" font-weight="800" fill="{LIME}">{esc(t[4])}</text>')
    return o, 300


SPECIAL = {13: balls, 14: grip, 21: weight, 34: dupr, 35: routine, 36: poules, 46: temps_mort, 48: cadeau, 51: froid, 54: gourde, 55: objectif, 56: carnet,
           59: reprise, 64: surgrip, 66: coup_de_chance, 69: distraction, 70: etirements, 73: salle, 74: semaine_tournoi, 75: lunettes,
           76: matin_tournoi, 79: manche, 82: avant_bras, 83: service_tombe, 85: progres}

ORDER = ["service-profond", "retour-et-monter", "troisieme-coup-drop", "raquette-haute", "patience-dink", "communiquer-double",
         "pieds-cuisine", "viser-pieds", "echauffement", "score-annonce", "revers-dink", "lob-prudence", "reset",
         "balles-interieur-exterieur", "grip-continental", "milieu-terrain", "partenaire-ensemble", "speed-up", "vent-exterieur",
         "mental-point", "ernes", "raquette-legere", "cible-centre", "chaussures", "simple-retour-profond", "stacking-double",
         "simple-servir-rester-fond", "zone-transition-arret", "bloquer-acceleration", "flechir-jambes-dink",
         "simple-passing-ligne", "varier-rythme-dink", "service-position-pieds", "simple-replacement", "dupr-progresser", "routine-apres-faute",
         "tournoi-poules-tableau", "contre-attaque-filet", "poach-double",
         "tour-de-poteau", "simple-centre-profond", "echauffement-observer-adversaire",
         "simple-balle-courte-monter", "drive-puis-drop", "lire-raquette-adverse",
         "simple-service-direction", "tournoi-temps-mort", "balle-sur-la-ligne", "offrir-le-pickleball",
         "regle-deux-rebonds", "dink-croise", "froid-exterieur", "laisser-sortir", "balle-du-milieu",
         "hydratation", "objectif-2027", "carnet-de-jeu", "dink-lifte",
         "smash-balle-haute",
         "reprise-apres-les-fetes", "drive-fond-contact-devant", "service-touche-filet", "switch-double-lob",
         "volee-roulee", "changer-surgrip", "contrer-les-frappeurs", "coups-de-chance-adverses",
         "retour-croise-double", "revers-deux-mains-filet", "gene-distraction-faute", "etirements-apres-seance",
         "service-revers-receveur", "repondre-au-drop", "salle-trajectoires-basses", "semaine-tournoi-alleger",
         "proteger-ses-yeux", "matin-du-tournoi", "cacher-direction-volees", "soleil-bas-hiver",
         "taille-du-manche", "jouer-sur-le-joueur-froid", "defendre-un-smash", "renforcer-avant-bras",
         "service-tombe", "flick-de-revers", "mesurer-ses-progres", "point-important-service-sur"]
INDEX = {k: n for n, k in enumerate(ORDER)}

FALLBACK = {  # used for new tips without a dedicated drawing, by category
    "Service": 0, "Retour": 1, "Stratégie": 2, "Technique": 3, "Double": 22, "Règles": 6, "Santé": 8, "Extérieur": 18,
    "Mental": 19, "Avancé": 20, "Return": 1, "Strategy": 2, "Technique ": 3, "Doubles": 22, "Rules": 6, "Health": 8,
    "Outdoor": 18, "Advanced": 20, "Serve": 0, "Simple": 24, "Singles": 24, "Compétition": 8, "Competition": 8,
}


def _svg_base(key, lang, cat="", caption=""):
    i = INDEX.get(key, -1)
    aria = esc(caption) or {"fr": "Schéma de la situation", "es": "Esquema de la situación"}.get(lang, "Diagram of the situation")
    if i in SPECIAL:
        parts, h = SPECIAL[i](lang)
        return f'<svg viewBox="0 0 {W} {h}" role="img" aria-label="{aria}" style="{FONT}">' + "".join(parts) + "</svg>"
    parts = scene(i, lang)
    if parts is None:
        j = FALLBACK.get(cat, 4)
        parts = scene(j, lang) if j not in SPECIAL else scene(4, lang)
    return f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{aria}" style="{FONT}">' + "".join(court() + parts) + "</svg>"


LEGEND = {
    "fr": '<span><i style="background:#d6f03f"></i>vous et votre partenaire</span><span><i style="background:#fff"></i>adversaires</span><span><i class="dash"></i>trajectoire de la balle</span>',
    "en": '<span><i style="background:#d6f03f"></i>you and your partner</span><span><i style="background:#fff"></i>opponents</span><span><i class="dash"></i>ball path</span>',
    "es": '<span><i style="background:#d6f03f"></i>tú y tu compañero</span><span><i style="background:#fff"></i>rivales</span><span><i class="dash"></i>trayectoria de la pelota</span>',
}


# ===== Terrains v2 (décembre 2026) : terrain soigné, filet, joueurs avec raquette, balle animée, étiquettes sans chevauchement, étapes, cadrage =====
INK = "#142A4C"
LIME = "#D6F03F"
BLUE = "#1F5FBF"
KIT = "#3C80DE"
SURR = "#2F7D57"
FONT = "font-family:'Archivo DA',Archivo,Inter,sans-serif;font-stretch:108%"

DEFS = f'''<defs>
<pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="9" stroke="#fff" stroke-opacity=".10" stroke-width="3"/></pattern>
<pattern id="mesh" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 0H4M0 0V4" stroke="#0b1a33" stroke-width="1"/></pattern>
<linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".07"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".08"/></linearGradient>
<pattern id="limeh" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#D6F03F" stroke-opacity=".55" stroke-width="3"/></pattern>
<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.2"/></filter>
</defs>'''


def court():
    cw, cl = CW * S, CL * S
    o = [DEFS,
         f'<rect x="0" y="0" width="{W}" height="{H}" rx="20" fill="{SURR}"/>',
         f'<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="15" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="2"/>',
         f'<rect x="{X(0)+2}" y="{Y(0)+5}" width="{cw}" height="{cl}" fill="#000" opacity=".22" filter="url(#soft)"/>',
         f'<rect x="{X(0)}" y="{Y(0)}" width="{cw}" height="{cl}" fill="{BLUE}"/>',
         f'<rect x="{X(0)}" y="{Y(KT)}" width="{cw}" height="{(KB-KT)*S}" fill="{KIT}"/>',
         f'<rect x="{X(0)}" y="{Y(KT)}" width="{cw}" height="{(KB-KT)*S}" fill="url(#hatch)"/>',
         f'<rect x="{X(0)}" y="{Y(0)}" width="{cw}" height="{cl}" fill="url(#sheen)"/>']
    st = 'stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="square"'
    o.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{cw}" height="{cl}" {st}/>')
    for y in (KT, KB):
        o.append(f'<line x1="{X(0)}" y1="{Y(y)}" x2="{X(CW)}" y2="{Y(y)}" {st}/>')
    o.append(f'<line x1="{X(CW/2)}" y1="{Y(0)}" x2="{X(CW/2)}" y2="{Y(KT)}" {st}/>')
    o.append(f'<line x1="{X(CW/2)}" y1="{Y(KB)}" x2="{X(CW/2)}" y2="{Y(CL)}" {st}/>')
    # filet : ombre, maille, bande blanche, poteaux
    y0 = Y(NET)
    x1, x2 = X(-0.45), X(CW + 0.45)
    o.append(f'<rect x="{x1}" y="{y0+2}" width="{x2-x1}" height="7" fill="#000" opacity=".25" filter="url(#soft)"/>')
    o.append(f'<rect x="{x1}" y="{y0-3}" width="{x2-x1}" height="7" fill="#1b2f52"/>')
    o.append(f'<rect x="{x1}" y="{y0-3}" width="{x2-x1}" height="7" fill="url(#mesh)" opacity=".9"/>')
    o.append(f'<line x1="{x1}" y1="{y0-3}" x2="{x2}" y2="{y0-3}" stroke="#fff" stroke-width="2.6"/>')
    for px in (x1, x2):
        o.append(f'<circle cx="{px}" cy="{y0}" r="5.5" fill="#E9EEF6" stroke="{INK}" stroke-width="2"/>')
    return o


def _pill(cx, cy, text, bg=INK, ink="#fff", size=11.5):
    w = 14 + size * 0.62 * len(text)
    return [f'<rect x="{cx-w/2:.1f}" y="{cy-size*0.95:.1f}" width="{w:.1f}" height="{size*1.75:.1f}" rx="{size*0.875:.1f}" fill="{bg}"/>',
            f'<text x="{cx:.1f}" y="{cy+size*0.36:.1f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{ink}">{esc(text)}</text>']


def player(x, y, label, team, lang):
    us = team == "us"
    fill = LIME if us else "#ffffff"
    cx, cy = X(x), Y(y)
    d = -1 if y > NET else 1          # sens du filet
    o = [f'<ellipse cx="{cx+2}" cy="{cy+9}" rx="14" ry="6" fill="#000" opacity=".28" filter="url(#soft)"/>']
    # raquette côté coup droit, tête vers le filet
    px, py = cx + 11, cy + d * 11
    px, py = cx + 13, cy + d * 13
    o.append(f'<line x1="{cx+6}" y1="{cy+d*4}" x2="{px}" y2="{py}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<rect x="{px-6.5}" y="{py-8.5}" width="13" height="17" rx="6" fill="#F97316" stroke="{INK}" stroke-width="2" transform="rotate({-25*d} {px} {py})"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="12.5" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>')
    lab = tr(label, lang)
    if lab:
        ly = cy + (30 if y > NET else -27)
        o += _pill(cx, ly, lab, INK if us else "#ffffff", "#fff" if us else INK)
    return o


def arrow(x1, y1, x2, y2, kind="ball", bend=0.0, color=None):
    ax, ay, bx, by = X(x1), Y(y1), X(x2), Y(y2)
    mx, my = (ax + bx) / 2, (ay + by) / 2
    dx, dy = bx - ax, by - ay
    cx, cy = mx - dy * bend, my + dx * bend
    col = color or {"ball": LIME, "fast": LIME, "move": "#ffffff", "bad": "#FF6B5A"}[kind]
    dash = {"ball": 'stroke-dasharray="2 9"', "bad": 'stroke-dasharray="8 7"', "fast": "", "move": 'stroke-dasharray="1 7"'}[kind]
    wdt = {"ball": 5.5, "fast": 4.5, "bad": 4, "move": 4}[kind]
    mid = f"v{abs(hash((x1, y1, x2, y2, kind))) % 99999}"
    o = [f'<defs><marker id="{mid}" viewBox="0 0 12 12" refX="6" refY="6" markerWidth="4.2" markerHeight="4.2" orient="auto-start-reverse"><path d="M1 1L11 6L1 11z" fill="{col}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/></marker></defs>']
    path = f'M{ax:.1f} {ay:.1f} Q{cx:.1f} {cy:.1f} {bx:.1f} {by:.1f}'
    if kind in ("ball", "fast"):
        # ombre au sol : la balle vole au-dessus de la ligne droite
        o.append(f'<path d="M{ax:.1f} {ay+3:.1f} L{bx:.1f} {by+3:.1f}" stroke="#0b1a33" stroke-opacity=".16" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round" fill="none"/>')
    o.append(f'<path d="{path}" fill="none" stroke="{INK}" stroke-opacity=".55" stroke-width="{wdt+3}" stroke-linecap="round" {dash}/>')
    o.append(f'<path d="{path}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linecap="round" {dash} marker-end="url(#{mid})"/>')
    return o


def bounce(x, y, color=LIME):
    cx, cy = X(x), Y(y)
    return [f'<ellipse cx="{cx}" cy="{cy+3}" rx="13" ry="5" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.6"/>',
            f'<circle cx="{cx}" cy="{cy}" r="7.5" fill="{color}" stroke="{INK}" stroke-width="2"/>',
            f'<circle cx="{cx-2.6}" cy="{cy-2}" r="1.3" fill="#8FA514"/><circle cx="{cx+2.4}" cy="{cy-1}" r="1.3" fill="#8FA514"/><circle cx="{cx-0.4}" cy="{cy+2.8}" r="1.3" fill="#8FA514"/>']


def zone(x1, y1, x2, y2, color=LIME, label=None, lang="fr", op=0.35, at=None):
    fillv = 'url(#limeh)' if color.upper() == LIME else color
    o = [f'<rect x="{X(x1)}" y="{Y(y1)}" width="{(x2-x1)*S}" height="{(y2-y1)*S}" rx="4" fill="{fillv}" fill-opacity="{1 if fillv.startswith('url') else min(op,0.3)}" stroke="{color}" stroke-width="2.5"/>']
    if label:
        lx, ly = at if at else ((x1 + x2) / 2, (y1 + y2) / 2)
        o += _pill(X(lx), Y(ly), tr(label, lang), "#ffffff", INK, 11)
    return o


def bubble(x, y, text, lang, color="#ffffff", ink="#0f1c2e"):
    t = tr(text, lang)
    w = 18 + 7.4 * len(t)
    bx, by = X(x) - w / 2, Y(y) - 15
    return [f'<rect x="{bx+1.5:.1f}" y="{by+3:.1f}" width="{w:.1f}" height="28" rx="14" fill="#000" opacity=".25" filter="url(#soft)"/>',
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{w:.1f}" height="28" rx="14" fill="{color}" stroke="{INK}" stroke-width="2"/>',
            f'<text x="{X(x):.1f}" y="{Y(y)+4:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="{INK}">{esc(t)}</text>']


def label(x, y, text, lang, size=12, color="#fff"):
    t = tr(text, lang)
    if color.lower() in ("#fff", "#ffffff"):
        return _pill(X(x), Y(y), t, INK, "#fff", size - 0.5)
    return _pill(X(x), Y(y), t, color, INK, size - 0.5)


def cross(x, y, color="#FF6B5A"):
    a, b = X(x), Y(y)
    return [f'<circle cx="{a}" cy="{b}" r="11" fill="{INK}" opacity=".55"/>',
            f'<path d="M{a-6} {b-6}L{a+6} {b+6}M{a+6} {b-6}L{a-6} {b+6}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>']




# ---------- v2.1 : animation, étiquettes sans chevauchement, étapes, cadrage ----------
REG = {"boxes": [], "pts": [], "anim": 0, "arrows": []}


def _reset():
    REG["boxes"], REG["pts"], REG["anim"], REG["arrows"] = [], [], 0, []


def _hit(b):
    x, y, w, h = b
    return any(x < X2 + W2 and X2 < x + w and y < Y2 + H2 and Y2 < y + h for X2, Y2, W2, H2 in REG["boxes"])


def _pill(cx, cy, text, bg=INK, ink="#fff", size=11.5):
    w = 14 + size * 0.62 * len(text)
    h = size * 1.75
    for dy in (0, -20, 20, -40, 40, -60, 60):
        box = (cx - w / 2, cy + dy - size * 0.95, w, h)
        if not _hit(box):
            break
    cy += dy
    cx = min(max(cx, w / 2 + 4), W - w / 2 - 4)
    REG["boxes"].append((cx - w / 2 - 2, cy - size * 0.95 - 2, w + 4, h + 4))
    REG["pts"] += [(cx - w / 2, cy - size), (cx + w / 2, cy + size)]
    return [f'<rect x="{cx-w/2:.1f}" y="{cy-size*0.95:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{size*0.875:.1f}" fill="{bg}"/>',
            f'<text x="{cx:.1f}" y="{cy+size*0.36:.1f}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{ink}">{esc(text)}</text>']


_player0 = player


def player(x, y, label, team, lang):
    cx, cy = X(x), Y(y)
    REG["boxes"].append((cx - 15, cy - 15, 34, 34))
    REG["pts"] += [(cx - 16, cy - 16), (cx + 22, cy + 22)]
    return _player0(x, y, label, team, lang)


_arrow0 = arrow


def arrow(x1, y1, x2, y2, kind="ball", bend=0.0, color=None):
    o = _arrow0(x1, y1, x2, y2, kind, bend, color)
    REG["arrows"].append((kind, x1, y1, x2, y2))
    ax, ay, bx, by = X(x1), Y(y1), X(x2), Y(y2)
    mx, my = (ax + bx) / 2, (ay + by) / 2
    cx, cy = mx - (by - ay) * bend, my + (bx - ax) * bend
    REG["pts"] += [(ax, ay), (bx, by), ((ax + 2 * cx + bx) / 4, (ay + 2 * cy + by) / 4)]
    if kind in ("ball", "fast"):
        k = REG["anim"]; REG["anim"] += 1
        dur = 0.75 if kind == "fast" else 1.3
        path = f'M{ax:.1f} {ay:.1f} Q{cx:.1f} {cy:.1f} {bx:.1f} {by:.1f}'
        o.append(f'<g class="flyball" opacity="0"><set attributeName="opacity" to="1" begin="{0.5+k*1.5}s" fill="freeze"/>'
                 f'<set attributeName="opacity" to="0" begin="{0.5+k*1.5+dur}s" fill="freeze"/>'
                 f'<circle r="8" fill="{LIME}" stroke="{INK}" stroke-width="2"><animateMotion dur="{dur}s" begin="{0.5+k*1.5}s" fill="freeze" path="{path}" calcMode="spline" keyTimes="0;1" keySplines=".35 0 .65 1"/></circle></g>')
    return o


_bounce0 = bounce


def bounce(x, y, color=LIME):
    REG["pts"].append((X(x), Y(y)))
    return _bounce0(x, y, color)


_zone0 = zone


def zone(x1, y1, x2, y2, color=LIME, label=None, lang="fr", op=0.35, at=None):
    REG["pts"] += [(X(x1), Y(y1)), (X(x2), Y(y2))]
    return _zone0(x1, y1, x2, y2, color, label, lang, op, at)


def step(x, y, n):
    cx, cy = X(x), Y(y)
    REG["boxes"].append((cx - 13, cy - 13, 26, 26))
    REG["pts"].append((cx, cy))
    return [f'<circle cx="{cx}" cy="{cy}" r="12" fill="{LIME}" stroke="{INK}" stroke-width="2.5"/>',
            f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="14" font-weight="800" fill="{INK}">{n}</text>']



STEP_KEYS = {"retour-et-monter", "troisieme-coup-drop", "simple-retour-profond", "zone-transition-arret", "simple-replacement", "ernes", "milieu-terrain"}


def _free(x, y):
    for dx, dy in ((0, 0), (-0.55, 0), (0.55, 0), (0, -0.55), (0, 0.55), (-0.9, -0.4), (0.9, -0.4)):
        cx, cy = X(x + dx), Y(y + dy)
        if not _hit((cx - 13, cy - 13, 26, 26)):
            return x + dx, y + dy
    return x, y


def _auto_steps():
    hits = [a for a in REG["arrows"] if a[0] in ("ball", "fast") and a[2] > NET]
    moves = [a for a in REG["arrows"] if a[0] == "move"]
    if not hits or not moves:
        return []
    _, hx, hy, _, _ = hits[0]
    _, mx1, my1, mx2, my2 = moves[0]
    pts = [(hx - 0.75, hy - 0.55 if hy > NET else hy + 0.55), ((mx1 + mx2) / 2 - 0.55, (my1 + my2) / 2), (mx2 - 0.55, my2)]
    o = []
    for n, (x, y) in enumerate(pts, 1):
        x, y = _free(x, y)
        o += step(x, y, n)
    return o


def svg(key, lang, cat="", caption="", crop=False):
    _reset()
    full = _svg_base(key, lang, cat, caption)
    if key in STEP_KEYS and INDEX.get(key, -1) not in SPECIAL:
        full = full.replace("</svg>", "".join(_auto_steps()) + "</svg>")
    if crop and REG["pts"] and INDEX.get(key, -1) not in SPECIAL:
        ys = [p[1] for p in REG["pts"]]
        y0, y1 = max(0, min(ys) - 26), min(H, max(ys) + 26)
        if y1 - y0 < 300:
            m = (y0 + y1) / 2
            y0, y1 = max(0, m - 150), min(H, m + 150)
        full = full.replace(f'viewBox="0 0 {W} {H}"', f'viewBox="0 {y0:.0f} {W} {y1-y0:.0f}"', 1)
    return full
