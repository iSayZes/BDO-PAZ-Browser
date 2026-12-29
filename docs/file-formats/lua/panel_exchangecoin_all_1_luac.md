# `panel_exchangecoin_all_1.luac`

## Purpose

Fills the coin list and the reward list of the coin exchange window
(`Panel_ExchangeCoin_All`). The bytes follow
[`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `ToClient_isSealedCoin(coinItemKey)` | For a sealed coin, shows the tax-free icon (`ShowTextFreeIcon()`) on cash rewards that can be registered on the market, while `_ContentsGroup_TexFreeRenewal` is on | [`exchangecoin.bss`](../bss/exchangecoin_bss.md) `is_sealed_coin` | 3111, 3537 |
| `ToClient_getNeedCoinCount(coinItemKey, index, exchangeType)` | Coins one exchange costs | [`exchangecoin.bss`](../bss/exchangecoin_bss.md) `need_coin_count` | 3537 |

## Versions

The script first ships on client 2453. `ToClient_isSealedCoin` is new on client
3111 and missing on client 3103.
