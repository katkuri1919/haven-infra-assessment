
"""
Tests for screening report access control.

A PropertyManager must only access reports belonging to
their own LandlordAccount.
"""

from app.access_control import can_access_screening_report


def test_property_manager_denied_access_to_another_landlord_report(
    property_managers,
    properties,
    tenants,
    screening_reports,
):
    actor = property_managers[0]  # pm-001, landlord la-001
    report = screening_reports[1]  # rep-002, landlord la-002

    assert can_access_screening_report(
        actor,
        report,
        properties=properties,
        tenants=tenants,
    ) is False


def test_property_manager_allowed_access_to_own_landlord_report(
    property_managers,
    properties,
    tenants,
    screening_reports,
):
    actor = property_managers[0]  # pm-001, landlord la-001
    report = screening_reports[0]  # rep-001, landlord la-001

    assert can_access_screening_report(
        actor,
        report,
        properties=properties,
        tenants=tenants,
    ) is True
