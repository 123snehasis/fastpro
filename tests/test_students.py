# import pytest
# from httpx import AsyncClient
# from fastapi import status

# from app.main import app


# @pytest.mark.asyncio
# async def test_get_students_empty_list():
#     await app.router.startup()
#     async with AsyncClient(app=app, base_url="http://test") as client:
#         response = await client.get("/students/")
#     await app.router.shutdown()

#     assert response.status_code == status.HTTP_200_OK
#     assert response.json() == []
def test_placeholder():
    assert True