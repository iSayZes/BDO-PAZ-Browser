from __future__ import annotations

# PABR tables the client ships with a count of 0 and an empty string table
# (docs/file-formats/bss/empty_bss.md). Each file is 20 bytes on the live client.
# naktype holds records on an older client, which this handler rejects.
_LIVE_TABLES: tuple[str, ...] = (
    "audiorenewal.bss",
    "beginnerroadmaplinkurldata.bss",
    "cashproduct_discountperiodcheck.bss",
    "commonskill.bss",
    "dropuiurlinfo.bss",
    "enchantlightstone.bss",
    "fishinginfo.bss",
    "instancefieldenteroption.bss",
    "instancefieldmanagement.bss",
    "itembundle.bss",
    "lightstoneenchantgroup.bss",
    "naktype.bss",
    "normalgroupquest.bss",
    "openuiwhennak.bss",
    "preloadpcactioncharacter.bss",
    "shadowarenalist.bss",
    "skillselectuiinfo.bss",
    "spawngroup.bss",
    "tempcashstaticstatus.bss",
)

# Tables the live client no longer ships, all empty on client 1784. The hit point
# bar effects, the account rewards and the tutorial quests hold more than one
# count or a u64 one. productiondatatable holds records on clients 1559 to 1622,
# which this handler rejects.
GONE_PABR_TABLES: tuple[str, ...] = (
    "autochessnpccard.bss",
    "battleroyalehpbareffect.bss",
    "instancemission.bss",
    "productiondatatable.bss",
    "productionspawndatatable.bss",
    "shaauthority.bss",
    "shaauthoritytype.bss",
    "shadowarenaaccountreward.bss",
    "shadowarenaautogrowth.bss",
    "shadowarenadirectconsumeitem.bss",
    "shadowarenaitemcombinationindexlist.bss",
    "shadowarenaprofileicon.bss",
    "shadowarenateamkillcount.bss",
    "shadowarenatutorial.bss",
    "shadowarenatutorialquestno.bss",
    "shadowarenauseitemdata.bss",
    "siegeterritorypolicy.bss",
    "siegeterritorypolicyleveltable.bss",
)

EMPTY_PABR_TABLES: tuple[str, ...] = (*_LIVE_TABLES, *GONE_PABR_TABLES)
