import json
from datetime import datetime, timezone, timedelta


def lambda_handler(event, context):
    # Lee el parámetro ?nombre=... de la URL
    params = event.get("queryStringParameters") or {}
    nombre = params.get("nombre", "Alumno ESCOM")

    # Hora del centro de México (UTC-6, sin horario de verano)
    hora_mx = datetime.now(timezone(timedelta(hours=-6)))

    respuesta = {
        "nombre": nombre,
        "fecha_hora": hora_mx.strftime("%Y-%m-%d %H:%M:%S"),
        "proveedor_cloud": "Amazon Web Services (AWS Lambda)",
        "region": context.invoked_function_arn.split(":")[3],
        "mensaje": f"¡Bienvenido(a), {nombre}! Esta respuesta la generó una función serverless."
    }

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json; charset=utf-8"},
        "body": json.dumps(respuesta, ensure_ascii=False)
    }
