# Guía: Publicar imagen en Docker Hub

## Paso 1: Crear cuenta en Docker Hub (si no la tienes)

Ve a https://hub.docker.com/signup y crea una cuenta gratuita con tu usuario.

## Paso 2: Login desde PowerShell

```powershell
docker login
# Te pedirá usuario y contraseña
# una vez autenticado, puedes ver:
docker images | findstr safetext
```

## Paso 3: Etiquetar la imagen para Docker Hub

```powershell
# formato: docker tag <imagen-local> <usuario-dockerhub>/<nombre-repo>:<tag>
docker tag safetext-pii:local GaboLarrazabal13/safetext-pii:latest
docker tag safetext-pii:local GaboLarrazabal13/safetext-pii:v1.0.0
```

Reemplaza `GaboLarrazabal13` con tu usuario de Docker Hub.

## Paso 4: Empujar la imagen a Docker Hub

```powershell
# push de la versión latest
docker push GaboLarrazabal13/safetext-pii:latest

# push de version numbered
docker push GaboLarrazabal13/safetext-pii:v1.0.0
```

Esto tardará unos minutos (la imagen tiene ~600MB).

## Paso 5: Verificar en Docker Hub

Ve a https://hub.docker.com/r/GaboLarrazabal13/safetext-pii

Verás tus imágenes listadas como `latest` y `v1.0.0`.

## Paso 6: Usar la imagen desde Docker Hub

Luego tú o cualquier otro puede hacer:

```powershell
docker pull GaboLarrazabal13/safetext-pii:latest
docker run -p 8501:8501 GaboLarrazabal13/safetext-pii:latest
```

## Script automático (opcional)

```powershell
# todo en uno:
$USER = "GaboLarrazabal13"
docker tag safetext-pii:local $USER/safetext-pii:latest
docker push $USER/safetext-pii:latest
echo "✓ Publicado en Docker Hub: $USER/safetext-pii:latest"
```
