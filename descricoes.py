import random

# Lista de descrições disponíveis
DESCRICOES = [
    """✨🌟💫🔮 ¿Sientes que el velo se descorre, revelando patrones que antes no veías?

En la quietud de tu ser, las hebras del universo tejen una trama sutil, guiando tus pasos hacia una verdad que late en tu propio corazón. Cada coincidencia, una caricia del cosmos, susurrando que estás exactamente donde necesitas estar.

Es el eco de lo inevitable, la resonancia de almas que se encuentran en la danza cósmica.

Tu brújula interna ha sido calibrada, la senda se ilumina desde adentro.

#despertar #energiauniversal #mensajeespiritual #autoconocimiento #amorpropio #pazinterior #conciencia #leidaatracao""",
    """✨🌟💫🔮 Pocos logran ver la verdad que se esconde tras el velo de lo cotidiano.

Cada latido resuena con la frecuencia de tu alma, guiándote hacia la comprensión profunda de quién eres. Siente la danza cósmica que te envuelve, esa melodía sutil que te susurra verdades ancestrales.

Este mensaje no llegó a ti por capricho del azar, sino como un eco del universo conspirando para tu evolución.

Quizás lo ignores, pensando que son meras coincidencias, pero hay quienes sentirán la profunda resonancia de estas palabras y sabrán, en lo más hondo, que era justo lo que necesitaban escuchar.

#despertar #energiauniversal #mensajeespiritual #autoconocimiento #amorpropio #pazinterior #conciencia #leidaatracao""",
    """✨🌟💫🔮 No todos están listos para escuchar esto, pero tu intuición te trajo hasta aquí.

Sientes esa vibración diferente, esa chispa que te dice que algo en tu interior se está transformando, algo que antes no percibías, que no puedes explicar con palabras, pero que te mantiene en un estado de alerta silenciosa, como si estuvieras a punto de recordar algo olvidado.

Este mensaje no cruzó tu camino por azar.

Tu despertar es inminente, y aunque muchos seguirán dormidos, tú sabrás exactamente por qué estas palabras resonaron tan profundo.

#despertar #energiauniversal #mensajeespiritual #autoconocimiento #amorpropio #pazinterior #conciencia #leidaatracao""",
    """✨🌟💫🔮 No todos están preparados para lo que estás a punto de sentir  

Una certeza sutil se cuela entre tus pensamientos, como si el aire cambiara de densidad y una voz interior repitiera una intuición que no puedes describir con palabras; es esa sensación de haber cruzado un umbral invisible, de percibir un ritmo distinto en cada latido, de reconocer que algo interno se ha reconfigurado sin que puedas explicarlo racionalmente.  

Esto no llegó a ti por casualidad.  

Tal vez continúes siguiendo la corriente sin cuestionarla, o quizá empieces a notar que este mensaje resuena solo con quienes  #despertar #energiauniversal #mensajeespiritual #autoconocimiento #amorpropio #pazinterior #conciencia #leidaatracao""",
    """✨🌟💫🔮 No todos están preparados para lo que está a punto de revelarse en tu interior  

Sientes que, de repente, una corriente invisible ha alterado la forma en que percibes el día a día; esa sospecha persistente de que algo importante se está gestando, aunque no sabes describirlo con palabras, y una intuición que vibra cada vez que cierras los ojos y escuchas tu propio latido.  

Esto no llegó a ti por casualidad.  

Si alguna vez has sentido que el mundo te habla en silencios y que pocos se atreven a reconocerlo, ahora sabes que estás en el mismo punto de partida que quienes ya han escuchado el llamado; algunos lo ignorarán, otros sabrán exactamente por qué llegó.  

#despertar #energiauniversal #mensajeespiritual #autoconocimiento #amorpropio #pazinterior"""
]

def escolher_descricao():
    """Retorna uma descrição aleatória para a postagem."""
    return random.choice(DESCRICOES)
