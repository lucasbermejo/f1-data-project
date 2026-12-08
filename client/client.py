import asyncio
from api_circuitos.client import Client
from api_circuitos.api.circuitos import get_circuitos, post_circuitos, delete_circuitos_id
from api_circuitos.models.new_circuito import NewCircuito

URL_BASE = "http://127.0.0.1:5000"
URL_BASE_API = f"{URL_BASE}/api/v1"

USER_ID = "640bc0d2-fa25-4bdc-992c-023218bd1bac"

async def main():
    client = Client(base_url=URL_BASE_API, headers={"X-User-Id": USER_ID})

    response = await get_circuitos.asyncio_detailed(client=client)
    if response.status_code == 200:
        print(response.status_code)
        print(response.parsed)
    else:
        print(response.status_code)
        print(response.content)

    nuevo = NewCircuito(
        nombre="Circuito de Monza",
        ubicacion="Italia",
        tipo_circuito="permanente",
        longitud=5.793,
        drs=2
    )
    response = await post_circuitos.asyncio_detailed(client=client, body=nuevo)
    if response.status_code == 201:
        print(response.status_code)
        print(response.parsed)
        circuito_id = response.parsed.id
    else:
        print(response.status_code)
        print(response.content)
        circuito_id = None

    if circuito_id:
        response = await delete_circuitos_id.asyncio_detailed(client=client, id=circuito_id)
        print(response.status_code)
        print(response.parsed)

if __name__ == '__main__':
    asyncio.run(main())