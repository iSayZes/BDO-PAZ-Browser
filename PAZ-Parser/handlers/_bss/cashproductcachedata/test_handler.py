from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_preview import set_handler_client
from tests.framework import DeclaredCountTest, HandlerCase, HandlerResult, SchemaTest, case_id, header_count, run_case

from .parser import FILE_NAME, LAYOUTS, parse_cashproductcachedata_records


# PABR magic, then the u32 row count.
_ROW_COUNT_AT = 4
_U32 = struct.Struct("<I")
# Product 52602 of client 1784: a Pearl costume for one class, in two category paths.
_PRODUCT_NO = 52602
_CONDITION = "checkUserType(2)"
_GUARDIAN_MASK = 1 << 5

# The live client ships the table with no rows, so the case checks the count
# and the shape of any row. The built files below check the row layout.
CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "product_no", "product_no_dup", "price_type", "price", "coupon_category", "offer_group", "product_tag", "is_main_product",
                "display_order", "product_item_count", "product_item_key0", "class_mask", "buy_condition_index",
                "buy_condition", "name", "category_text", "price_type_name", "item_text", "classes_text",
            ]
        ),
        DeclaredCountTest(declared=header_count(offset=_ROW_COUNT_AT)),
    ],
)


@pytest.fixture(scope="module")
def cashproductcachedata_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_cashproductcachedata_bss(spec: Any, cashproductcachedata_result: HandlerResult) -> None:
    cashproductcachedata_result.check(spec)


def _category(main: int, middle: int, padding: int) -> bytes:
    return struct.pack("<hhhhBB", main, middle, -1, -1, 0, padding)


def _row(layout: int = 4) -> bytes:
    """The row of product 52602 as Layout `layout` stores it, each older one with fewer fields."""
    head = struct.pack("<HH" if layout == 1 else "<II", _PRODUCT_NO, _PRODUCT_NO)
    head += struct.pack("<qqqqqBBQ", 0, -2, -2, -2, -2, 1, 2, 2200)
    head += bytes(8) if layout >= 3 else b""
    head += b"\1" if layout >= 4 else b""
    head += b"\0" if layout >= 5 else b""
    head += b"\1"
    categories = _category(4, 2, 0x00) + _category(-1, -1, 0x5C) + _category(9, 4, 0x01)
    tail = struct.pack("<BIIHIIBBQI", 4, 0, 330, 11, 1, 601012, 0, 1, _GUARDIAN_MASK, 1)
    return head + categories + tail


def _pabr(rows: bytes, row_count: int, strings: tuple[str, ...]) -> bytes:
    """The PABR file: the count and `rows`, then the UTF-8 string table and the trailer."""
    table = _U32.pack(len(strings)) + b"".join(
        struct.pack("<BI", 0, len(text)) + text.encode("utf-8") for text in strings
    )
    return b"PABR" + _U32.pack(row_count) + rows + table + _U32.pack(8 + len(rows)) + _U32.pack(0)


@pytest.mark.parametrize(
    ("number", "client", "row_size"), [(5, 2347, 132), (4, 1945, 131), (3, 1598, 130), (2, 1341, 122), (1, 1324, 118)]
)
def test_every_row_layout_reads_the_same_product(number: int, client: int, row_size: int) -> None:
    layout = next(layout for layout in LAYOUTS if layout.number == number)
    assert len(_row(number)) == layout.row_size == row_size
    set_handler_client(client)

    (record,) = parse_cashproductcachedata_records(_pabr(_row(number), 1, ("", _CONDITION)))

    assert (record["product_no"], record["product_no_dup"], record["price"]) == (_PRODUCT_NO, _PRODUCT_NO, 2200)
    assert (record["start_sell_time"], record["end_discount_time"]) == (-2, -2)
    assert (record["is_main_product"], record["product_tag"], record["class_mask"]) == (1, 4, _GUARDIAN_MASK)
    assert {name for name, value in record.items() if value is None} == layout.missing


def test_a_layout_4_row_reads_in_member_order() -> None:
    set_handler_client(1784)
    (record,) = parse_cashproductcachedata_records(_pabr(_row(), 1, ("", _CONDITION)))

    assert (record["product_no"], record["product_no_dup"]) == (_PRODUCT_NO, _PRODUCT_NO)
    assert (record["price_type"], record["price"], record["policy_able"]) == (2, 2200, 1)
    assert record["coupon_category"] == {
        "main": 4, "middle": 2, "small": -1, "tiny": -1, "unknown_08": 0, "padding_09": 0,
    }
    assert record["coupon_category_sub2"]["main"] == 9
    assert (record["product_tag"], record["display_order"], record["display_filter"]) == (4, 330, 11)
    assert (record["product_item_count"], record["product_item_key0"]) == (1, 601012)
    assert (record["adult"], record["class_mask"]) == (1, _GUARDIAN_MASK)
    assert (record["buy_condition_index"], record["buy_condition"]) == (1, _CONDITION)


def test_the_empty_live_table_reads_no_rows() -> None:
    set_handler_client(3537)
    assert parse_cashproductcachedata_records(_pabr(b"", 0, ())) == []


def test_rows_that_stop_short_of_the_string_table_raise() -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_cashproductcachedata_records(_pabr(_row(5) + bytes(1), 1, ("",)))
