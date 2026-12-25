"""Layout of the worker trade company settings, `workertradecompany.bss`.

The other worker trade tables (`workertradeitem.bss`, `workertradeevent.bss`,
`workertradeeventnode.bss`, `workertrademainnode.bss`) have handlers of their
own. The names are the columns of the `EmployPrice_Table` sheet and the labels
follow its developer comments (workertradecompany_bss.md, Field Names).
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from _common.rate import rate_percent
from .layout import Framing, ValueField, ValueTable


_COMPANY_FIELDS = (
    ValueField("porter_price_dup", "q"),
    ValueField("carriage_price", "q", "carriagePrice"),
    ValueField("horse_price", "q", "luckyCharmPrice"),
    ValueField("porter_price", "q", "porterPrice"),
    ValueField("guard_price", "q", "guardPrice"),
    ValueField("exchange_rate", "I", "silverToCoinRate"),
    ValueField("coin_exchange_rate", "I", "coinToSilverRate"),
    ValueField("trader_price", "q", "tradeCompanyPrice"),
    ValueField("trader_min_speed", "I", "companyMinSpeed"),
    ValueField("trader_max_speed", "I", "companyMaxSpeed"),
    ValueField("trader_default_speed", "I", "companySpeed"),
    ValueField("trader_default_trunk", "f", "companyCargo"),
    ValueField("trader_default_luck", "f", "companyLuck"),
    ValueField("trader_default_defense", "f", "companyDefense"),
    ValueField("trader_increase_trunk", "I", "cargoPerCarriage"),
    ValueField("trader_increase_luck", "I", "luckPerCharm", display=rate_percent),
    ValueField("trader_increase_defense", "I", "defensePerGuard", display=rate_percent),
    ValueField("trader_decrease_speed", "I", "speedLossPerCarriage"),
    ValueField("worker_increase_speed", "I", "speedPerPorter"),
)


def _company(framing: Framing, clients: ClientRange) -> ValueTable:
    return ValueTable(
        "workertradecompany.bss",
        _COMPANY_FIELDS,
        framing=framing,
        count_key="tradeCompanySettings",
        clients=(clients,),
    )


# Layout 1 holds the same values with no magic, string table or trailer.
WORKER_TRADE_TABLES: tuple[ValueTable, ...] = (
    replace(
        _company(Framing.PABR, ClientRange(805, 3144)),
        older_layouts=(_company(Framing.BARE, ClientRange(485, 794)),),
    ),
)
