import pytest

from app import compare_prices

PRICES = {"North": 12, "Center": 9}


async def fake_price(shop):
    if shop not in PRICES:
        raise TimeoutError
    return PRICES[shop]


@pytest.mark.asyncio
async def test_all_the_shops_answer():
    assert await compare_prices(["North", "Center"], fake_price) == {"North": 12, "Center": 9}


@pytest.mark.asyncio
async def test_one_shop_does_not_answer():
    result = await compare_prices(["North", "South", "Center"], fake_price)
    assert result == {"North": 12, "South": None, "Center": 9}


@pytest.mark.asyncio
async def test_without_shops():
    assert await compare_prices([], fake_price) == {}
