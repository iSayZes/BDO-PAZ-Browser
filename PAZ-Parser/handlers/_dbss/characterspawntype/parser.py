"""`characterspawntype.dbss`: one row of NPC role flags per character.

    u32 count | count x (character_id | u8[role_count] role flags)

Each flag byte is 0 or 1 and its index is the client's `CppEnums.SpawnType`
value. Layout 3 (client 3561 on) has a u32 `character_id` and 47 flags. The u16
`character_id` of the older layouts is followed by 46 flags in Layout 2
(clients 2335 to 3537) and by the first 42 in Layout 1 (clients 1421 to 1892).
Nothing in the file names its layout, so it is read with the first layout, in
client order, whose rows end at the last byte. Full layout in
docs/file-formats/dbss/characterspawntype_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import counted_row_values

FILE_NAME = "characterspawntype.dbss"

# CppEnums.SpawnType from luacscript/x64/include/global_define_cpp_enum.luac,
# without the "eSpawnType_" prefix and in the client's spelling. The enum skips
# value 41, which still appears in the data, and ends at 45. Client 3561 stores
# a flag for value 46 too, 0 on every record, so it has no name here.
SPAWN_TYPE_NAMES: tuple[str, ...] = (
    "NormalNpc", "SkillTrainer", "ItemRepairer", "ShopMerchant", "ImportantNpc",
    "TradeMerchant", "WareHouse", "Stable", "Wharf", "Transfer",
    "Intimacy", "Guild", "Explorer", "Inn", "Auction",
    "Mating", "Potion", "Weapon", "Jewel", "Furniture",
    "Collect", "Fish", "Worker", "Alchemy", "GuildShop",
    "ItemMarket", "TerritorySupply", "TerritoryTrade", "Smuggle", "Cook",
    "PC", "Grocery", "RandomShop", "SupplyShop", "RandomShopDay",
    "FishSupplyShop", "GuildSupplyShop", "GuildStable", "GuildWharf", "PcRoomStable",
    "Instrument", "Unknown41", "TraningVehicleShop", "AbyssOneEnterPosGuide", "ChangeMarniStone",
    "ChurchBuff",
)
# Flags of the newest record.
ROLE_COUNT = 47


@dataclass(frozen=True)
class SpawnTypeLayout:
    """One documented Record shape. `number` is its Layout N in the doc."""

    number: int
    # Flags per record: SpawnType values 0 to role_count - 1.
    role_count: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # `struct` code of character_id.
    id_code: str = "H"

    @property
    def record(self) -> struct.Struct:
        return struct.Struct(f"<{self.id_code}{self.role_count}s")


# Newest first. Layout 1 stops before TraningVehicleShop (42).
LAYOUTS = (
    SpawnTypeLayout(3, ROLE_COUNT, (ClientRange(WIDE_KEY_CLIENT),), id_code="I"),
    SpawnTypeLayout(2, 46, (ClientRange(2335, LAST_NARROW_KEY_CLIENT),)),
    SpawnTypeLayout(1, 42, (ClientRange(1421, 1892),)),
)


def _parse_layout(data: bytes, layout: SpawnTypeLayout) -> list[dict]:
    return [
        {"character_id": character_id, "roles": list(roles)}
        for character_id, roles in counted_row_values(data, layout.record, FILE_NAME)
    ]


def parse_characterspawntype_records(data: bytes) -> list[dict]:
    """Every record in file order: `character_id` and its role flags, one per
    SpawnType value the record's layout holds (47, 46 or 42).

    Raises ValueError, naming where each layout broke, when no layout's rows
    end at the last byte of the file.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, layout))
