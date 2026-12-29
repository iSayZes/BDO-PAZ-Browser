# `nakmessage_renewel.luac`

## Purpose

Draws the screen-wide messages (NAK) of `Panel_NakMessage_Renewel` and posts
their text to the system chat. The bytes follow
[`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

The row is `ToClient_GetNakMessageRenewelData(nakMessageType)`. The calls below
are the ones that name a field through the client they first appear on. The
other getters are in the notes of
[`nakmessagerenewelss.bss`](../bss/nakmessagerenewelss_bss.md).

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `ToClient_GetNakMessageRenewelData(nakMessageType)` | Row of the message | [`nakmessagerenewelss.bss`](../bss/nakmessagerenewelss_bss.md) `nak_message_type` | 3537 |
| `iconUV`, an argument of `FromClient_NakMessageRenewelRequest` | `x`, `y`, `z` and `w` cut the icon out of its texture (`setTextureUV_Func`) | [`nakmessagerenewelss.bss`](../bss/nakmessagerenewelss_bss.md) `icon_uv` | 2987, 3537 |
| `nakMessageData:getIconSize()` | `x` and `y` are the size of the icon control | [`nakmessagerenewelss.bss`](../bss/nakmessagerenewelss_bss.md) `icon_size` | 2995, 3537 |
| `nakMessageData:getIconSpanY()` | Vertical offset of the icon | [`nakmessagerenewelss.bss`](../bss/nakmessagerenewelss_bss.md) `icon_span_y` | 3537 |
| `nakMessageData:getChatSystemType()` | Type of the system chat line | [`nakmessagerenewelss.bss`](../bss/nakmessagerenewelss_bss.md) `chat_system_type` | 3381, 3537 |

## Enums Used

`__eNakPosition_Top` and `__eNakPosition_Center`, compared with
`getNakMessagePosition()`.

## Versions

The script first ships on client 2919.

- Client 2978: every icon is the part `0, 0, 42, 42` of its texture.
- Client 2987: the client passes `iconUV` and `iconSize` with the message.
- Client 2995: `getIconSize()` replaces the `iconSize` argument.
- Client 3381: `getChatSystemType()` is new. Client 3373 does not have it.

## Open Questions

### Which Field Is the Position

`getNakMessagePosition()` is compared with `__eNakPosition_Top` and
`__eNakPosition_Center`, and `_onlyChat` keeps a message off the screen. The
script does not show their values, so the fields behind them have no name.
