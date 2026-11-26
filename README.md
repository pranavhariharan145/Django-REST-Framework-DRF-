# Building a Secure Task Management REST API with Django REST Framework (DRF)

A RESTful Task API built with Django and Django REST Framework featuring `ModelSerializer`, `ModelViewSet`, `DefaultRouter`, token/session authentication, and custom object-level permissions (`IsOwnerOrReadOnly`).

---

## Visual Verification & Component Proof

### 1. Unauthenticated Request Blocked (`401 Unauthorized`)
Anonymous requests to `/api/tasks/` are rejected with `401 Unauthorized`.

![Unauthenticated GET /api/tasks/ returning 401 Unauthorized](screenshots/Screenshot%202026-11-26%20at%2021.33.30.png)

### 2. Browsable API Login (`/api-auth/login/`)
Session authentication login view and Django `runserver` request logs.

![DRF session login page at /api-auth/login/](screenshots/Screenshot%202026-11-26%20at%2021.35.32.png)

### 3. API Root via `DefaultRouter` (`/api/`)
`DefaultRouter` automatically exposes the root endpoint and registers the `tasks` resource route.

![DRF API Root showing tasks endpoint](screenshots/Screenshot%202026-11-26%20at%2021.41.22.png)

### 4. Create Task with `ModelSerializer` & Auto-Assigned `owner` (`201 Created`)
`TaskSerializer` serializes the `Task` fields and `perform_create` sets `owner` to the authenticated user.

![POST /api/tasks/ returning HTTP 201 Created with serialized task JSON](screenshots/Screenshot%202026-11-26%20at%2021.38.41.png)

### 5. Task Detail View & Update/Delete Controls (`/api/tasks/1/`)
Detail endpoint (`TaskViewSet`) serving task `1` with `PUT` and `DELETE` options for authorized owners.

![GET /api/tasks/1/ Task Instance view](screenshots/Screenshot%202026-11-26%20at%2021.42.03.png)

### 6. Token Authentication Endpoint (`/api/token-auth/`)
Exchanging credentials via `POST /api/token-auth/` returns an authentication token for API clients.

![POST /api/token-auth/ returning an auth token in the terminal](screenshots/Screenshot%202026-11-26%20at%2021.43.09.png)