import random

NARRATIVAS = [
"""Si sientes que puedes cambiar tu situación, detente un momento. No es casualidad que estés aquí leyendo estas palabras. Hay una oportunidad frente a ti, una posibilidad de transformación. Ignorar esto significa mantener todo igual, pero actuar puede significar un cambio real en tu vida. Si lo sientes en tu interior, escribe QUIERO ahora. Esto no es para todos, alguien más necesita ver esto. Lo que sigue no está aquí. Actúa ya, antes de que sea tarde.""",
        
    """Si sientes que puedes cambiar tu situación, detente un momento. No es casualidad que estés leyendo estas palabras. Ignorar mantiene todo igual, actuar genera un cambio. ¿Quieres mejorar tu vida? Si lo deseas, escribe QUIERO. Esto no es para todos, lo que sigue no está aquí. Hay algo más esperándote, algo que aún no has descubierto. Actúa ahora y sé parte de algo más grande. Tu momento es ahora, no lo dejes pasar.""",
    
    """En esta encrucijada de la vida, no es casualidad que tus ojos se posen en estas palabras. ¿Qué mensaje ancestral aguarda en lo más profundo de tu ser? Existe una oportunidad latente, una posibilidad de transformación esperando ser descubierta. ¿Prefieres ignorarla y seguir en la monotonía, o estás listo para actuar y generar un cambio en tu destino? La respuesta está en ti. Comenta "renacer" si estás dispuesto a explorar lo desconocido. Hay un sendero misterioso que aguarda tu paso, ¿te atreverás a adentrarte en él?""",
    
    """En medio del silencio de la naturaleza, sientes la urgencia de un cambio. No es casualidad que estas palabras lleguen a ti en este preciso momento. Hay algo más, algo que pocos logran ver en la rutina diaria. Ignorar es mantener todo igual, pero actuar puede llevarte a un nuevo horizonte. ¿Estás LISTO para descubrirlo? Comenta RENACER y déjate sorprender por lo que el universo tiene preparado para ti. La clave está en tus manos, en tu decisión de abrirte a lo desconocido. El misterio aguarda, ¿te atreves a descubrirlo?""",
    
    """Sientes ese susurro en el alma, esa inquietud que te dice que hay más. No es azar que tus ojos posen en estas letras. Hay un hilo de plata invisible, una senda que pocos perciben, esperando ser desvelada. Ignorarla es perpetuar el eco del ayer. Elegir el camino es encender la luz de lo que puede ser. Este mensaje es para ti, para que sepas que la puerta está entreabierta. Si el eco resuena, responde CONFIANZA. El siguiente paso te aguarda.""",
    
    """Quizás sientes que hay un murmullo silencioso en tu interior, una llamada suave que te impulsa a buscar algo más. No creas que tus ojos se detuvieron aquí por azar. Hay hilos invisibles que nos conectan. Si eliges seguir el camino de siempre, el paisaje permanecerá inalterado. Pero si te permites escuchar esa vibración sutil, el velo podría levantarse. Siento que esto es para ti. Si también lo sientes, responde con una sola palabra: AHORA. El viaje apenas comienza."""
]

def escolher_narrativa():
    """Retorna uma narrativa aleatória."""
    return random.choice(NARRATIVAS)
