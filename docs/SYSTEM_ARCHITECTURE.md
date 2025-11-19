# Arquitectura de Sistema

## Stack Propuesto
- **Frontend móvil/web**: React Native (Expo) para iOS/Android y React web para panel administrativo.
- **Backend**: Node.js con NestJS (API REST + WebSockets). Alternativa: Python FastAPI.
- **Base de datos**: PostgreSQL + PostGIS (si necesitamos geolocalización). ORM: Prisma.
- **Almacenamiento de archivos**: Amazon S3 (fotos de perfil, comprobantes).
- **Autenticación**: JWT + Refresh tokens, OAuth para Strava/Garmin.
- **Infraestructura**: Docker, CI/CD (GitHub Actions), despliegue en AWS ECS/Fargate o GCP Cloud Run.
- **Observabilidad**: CloudWatch/Stackdriver + Sentry para errores.

## Componentes Principales
1. **Servicio de usuarios y perfiles**
   - Maneja registros, roles y atributos del atleta.
   - Procesa fotos (redimensionado) y calcula edad automáticamente.
2. **Servicio de entrenamientos y asistencia**
   - CRUD de entrenamientos, cupos y calendario.
   - API para reservar/cancelar asistencia (control de concurrencia).
   - Envío de notificaciones (push/email) de recordatorios.
3. **Servicio de actividades**
   - Registro manual y sincronización con Strava (webhooks + polling).
   - Normaliza actividades (tipo, distancia, duración, calorías).
4. **Servicio de retos internos**
   - Configura retos, métricas y periodo.
   - Motor de agregación para ranking y progreso.
5. **Servicio de pagos**
   - Registro de estados (pendiente, validado, rechazado).
   - Almacenamiento de comprobantes y validaciones manuales.
6. **Integraciones externas**
   - Strava OAuth + webhooks.
   - Garmin Health API (fase 2) con almacenamiento seguro de tokens.

## Modelo de Datos (alto nivel)
- `users`: id, rol, email, hash, estado.
- `profiles`: user_id, nombre, apellido, fecha_nacimiento, pais, condicion_fisica, padecimientos, tipos_entrenamiento, documento, foto_url.
- `athlete_metrics`: marcas (distancias, tiempos, pesos), actualizado_en.
- `trainings`: id, entrenador_id, titulo, descripcion, fecha, duracion, cupos, ubicacion.
- `training_attendance`: training_id, athlete_id, estado (reservado, confirmado, completado).
- `activities`: id, athlete_id, origen (manual/strava/garmin), tipo, distancia, duracion, calorias, fecha.
- `challenges`: id, creador_id, tipo_metrica, objetivo, periodo_inicio/fin.
- `challenge_participants`: challenge_id, athlete_id, progreso, estado.
- `payments`: athlete_id, periodo, estado, comprobante_url, notas.
- `integrations`: athlete_id, proveedor, access_token, refresh_token, expiracion.

## API Inicial (ejemplos)
- `POST /auth/signup`, `POST /auth/login`.
- `GET/PUT /profiles/me`.
- `POST /trainings`, `GET /trainings`, `POST /trainings/:id/reservations`.
- `POST /activities`, `GET /activities`.
- `POST /challenges`, `GET /challenges`, `POST /challenges/:id/join`.
- `POST /payments`, `GET /payments/me`.
- `POST /integrations/strava/connect` (OAuth redirect).

## Flujos Clave
1. **Reserva de entrenamiento**
   - Atleta consulta calendario, ve cupos disponibles.
   - Solicita reserva → backend valida cupo → crea registro en `training_attendance` → confirma vía push/email.
2. **Sincronización Strava**
   - Atleta autoriza via OAuth.
   - Backend guarda tokens y configura webhook.
   - Al recibir evento, se consulta actividad detallada → se normaliza → se registra y actualiza retos.
3. **Retos internos**
   - Entrenador define reto (ej. 40 km/mes corriendo).
   - Motor de agregación suma actividades relevantes y actualiza progreso.
   - UI muestra ranking en tiempo real.

## Seguridad y Cumplimiento
- Cifrado TLS end-to-end.
- Hash de contraseñas con Argon2.
- Principio de privilegios mínimos en roles.
- Auditoría básica (logs de acciones críticas).
- Cumplimiento de GDPR/LFPDPPP: consentimiento explícito, derecho al olvido, almacenamiento seguro.

## Próximos Pasos Técnicos
1. Crear mono-repo (frontend + backend) o repos separados con documentación compartida.
2. Configurar plantillas de issue/PR y acciones de lint/test.
3. Definir contratos API detallados (OpenAPI/Swagger) y esquema de base de datos (Prisma migrations).
4. Prototipar UI en Figma para flujo principal.
