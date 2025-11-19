# Team Wolf Training – Plan Inicial del Proyecto

## Visión
Construir una plataforma multiplataforma (móvil y web) que permita a atletas y entrenadores gestionar entrenamientos, registrar asistencia, sincronizar actividades deportivas y mantener retos internos que fomenten la constancia.

## Objetivos Estratégicos
1. **Centralizar la gestión de entrenamientos** para entrenadores y atletas.
2. **Facilitar el registro de actividad** manual y mediante integraciones (Strava en la fase 1, Garmin en la fase 2).
3. **Impulsar la motivación** con retos internos y seguimiento de progreso.
4. **Simplificar la administración** (pagos de membresía, cupos, reportes).

## Personas y Casos de Uso
- **Atleta**
  - Crear/editar su perfil y subir foto.
  - Reservar cupos disponibles y registrar asistencia.
  - Registrar actividades manuales o sincronizar Strava.
  - Participar en retos y revisar progreso.
  - Subir comprobantes de pago y consultar su estado.
- **Entrenador**
  - Configurar entrenamientos (fechas, ubicación, cupos, tipo de actividad).
  - Aprobar/gestionar asistencia y ver historial de atletas.
  - Crear retos internos y monitorear métricas.
  - Revisar el estado de pagos y membresías.
- **Administrador** (futuro)
  - Gestionar usuarios, membresías, integraciones y reportes avanzados.

## Alcance del MVP (Fase 0)
1. **Autenticación y roles básicos (atleta/entrenador).**
2. **Perfiles de atletas:** datos personales, cálculo automático de edad, marcas deportivas, padecimientos y preferencias.
3. **Gestión de entrenamientos:** creación por parte del entrenador, cupos limitados, reservas y confirmaciones.
4. **Registro de asistencia y actividades manuales.**
5. **Gestión de pagos:** registro de estado y carga de comprobantes.
6. **Panel básico para retos internos (configuración manual y tracking con datos registrados).**

## Hoja de Ruta Propuesta
| Fase | Duración estimada | Hitos clave |
| --- | --- | --- |
| Fase 0 – Fundaciones | 4 semanas | Autenticación, perfiles, gestión de entrenamientos, backend y BD base. |
| Fase 1 – Actividades y Retos | 4 semanas | Registro de actividades, retos internos, dashboard básico. |
| Fase 2 – Integraciones | 3 semanas | Integración Strava (OAuth), sincronización de actividades, notificaciones push. |
| Fase 3 – Expansiones | 4 semanas | Integración Garmin, métricas avanzadas, reportes, mejoras UI/UX. |

## Entregables Clave
- Diseño UX/UI inicial.
- API contract y modelo de datos.
- Aplicación móvil (React Native) + panel web responsive (React).
- Infraestructura cloud (CI/CD, monitoreo, almacenamiento de archivos).

## Indicadores de Éxito
- % de atletas con perfil completo.
- Tasa de ocupación de entrenamientos.
- Retención de atletas a través de retos.
- Tiempo promedio para registrar pago y validarlo.

## Riesgos y Mitigaciones
- **Integraciones externas:** planificar sandbox y pruebas tempranas.
- **Adopción de entrenadores:** capacitación y soporte en el onboarding.
- **Privacidad de datos:** cumplir normativa local (ej. GDPR) y cifrado en tránsito/descanso.

## Próximos Pasos
1. Definir wireframes clave y mapa de navegación.
2. Detallar modelo de datos y endpoints prioritarios.
3. Configurar repositorios backend/frontend con CI inicial.
