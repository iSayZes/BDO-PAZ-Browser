# `panel_ingamecashshop.luac`

## Purpose

The Pearl Shop window: its category tabs and sub tabs, the product list with
price, tag and remaining sale or discount time, and the product detail panel.
Its `source` is `window\ingamecashshop\panel_ingamecashshop.lua`. The bytes
follow [`luascript_luac.md`](luascript_luac.md). On client 3561 the script is
298,270 bytes.

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `getCashCategoryName(main, middle)` | Text of the tabs and sub tabs | [`cashproductcategory.dbss`](../dbss/cashproductcategory_dbss.md) `name_kr` | 3561 |
| `getHighLightCategoryNo(mainKey)` | Opens this sub tab with the main tab when it exists | [`cashproductcategory.dbss`](../dbss/cashproductcategory_dbss.md) `highlight_category_key` | 3561 |
| `ToClient_GetEventCategoryStaticStatusWrapperByKeyRaw(key)` | Opens the event cart when one of the tab's two events exists | [`eventcategory.dbss`](../dbss/eventcategory_dbss.md) rows | 3561 |
| `getTag()` | Tag texture of the product: `CashShop_03.dds` up to `6`, `CashShop_04.dds` for `7`, `CashShop_05.dds` from `8` on. Hides tags `4` and `5` while a defined discount does not apply | [`cashproductcachedata.bss`](../bss/cashproductcachedata_bss.md) `product_tag` | 3561 |
| `getStartSellTime()`, `getEndSellTime()` | Sale period line, only when `isApplySellTimeLimit()` is true | [`cashproductcachedata.bss`](../bss/cashproductcachedata_bss.md) `start_sell_time`, `end_sell_time` | 3561 |
| `getStartDiscountTime()`, `getEndDiscountTime()` | Discount period line, only when `isApplyDiscount()` is true | [`cashproductcachedata.bss`](../bss/cashproductcachedata_bss.md) `start_discount_time`, `end_discount_time` | 3561 |

## Enums Used

`CppEnums.CashProductCategory` names the main category keys, with
`eCashProductCategory_Pearl` and `_Mileage` picking the price icon.
`CppEnums.CashProductCategoryNo_Undefined` asks `getCashCategoryName` for the
name of a main category.

## Versions

Client 504 ships the script with `getTag()` and `getStartDiscountTime()`. The
script of client 911 does not call `getHighLightCategoryNo`, and that of client
1313 does not call `getStartSellTime()`.
