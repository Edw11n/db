**Taller 1 optimizado  
Adaptación de Scrum a entornos de Despliegue Continuo y Trunk-Based Development (TBD)**  
**  
Formato: Hands-on + discusión facilitada  
Nivel: Profesional**  
**Materiales necesarios**

*   **Proyector / pantalla compartida**
*   **Repo real del equipo (CI, Branch Protection y las 3 historias sliceadas)**
*   **GitHub Projects abierto**
*   **Miro (o pizarra digital)**
*   **Timer visible**
*   **Documento compartido llamado “Scrum + TBD Playbook”**

**1\. Diagnóstico del flujo actual (20 min)**  
**Objetivo: Hacer visible cómo trabaja realmente el equipo hoy.**  
**Ejercicio:**

1.  **En Miro dibujen el flujo actual en una sola columna:  
    Commit → PR → CI → Code Review → Merge a main → Imagen Docker → (¿Deploy?)**
2.  **Marquen con colores:**
    *   **🟢 Lo que ya funciona bien**
    *   **🟡 Lo que genera fricción**
    *   **🔴 Lo que rompe el flujo o genera miedo**
3.  **Preguntas rápidas (no profundizar):**
    *   **¿Cuánto tiempo vive normalmente una rama?**
    *   **¿Qué tan seguido integramos realmente a main?**
    *   **¿Nuestro DoD actual incluye “está en main y es desplegable”?**

**Resultado esperado: Mapa visual del flujo + lista de 3-5 fricciones concretas.**  
**2\. Roles adaptados a TBD + Continuous Deployment**  
**Objetivo: Redefinir responsabilidades cuando main debe estar siempre releasable.**  
**Desarrollo:**

*   **Product Owner:  
    Prioriza por valor + riesgo de despliegue + tamaño del batch. Decide Feature Toggles. Participa en el sliceado.**
*   **Developers:  
    Responsabilidad colectiva de mantener main siempre verde y releasable. Cambios pequeños. Ownership del pipeline.**
*   **Scrum Master:  
    Facilita la disciplina de integración diaria. Elimina miedo a romper main. Protege tiempo para mejorar el pipeline.**

**Ejercicio práctico:  
Cada persona escribe en un post-it:  
_“Una cosa concreta que voy a hacer diferente en mi rol a partir de mañana”_.  
Se pegan en el área de Roles del Playbook.**  
**3\. Artefactos y Ceremonias adaptados**  
**Objetivo: Traducir los artefactos y ceremonias al mundo TBD + CD.**  
**3.1 Presentación rápida de la tabla (8 min)**  
**Revela la tabla fila por fila y pregunta solo:  
_“¿Esto se parece a cómo lo hacemos hoy o está lejos?”_**

| **Artefacto / Ceremonia** | **Versión clásica** | **Adaptación TBD + CD** |
| --- | --- | --- |
| **Product Backlog** | **Lista priorizada de historias** | **Historias sliceadas + plan de Feature Toggle + AC validables en producción** |
| **Sprint Backlog** | **Trabajo del sprint** | **Trabajo que se planea integrar a main (idealmente diariamente)** |
| **Incremento** | **Al final del sprint** | **Cualquier commit en main que pase CI es un Incremento potencial** |
| **Daily Scrum** | **Qué hice / haré / impedimentos** | **Qué voy a integrar hoy a main y qué necesito para que sea seguro** |
| **Sprint Review** | **Demo del incremento del sprint** | **Demo de lo que ya está (o puede estar) en producción + feedback real** |
| **Sprint Retrospective** | **Mejorar el proceso** | **Mejorar flujo de valor + salud del pipeline + disciplina de TBD** |

**3.2 Actividad “Traduce tu realidad”**  
**Usar la plantilla de Miro que ya tienes preparada.**  
**Instrucciones al equipo:**

1.  **Elige una de las 3 historias sliceadas.**
2.  **Completen el Frame de su grupo.**
3.  **Presentación: máximo 2 minutos por grupo.**

**Pregunta de cierre (4 min) después de las presentaciones:  
_“¿Cómo cambiaría nuestro Sprint Review y nuestra Retrospective con esta nueva forma de trabajar?”_**  
**Resultado esperado: 1-2 historias re-escritas listas para TBD + primeros acuerdos sobre Review y Retro.**  
**4\. Construcción del Scrum + TBD Playbook**  
**Objetivo: Dejar un artefacto vivo que el equipo usará a partir de mañana.**  
**El facilitador va capturando en vivo mientras el equipo acuerda:**

1.  **Principios acordados (máximo 5)**
2.  **Roles adaptados (resumen de lo que salió en el punto 2 + post-its)**
3.  **Reglas de oro de integración a main**
4.  **Definition of Done preliminar (Técnico + Negocio)**
5.  **Cómo se adapta cada ceremonia (especialmente Daily, Review y Retro)**
6.  **Decisiones pendientes (ConfigCat, métricas, etc.)**