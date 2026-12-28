import asyncio


async def price_or_none(shop, ask_price):
    try:
        return await ask_price(shop)
    except TimeoutError:
        return None


async def compare_prices(shops, ask_price):
    prices = await asyncio.gather(*[price_or_none(shop, ask_price) for shop in shops])
    return dict(zip(shops, prices))

if __name__ == "__main__":

    async def ask_real_shop(shop):
        await asyncio.sleep(1)  # Simulates the wait for a server
        return len(shop) * 2

    print(asyncio.run(compare_prices(["North", "Center"], ask_real_shop)))
