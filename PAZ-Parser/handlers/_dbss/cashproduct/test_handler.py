from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_models import PazEntry
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    PaFieldTest,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)
from .handler import CashProductHandler
from .parser import parse_cashproduct_records


_TILE_DIR = "ui_texture/icon/new_icon/09_cash/03_product"
_DERIVED_DIR = "ui_texture/icon/new_icon/product_icon_png"

CASE = HandlerCase(
    handler_name="cashproduct.dbss",
    data_file="cashproduct.dbss",
    companion_files={"cashproductoffset.dbss": "cashproductoffset.dbss"},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["Product", "Item", "Description"],
    internal_path="gamecommondata/binary/cashproduct.dbss",
    tests=[
        SchemaTest(
            required_keys=[
                "product_id",
                "name_kr",
                "product_icon_path",
                "item_id",
                "product_item_key",
                "stack_count",
                "price",
                "price_type",
                "coupon_category",
                "purchase_count_limit",
                "reset_type",
                "web_keyword",
                "item_name",
                "icon_path",
                "product",
                "description",
            ],
        ),
        PaFieldTest(field="product"),
        PaFieldTest(field="description"),
        DeclaredCountTest(declared=header_count()),
        RangeTest(col="item_id", min_val=0, max_val=0xFFFFFF),
        RangeTest(col="price_type", min_val=0, max_val=3),
        RangeTest(col="purchase_subject", min_val=0, max_val=2),
        TargetTest(
            col="product_id",
            value=114415,
            expected={
                "product_icon_path": f"{_TILE_DIR}/00103985.dds",
                "item_id": 613110,
                # The displayed icon keys off the item, not the shop tile. No
                # index is installed under test, so this is the derived
                # fallback; the app resolves it through the item index.
                "icon_path": f"{_DERIVED_DIR}/00613110.png",
            },
        ),
        # Product ID, tile ID and item ID are three unrelated numbers; only this
        # file ties them together.
        TargetTest(
            col="product_id",
            value=117722,
            expected={
                "product_icon_path": f"{_TILE_DIR}/00105099.dds",
                "item_id": 340916,
                "item_name": "[Guardian] Shell Belle Outfit Set",
                "icon_path": f"{_DERIVED_DIR}/00340916.png",
            },
        ),
        # The product name comes from LOC type 50, not from the item: the item
        # is the bare pet, the product names its tier in colour.
        TargetTest(
            col="product_id",
            value=112655,
            expected={
                "product": "Polar Bear (Tier 3)",
                "_product_pa": "Polar Bear <PAColor0xffe9bd23>(Tier 3)<PAOldColor>",
            },
        ),
        # Rows under service code 12, which nearly every product uses, win over
        # the product's code 1 rows ("... (Used once per day)").
        TargetTest(
            col="product_id",
            value=21007,
            expected={"product": "[Loyalty] Unknown Dye Box"},
        ),
    ],
)


@pytest.fixture(scope="module")
def cashproduct_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_cashproduct_dbss(
    spec: Any,
    cashproduct_result: HandlerResult,
) -> None:
    cashproduct_result.check(spec)


def test_item_count_is_the_number_of_filled_slots(cashproduct_result: HandlerResult) -> None:
    wrong = [
        record["product_id"]
        for record in cashproduct_result.records
        if record["product_item_count"] != sum(1 for key in record["product_item_key"] if key)
    ]
    assert wrong == []


def test_sub_item_count_adds_up_the_bundled_products(cashproduct_result: HandlerResult) -> None:
    item_counts = {record["product_id"]: record["product_item_count"] for record in cashproduct_result.records}
    for record in cashproduct_result.records:
        expected = [item_counts[product] if product else 0 for product in record["sub_cash_product_no"]]
        assert record["sub_product_item_count"] == expected, record["product_id"]
        assert record["sub_item_count"] == sum(expected), record["product_id"]


def _text(value: str, encoding: str = "utf-16-le") -> bytes:
    return struct.pack("<Q", len(value)) + value.encode(encoding)


def _block(product_id: int, *, character_key: str, gallery: bool, web_page: bool) -> bytes:
    """A block with an icon, two items and a price. Every other value is zero, empty or -1."""
    slots = struct.pack("<10I10Q", 40, 41, *[0] * 8, 3, 1, *[0] * 8)
    parts = [
        struct.pack("<I", product_id), _text("이름"), _text("표시"), _text(""), _text(""),
        bytes(26), _text("") * 4, bytes(8), _text("Icon/a.dds", "ascii"), _text("") * 2,
        slots, struct.pack("<BII", 2, 5, 0), bytes(12),
        struct.pack(f"<H{character_key}HIIB", 0, 1234, 0, 2, 7, 2),
        struct.pack("<10h", 3, 1, *[-1] * 8), bytes(12 + 28 + 12), _text("getlevel()>55;"),
        struct.pack("<BQIIB", 2, 900, 0, 0, 1),
    ]
    if gallery:
        parts.append(b"\x01")
    if web_page:
        parts += [_text("styling"), _text("P1")]
    return b"".join(parts)


def _unreadable_block(product_id: int) -> bytes:
    """A block no full layout ends in: one byte short of the smallest one."""
    return _block(product_id, character_key="H", gallery=False, web_page=False)[:-1]


def _files(product_id: int, block: bytes) -> tuple[bytes, bytes]:
    return struct.pack("<I", 1) + block, struct.pack("<4I", 1, product_id, 4, len(block))


@pytest.mark.parametrize(
    ("character_key", "gallery", "web_page"),
    [("I", True, True), ("H", True, True), ("H", True, False), ("H", False, False)],
    ids=["layout 5", "layout 4", "layout 3", "layout 2"],
)
def test_full_layouts_read_a_block(character_key: str, gallery: bool, web_page: bool) -> None:
    block = _block(7, character_key=character_key, gallery=gallery, web_page=web_page)
    (record,) = parse_cashproduct_records(*_files(7, block))
    assert record["name_kr"] == "이름"
    assert record["show_window_character_key"] == 1234
    assert record["product_item_key"][:3] == [40, 41, 0]
    assert record["stack_count"][:3] == [3, 1, 0]
    assert record["coupon_category"] == {"main": 3, "middle": 1, "small": -1, "tiny": -1}
    assert (record["price_type"], record["price"]) == (2, 900)
    assert record["buy_condition"] == "getlevel()>55;"
    assert record["is_gallery"] == (1 if gallery else None)
    assert (record["web_keyword"], record["web_hash_id"]) == (("styling", "P1") if web_page else (None, None))


def test_other_clients_read_the_name_the_icon_and_the_first_item() -> None:
    (record,) = parse_cashproduct_records(*_files(7, _unreadable_block(7)))
    assert record["name_kr"] == "이름"
    assert record["package_icon"] == "Icon/a.dds"
    assert record["product_item_key"] == [40]
    assert record["price"] is None


def test_other_clients_render_with_dashes() -> None:
    data, offsets = _files(7, _unreadable_block(7))
    handler = CashProductHandler()
    entry = PazEntry("", CASE.internal_path, 0, 0, 0, 0, 0)
    records = handler.get_records(data, entry, {"cashproductoffset.dbss": offsets})
    assert "Icon" in handler.render_records_page(records, 0, 10)
