
"""
B1, part 1 — screening report access control.

A ScreeningReport belongs to a Tenant, a Tenant belongs to a Property,
and a Property belongs to a LandlordAccount.

A PropertyManager can access reports only within their own
LandlordAccount.
"""

from app.models import PropertyManager, ScreeningReport, Property, Tenant


def can_access_screening_report(
    actor: PropertyManager,
    report: ScreeningReport,
    *,
    properties: list[Property],
    tenants: list[Tenant],
) -> bool:
    """
    Return True if the PropertyManager may view the report.

    Fail closed if the tenant or property cannot be found.
    """

    tenant = next(
        (tenant for tenant in tenants if tenant.id == report.tenant_id),
        None,
    )

    if tenant is None:
        return False

    property_record = next(
        (prop for prop in properties if prop.id == tenant.property_id),
        None,
    )

    if property_record is None:
        return False

    return (
        actor.landlord_account_id
        == property_record.landlord_account_id
    )
