from django.http import JsonResponse


def healthcheck(_: object) -> JsonResponse:
    return JsonResponse({"status": "ok"})
