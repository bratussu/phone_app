import uvicorn

from services.api.api_config import app



if __name__ == '__main__':
    # Для запуска нужен Redis и настроенный под него .env
    uvicorn.run(app, port=8001, host="0.0.0.0", proxy_headers=True, forwarded_allow_ips='*', loop='uvloop')
