# ---------- Etapa 1: compilación ----------
FROM golang:1.23-alpine AS builder

WORKDIR /src
COPY main.go .
# Binario estático (sin dependencias de C) para que funcione en distroless
RUN CGO_ENABLED=0 go build -ldflags="-s -w" -o /app main.go

# ---------- Etapa 2: imagen final ----------
FROM gcr.io/distroless/static-debian12

# Solo se copia el binario compilado; el compilador se queda en la etapa 1
COPY --from=builder /app /app

EXPOSE 8080
USER nonroot:nonroot
ENTRYPOINT ["/app"]
