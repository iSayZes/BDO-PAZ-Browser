# `panel_solrare_matching_1.luac`

## Purpose

The Arena of Solare matching window (`Panel_Window_Solrare_Matching`): the
player's rating, rank tier and record, the recent matches and, from client
3537 on, a footprint mode with the Solare footprint score, record and tier.
Its `source` is `window\solrare\panel_solrare_matching_1.lua`. The bytes
follow [`luascript_luac.md`](luascript_luac.md); on client 3537 the script
is 70,935 bytes.

## Calls Into Client Data

| Call                                                       | What the script does with it                                              | Format doc field                                                                                              | Client |
| ---------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------ |
| `ToClient_GetSolareRankTierOption(gameMode, rating, rank)` | The rank tier of the player; `getDescription()` is its name in the `GAME` sheet | [`solareoptionstaticstatusmanager.bss`](../bss/solareoptionstaticstatusmanager_bss.md) Tier `description` | 3537   |
| `ToClient_GetSolareFootPrintStaticStatus(score, winCount)` | The footprint tier of the player's footprint score and win count          | [`solareoptionstaticstatusmanager.bss`](../bss/solareoptionstaticstatusmanager_bss.md) Footprint Tier `unknown_08`?, `unknown_0c`? | 3537 |
| `solareFootPrintStaticStatus:getEmblemTextureID()`         | Texture of the rank icon in footprint mode                                | [`solareoptionstaticstatusmanager.bss`](../bss/solareoptionstaticstatusmanager_bss.md) Footprint Tier `emblem_texture` | 3537 |
| `solareFootPrintStaticStatus:getName()`                    | Tier name, through `PAGetString(Defines.StringSheet_RESOURCE, ...)`       | [`solareoptionstaticstatusmanager.bss`](../bss/solareoptionstaticstatusmanager_bss.md) Footprint Tier `name` | 3537   |

## Versions

Client 2726 ships the script first. Client 3537 adds the footprint mode: `ToClient_GetSolareFootPrintScore`,
`ToClient_GetSolareFootPrintWinCount`, `_DrawCount`, `_LoseCount` and
`ToClient_GetSolareFootPrintStaticStatus`, the same client where
`solareoptionstaticstatusmanager.bss` gains its footprint tiers (Layout 7). The
script of client 3482 reads `ToClient_GetSolareRankTierOption` and none of the
footprint calls.

## Open Questions

### Which Footprint Value Is the Score

`ToClient_GetSolareFootPrintStaticStatus` takes the score first and the
win count second, and the Footprint Tier stores two rising u32 values; the
order they match the arguments in is not confirmed (Open Questions of the
table doc).
