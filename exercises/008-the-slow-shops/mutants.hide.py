"""Broken versions of app.py. Your tests should notice each one."""

MUTANTS = [
    (
        "a shop that doesn't answer",
        '''\
import asyncio


async def price_or_none(shop, ask_price):
    try:
        return await ask_price(shop)
    except KeyError:
        return None


async def compare_prices(shops, ask_price):
    prices = await asyncio.gather(*[price_or_none(shop, ask_price) for shop in shops])
    return dict(zip(shops, prices))
''',
    ),
    (
        "the price of a shop that doesn't answer",
        '''\
import asyncio


async def price_or_none(shop, ask_price):
    try:
        return await ask_price(shop)
    except TimeoutError:
        return 0


async def compare_prices(shops, ask_price):
    prices = await asyncio.gather(*[price_or_none(shop, ask_price) for shop in shops])
    return dict(zip(shops, prices))
''',
    ),
    (
        "the shops that did answer when another one fails",
        '''\
import asyncio


async def price_or_none(shop, ask_price):
    try:
        return await ask_price(shop)
    except TimeoutError:
        return None


async def compare_prices(shops, ask_price):
    prices = await asyncio.gather(*[price_or_none(shop, ask_price) for shop in shops])
    if None in prices:
        return dict.fromkeys(shops)
    return dict(zip(shops, prices))
''',
    ),
    (
        "which price belongs to each shop",
        '''\
import asyncio


async def price_or_none(shop, ask_price):
    try:
        return await ask_price(shop)
    except TimeoutError:
        return None


async def compare_prices(shops, ask_price):
    prices = await asyncio.gather(*[price_or_none(shop, ask_price) for shop in shops])
    return dict(zip(shops, reversed(prices)))
''',
    ),
    (
        "asking without shops",
        '''\
import asyncio


async def price_or_none(shop, ask_price):
    try:
        return await ask_price(shop)
    except TimeoutError:
        return None


async def compare_prices(shops, ask_price):
    if not shops:
        return None
    prices = await asyncio.gather(*[price_or_none(shop, ask_price) for shop in shops])
    return dict(zip(shops, prices))
''',
    ),
]
