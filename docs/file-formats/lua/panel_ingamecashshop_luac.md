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
| `getWebKeyword()`, `getWebHashID()` | Shows the Web button when both are filled and passes them to [`panel_window_expiriencewiki_all_2.luac`](panel_window_expiriencewiki_all_2_luac.md) | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `web_keyword`, `web_hash_id` | 3561 |
| `getEventCartType()` | Enables the event cart buttons: `0` or `1` the list one, `0` or `2` the slot one | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `event_cart_apply_type` | 3561 |
| `getDisplayFilterKey()`, `getOrder()` | Sorts the products of an offer group by them. `1` and `11` of the first get a large button | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `display_filter`, `display_order` | 3561 |
| `getOfferGroup()` | Lists the products of the same group | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `offer_group` | 3561 |
| `getCashPurchaseLimitType()`, `getLimitedType()` | Purchase limit line, with the reset text when the second is above `0` | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `purchase_subject`, `reset_type` | 3561 |
| `getItemListCount()`, `getSubItemListCount()` | Number of item icons in the detail panel | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `product_item_count`, `sub_item_count` | 3561 |
| `chooseCashCount()`, `getChooseCashByIndex(index)` | Lists the products the buyer picks from | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `choose_product` | 3561 |
| `getGuildGiveawayKey()` | Shows the guild gift items when it is defined | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `guild_product` | 3561 |
| `isDisplayCashProductPolicy()` | Shows the text `PANEL_INGAMECASHSHOP_RELAUNCH` | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `policy_able` | 3561 |
| `getDiscountPercent()` | Discount text next to the price while the discount applies | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `display_percent` | 3561 |
| `isAdultProduct()` | Refuses the purchase for a player who is not an adult | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `adult` | 3561 |

## Enums Used

`CppEnums.CashPurchaseLimitType` picks the purchase limit text: `AtCharacter` per
character, `AtAccount` per family.

`CppEnums.CashProductCategory` names the main category keys, with
`eCashProductCategory_Pearl` and `_Mileage` picking the price icon.
`CppEnums.CashProductCategoryNo_Undefined` asks `getCashCategoryName` for the
name of a main category.

## Versions

Client 504 ships the script with `getTag()` and `getStartDiscountTime()`. The
script of client 911 does not call `getHighLightCategoryNo`, and that of client
1313 does not call `getStartSellTime()`. It calls
`getWebKeyword()` from client 2794 on, client 2783 does not.
