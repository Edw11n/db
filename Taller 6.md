# Taller 6: Sprint Review, Retrospective y Liberación Segura en Continuous Deployment

**Formato:** Hands-on + Simulación real + Decisiones de equipo  
**Nivel:** Profesional  
**Prerrequisitos:** Talleres 1, 2, 3 y 4 completados + Pipeline funcionando (auto-deploy a Render + ConfigCat + DoD final validado)  
**Documento base:** Scrum + TBD Playbook (Versión 3.0)

---

## 🎯 Objetivo General del Taller
Adaptar las ceremonias de **Sprint Review** y **Sprint Retrospective** al nuevo ritmo de despliegues continuos (Continuous Deployment - CD) y Trunk-Based Development (TBD), y practicar la **liberación segura de valor** mediante la disociación entre *Despliegue* (Deployment) y *Liberación* (Release) usando Feature Toggles (ConfigCat) y el pipeline de producción.

---

## 📦 Materiales y Entorno de Trabajo
* **Repositorio de código:** GitHub (`main` protegido, CI con GitHub Actions).
* **Entorno de producción:** Render (despliegue automatizado de contenedor Docker desde GHCR).
* **Gestión de banderas de características:** ConfigCat Dashboard (toggles activos y reglas de targeting).
* **Tablero de trabajo:** [Tablero Miro Taller 6: Review, Retro y Liberación Segura CD](https://miro.com/app/board/uXjVEVgJjj8=)
* **Artefacto de referencia:** *Scrum + TBD Playbook v3.0*.
* **Métricas operativas:** Lead Time for Changes, Deployment Frequency, Change Failure Rate, Time to Restore Service (DORA metrics).

---

## 🧠 Caso de Estudio Real: "La funcionalidad de 'Pagos Express' ya está en main, pero nadie se atreve a activarla"

### Contexto del Caso
El equipo lleva 2 sprints operando con el flujo de auto-deploy a Render, ConfigCat y DoD técnico.
* **Situación actual:** La historia *"Pagos Express con un solo clic"* fue sliceada e integrada a `main` hace 9 días.
* **Estado en producción:** Protegida por el Feature Toggle `pagos-express-v1` (en `OFF` para el 100% de usuarios). El código pasó el pipeline de CI, se empaquetó en GHCR y se desplegó automáticamente a Render cumpliendo el DoD técnico.

### Los 7 Hechos Problemáticos a Resolver
1. **Presión comercial:** El Product Owner quiere encender el toggle para el 20% de usuarios este viernes debido a que Marketing ya lanzó la campaña.
2. **Inestabilidad reciente:** El último deploy automático (hace 2 días) falló el *health check* durante 11 minutos, requiriendo un rollback manual.
3. **Deuda técnica de toggles:** Existen 3 Feature Toggles antiguos con más de 45 días activos sin retirar del código.
4. **Baja cadencia de integración:** En el sprint actual solo se realizaron 4 merges a `main` (lejos del estándar de integración diaria de TBD).
5. **Pruebas inestables (Flaky Tests):** Un desarrollador mantuvo una rama aislada durante 4 días porque el CI fallaba intermitentemente por un test flaky al trabajar en "Pagos Express".
6. **Ceguera de observabilidad:** No existen métricas instrumentadas de conversión, latencia ni tasa de error de pasarela para monitorear el encendido del toggle.
7. **Expectativa desalineada:** El stakeholder de Negocio anunció internamente que *"Pagos Express ya está listo y entregado"*.

---

## 🚀 Agenda y Desarrollo del Taller

```
+-----------------------------------------------------------------------------------------+
|                                    AGENDA TALLER 6                                      |
+-----------------------------------------------------------------------------------------+
| 0. Apertura y Cambio de Paradigma: Del Batch al Flujo Continuo                          |
| 1. Adaptación del Sprint Review al Continuous Deployment (Simulación Pagos Express)     |
| 2. Adaptación de la Sprint Retrospective (Salud de Pipeline, TBD y Matriz de Acciones)  |
| 3. Taller Práctico de Liberación Segura (Estrategia Canary, Guardrails y Kill-Switch)   |
| 4. Actualización Oficial del Scrum + TBD Playbook a la Versión 3.0                      |
+-----------------------------------------------------------------------------------------+
```

---

## 0. Apertura: Del Batch al Flujo Continuo

### Pregunta de arranque
> *"¿Qué parte del Review o de la Retrospective actual se siente más 'antigua', artificial o poco útil con este nuevo flujo de Continuous Deployment?"*

### Diagnóstico de Desalineación
* **El Review Clásico se siente obsoleto porque:** Se reúne al equipo al final de 2 semanas para "aprobar" software en una máquina local o ambiente de pruebas estático. En CD, el código ya está en producción hace días o semanas; pedir aprobación sobre si el código "debe desplegarse" carece de sentido.
* **La Retro Clásica se siente obsoleta porque:** Se centra en estimaciones de story points y velocidad abstracta, ignorando si el CI se rompió, si las ramas vivieron 4 días o si los despliegues generaron caídas de 11 minutos.

---

## 1. Adaptación del Sprint Review al Continuous Deployment

### 1.1 Principios del Nuevo Review
El principio rector fundamental de CD + TBD es la **disociación total entre Despliegue y Liberación**:
* **Despliegue (Deploy):** Evento técnico automatizado. Cada merge a `main` que pasa CI se instala en producción de forma invisible (dark launching / detras de toggle).
* **Liberación (Release):** Decisión comercial y de producto. Es la activación controlada de la visibilidad de una funcionalidad para usuarios mediante Feature Flags.

| Dimensión | Sprint Review Clásico | Sprint Review en CD + TBD |
| :--- | :--- | :--- |
| **Objeto de la Demo** | Incremento de software acumulado al final del sprint. | Lo que ya está en producción (o activable mediante toggles). |
| **Naturaleza de Entrega** | Todo o nada (Big Bang release). | Valor incremental segmentado por Feature Toggles. |
| **Ambiente de Demo** | Staging / Local / Servidor de pruebas. | Producción real (Render) conmutando toggles en vivo. |
| **Momento del Feedback** | Al final del sprint (tardío). | Continuo, validado con telemetría y datos reales de usuario. |
| **Enfoque de Conversación** | "¿Qué construimos durante estas dos semanas?" | "¿Qué valor recibieron los usuarios y qué liberamos hoy?" |

### 1.2 Simulación de Sprint Review: Caso "Pagos Express"

#### Estructura de la Demo (Tiempo máximo: 5 minutos)
1. **Problema de usuario resuelto:** Reducción de la fricción en el checkout móvil; elimina 4 pasos del formulario tradicional de pago.
2. **Estado de liberación:** Desplegado en `main` en Render hace 9 días; protegido por el toggle `pagos-express-v1` en estado `OFF` global.
3. **Demo Técnica en Vivo:**
   * El Developer abre la app en Render: la interfaz muestra el flujo de pago estándar.
   * El Developer accede a ConfigCat y aplica una regla de segmentación (*Targeting Rule*): `Email ends with @empresa.com` -> `ON`.
   * El Developer refresca la app autenticado como tester interno: el botón *"Pago Express en 1-Clic"* aparece y procesa la transacción de prueba en 1.2 segundos.
   * Abre una ventana de incógnito sin sesión: el usuario general sigue viendo el checkout clásico sin interrupción.
4. **Evidencia y Métricas de Valor:** Diagnóstico transparente: la funcionalidad técnica está lista, pero **aún no genera valor real porque no tiene observabilidad instalada** para medir conversión ni tasa de fallos de la pasarela.
5. **Pregunta al PO y Stakeholders:** *"¿Cumple este flujo con el valor esperado? ¿Aprobamos el plan de liberación progresiva (Ring 0 -> Ring 1) una vez que las métricas queden activas?"*

#### Roles durante la Simulación
* **Developer (Demostrador técnico):** Demuestra el comportamiento del software y la conmutación instantánea en ConfigCat; visibiliza los requerimientos de telemetría pendientes.
* **Product Owner (Facilitador de valor):** Desmitifica el hecho #7 aclarando que el código está en producción pero la *liberación* será controlada; gestiona la expectativa de Marketing.
* **Stakeholder (Negocio):** Valida la experiencia de usuario y acuerda esperar la instrumentación de métricas antes de encender al público general.

---

## 2. Adaptación de la Sprint Retrospective

### 2.1 Los Tres Nuevos Focos de Inspección

```
+---------------------------------------------------------------------------------------------------+
|                                  LOS 3 FOCOS DE LA RETRO EN CD                                    |
+---------------------------------+---------------------------------+-------------------------------+
|       1. SALUD DEL PIPELINE     |       2. DISCIPLINA TBD         |      3. FLUJO DE VALOR        |
|  - Tasa de fallo en CI/CD       |  - Frecuencia de merge a main   |  - Lead Time real             |
|  - Estabilidad de tests (flaky) |  - Longevidad de ramas (< 24h)  |  - Telemetría y observabilidad|
|  - Tiempo de MTTR y Rollbacks   |  - Higiene de Feature Toggles   |  - Despliegue vs Liberación   |
+---------------------------------+---------------------------------+-------------------------------+
```

### 2.2 Dinámica de Retrospective (Tablero Miro del Equipo)

#### Columna 🟢 Lo que funcionó bien en el flujo
* El pipeline automático construyó la imagen Docker y desplegó en Render sin intervención humana.
* El DoD técnico se cumplió rigurosamente antes de integrar a `main`.
* El Feature Toggle `pagos-express-v1` protegió el entorno productivo; ningún usuario final experimentó fallas durante los 9 días en `main`.

#### Columna 🟡 Lo que generó fricción
* **Desalineación con Marketing y Stakeholders:** Negocio asumió que mergear a `main` equivalía a lanzamiento comercial, generando presión innecesaria.
* **Falta de observabilidad en historias de usuario:** Se consideró "terminada" una historia de pagos sin haber definido dashboards de errores 5xx ni tasas de conversión.
* **3 Toggles huérfanos (>45 días):** El código se llena de condicionales `if/else` que complican las pruebas y el mantenimiento.

#### Columna 🔴 Lo que rompió el flujo o generó miedo
* **Test Flaky bloqueando el CI:** Forzó a un desarrollador a retener una rama durante 4 días, violando la regla fundamental de TBD (merge diario).
* **Falla del Health Check por 11 minutos:** El despliegue de hace 2 días no realizó auto-rollback inmediato; se requirió intervención manual y generó miedo al auto-deploy.
* **Solo 4 merges en todo el Sprint:** El equipo volvió a caer en ramas largas debido a la desconfianza en el CI y la falta de sliceado ultrafino.

---

### 2.3 Matriz de Decisiones y Acciones de Mejora (Máximo 3)

| # | Acción de Mejora Concreta | Justificación / Causa Raíz | Responsable | Criterio de Éxito (DoD de la Acción) |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Cuarentena inmediata del Test Flaky y política de aislamiento** | Causa raíz de la rama de 4 días y la caída a solo 4 merges en el sprint. | Dev Lead | Test flaky aislado en suite `@quarantine`; CI vuelve a durar < 4 min y tasa de éxito de CI > 95%. |
| **2** | **Instrumentar métricas mínimas de observabilidad para Pagos Express** | Evitar el encendido a ciegas solicitado por el PO para el viernes. | Dev + DevOps | Dashboard en Render/Datadog con: TPS, Tasa de éxito de pagos (%), Latencia p95 y Errores 5xx. |
| **3** | **Política de Ciclo de Vida de Toggles (TTL ≤ 30 días) y limpieza de 3 zombies** | Reducir la deuda técnica y complejidad cognitiva del código. | Scrum Master + PO | Se eliminan del código y de ConfigCat los 3 toggles >45 días en el siguiente sprint planning. |

---

## 3. Taller Práctico de Liberación Segura de Valor

### 3.1 Manejo de la Presión Comercial vs. Estabilidad Técnica
El Product Owner exige encender al 20% el viernes. El equipo acuerda:
* **No ceder al encendido a ciegas:** Activar una funcionalidad transaccional sin métricas tras una falla de 11 minutos es negligencia operativa.
* **Ofrecer una alternativa segura:** Implementar un **Despliegue Canario (Canary Rollout) en Anillos**, comenzando el jueves interno y habilitando el 5% el viernes únicamente si las métricas están verdes.

### 3.2 Estrategia de Liberación Progresiva en Anillos

```
+-------------------------------------------------------------------------------------------------+
|                         PLAN DE LIBERACIÓN EN ANILLOS (CANARY RELEASE)                          |
+-------------------------------------------------------------------------------------------------+
| [Ring 0: Interno]     Jueves 14:00  -->  100% Empleados (@empresa.com)                          |
| [Ring 1: Canary 1%]   Viernes 09:00 -->  1% Usuarios aleatorios (Monitoreo activo)              |
| [Ring 2: Rollout 20%] Viernes 14:00 -->  20% Usuarios (Objetivo comercial alcanzado)            |
| [Ring 3: Rollout 100%]Lunes 10:00   -->  100% Todos los usuarios (Liberación total)             |
+-------------------------------------------------------------------------------------------------+
```

### 3.3 Guardrails y Métricas de Observabilidad en Tiempo Real

Antes de activar el Ring 1 en ConfigCat, el dashboard debe monitorear 4 métricas críticas:

1. **Payment Success Rate:** Debe mantenerse $\ge 98.5\%$.
2. **Error Rate HTTP 5xx:** Debe ser $\le 0.5\%$.
3. **Latencia p95 en Endpoint de Pagos:** Debe ser $\le 450\text{ ms}$.
4. **Health Check del Contenedor:** $100\%$ uptime sin reinicios en Render.

### 3.4 Criterios de Kill-Switch y Rollback Instantáneo
Si durante cualquier fase del rollout se detecta:
* Caída del Payment Success Rate por debajo del 97% durante 3 minutos consecutivos.
* Tasa de errores 5xx superior al 1%.
* Falla de health check del contenedor en Render.

**Protocolo de Emergencia (Kill-Switch):**
1. **Acción inmediata:** Conmutar el toggle `pagos-express-v1` a **OFF** en ConfigCat.
2. **Tiempo de recuperación:** Menor a 30 segundos (no requiere re-compilar, re-construir Docker ni re-desplegar a Render).
3. **Notificación:** Alerta automática a canal de incidencias con logs del momento exacto.

---

## 4. Scrum + TBD Playbook (Versión 3.0)

A continuación se incorporan los nuevos estándares oficiales al documento vivo del equipo:

### 4.1 Formato Oficial del Sprint Review en CD
* **Frecuencia:** Fin de sprint (o bajo demanda tras hitos de liberación).
* **Foco:** Demostración en vivo en producción (Render) conmutando toggles en ConfigCat.
* **Estructura fija:**
  1. Problema de usuario y valor hipotetizado.
  2. Estado técnico (Main/Deploy) vs. Estado de negocio (Toggle ON/OFF/Canary).
  3. Demostración funcional en vivo en ambiente productivo.
  4. Revisión de métricas de telemetría y datos de comportamiento de usuario.
  5. Decisión de liberación o ajuste de targeting.

### 4.2 Formato Oficial de la Sprint Retrospective en CD
* **Auditoría obligatoria de Pipeline y TBD:**
  * Número de merges diarios a `main` por persona/equipo.
  * Duración promedio de vida de ramas (límite estricto: $\le 24\text{ horas}$).
  * Cantidad de fallas de CI y estado de la suite de pruebas (cero tolerancia a flaky tests).
  * Tiempo medio de recuperación (MTTR) y estabilidad de los despliegues automáticos.
* **Inventario de Feature Toggles:**
  * Revisión de fecha de creación de cada toggle activo.
  * Identificación de toggles listos para retiro (TTL cumplido).
* **Regla de oro:** Máximo 3 acciones de mejora con dueño asignado y fecha de entrega.

### 4.3 Política de Gobernanza de Feature Toggles
1. **Propósito único:** Los toggles son mecanismos temporales de desacoplamiento de despliegue y release, no arquitectura permanente.
2. **Nomenclatura estándar:** `<modulo>-<feature>-<tipo>` (ejemplo: `checkout-express-release`).
3. **Time To Live (TTL) Máximo:**
   * *Release Toggles:* Máximo **30 días** desde su llegada a `main`.
   * *Experimentation Toggles:* Máximo **45 días** (duración de la prueba A/B).
4. **Deuda Técnica Explícita:** Cuando un toggle se enciende al 100% de usuarios, se crea automáticamente un ticket en el backlog del siguiente sprint para eliminar el bloque condicional del código fuente y borrar la clave en ConfigCat.

### 4.4 Checklist de Cierre de Fase 1 (100% Completada)
- [x] Repositorio configurado con Trunk-Based Development (`main` protegida con status checks).
- [x] Pipeline de CI/CD automatizado (Linting + Tests en pytest + Build Docker en GHCR).
- [x] Despliegue continuo automático a Render activado con cada push a `main`.
- [x] Integración de Feature Toggles en código vía ConfigCat SDK.
- [x] Definition of Done (DoD) actualizado con criterios de TBD, observabilidad y toggles.
- [x] Ceremonias de Review y Retrospective adaptadas formalmente al flujo continuo.

---

## 🏁 Ronda Final de Compromisos
> **En una frase:**  
> *"A partir de este taller, nunca más demostraremos software en local ni aprobaremos despliegues en el Review; demostraremos valor en producción mediante toggles, gobernaremos el pipeline en la Retro y liberaremos sin miedo usando datos en tiempo real."*
