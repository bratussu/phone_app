from logging import getLogger

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.docs import get_swagger_ui_html, get_redoc_html
from fastapi.openapi.utils import get_openapi
from fastapi.responses import ORJSONResponse
from fastapi.staticfiles import StaticFiles

from services.api.endpoints import request as request_ep
from settings import STATIC_DIR

log = getLogger(__name__)

app = FastAPI(
        docs_url=None,
        redoc_url=None,
        default_response_class=ORJSONResponse,
    )

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.include_router(request_ep.router, prefix='/address')

def custom_openapi():
    """Нужен, чтобы убрать 422 response во всех запросах API документации"""

    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Spark Gate API",
        version="1.0.0",
        description="Описывает все эндпоинты проекта spark-gate",
        routes=app.routes,
    )
    # Удаляем код ответа 422 из всех эндпоинтов
    for path in openapi_schema["paths"].values():
        for method in path.values():
            if "422" in method["responses"]:
                del method["responses"]["422"]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

# --------Обработка ошибок---------

# Все ошибки кроме ошибок http и валидации обрабатываем как с кодом 500, неизвестная ошибка
# Это нужно что бы пользователю апи не летели ошибки связанные с кодом.
@app.exception_handler(Exception)
async def exception_handler(_, exc) -> ORJSONResponse:
    return ORJSONResponse({"message": "Неизвестная ошибка сервера"}, status_code=500)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_, exc) -> ORJSONResponse:
    exc_data = exc.args[0][0]
    # Обработка сообщения ошибки для pydantic случая
    message = exc_data['msg'] if not exc_data['msg'][:13] == 'Value error, ' else exc_data['msg'][13:]
    return ORJSONResponse({"code": 400, "message": message, "payload": {}},
                          status_code=400)

# --------Статичный свагер---------

@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Swagger UI",
        oauth2_redirect_url=app.swagger_ui_oauth2_redirect_url,
        swagger_js_url="/static/swagger-ui-bundle.js",
        swagger_css_url="/static/swagger-ui.css",
    )

@app.get("/redoc", include_in_schema=False)
async def redoc_html():
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title=app.title + " - ReDoc",
        redoc_js_url="/static/redoc.standalone.js",
    )
