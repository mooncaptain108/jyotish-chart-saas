"""short_place_name: tidy atlas names from Nominatim results (English,
addressdetails). Results below are trimmed copies of real responses
(2026-12-06), so no network is used."""
from services.geocode_service import short_place_name


def r(name, cc, country, state=None, iso=None, **extra):
    a = {"country_code": cc, "country": country, **extra}
    if state:
        a["state"] = state
    if iso:
        a["ISO3166-2-lvl4"] = iso
    return {"name": name, "address": a, "display_name": name}


def test_us_state_code_and_short_country():
    assert short_place_name(r("Portland", "us", "United States", "Oregon", "US-OR", county="Multnomah County")) == "Portland, OR, USA"


def test_place_name_not_city_field():
    # Brooklyn's address.city is New York; the place itself is Brooklyn.
    assert short_place_name(r("Brooklyn", "us", "United States", "New York", "US-NY", city="New York")) == "Brooklyn, NY, USA"


def test_canada_australia_codes():
    assert short_place_name(r("Toronto", "ca", "Canada", "Ontario", "CA-ON")) == "Toronto, ON, Canada"
    assert short_place_name(r("Sydney", "au", "Australia", "New South Wales", "AU-NSW")) == "Sydney, NSW, Australia"


def test_full_state_elsewhere():
    assert short_place_name(r("Kolkata", "in", "India", "West Bengal", "IN-WB")) == "Kolkata, West Bengal, India"
    assert short_place_name(r("Greater London", "gb", "United Kingdom", "England", "GB-ENG")) == "Greater London, England, UK"


def test_state_repeating_the_place_is_dropped():
    assert short_place_name(r("Tehran", "ir", "Iran", "Tehran Province", "IR-23")) == "Tehran, Iran"
    assert short_place_name(r("Riyadh", "sa", "Saudi Arabia", "Riyadh Region", "SA-01")) == "Riyadh, Saudi Arabia"


def test_city_state():
    assert short_place_name(r("Singapore", "sg", "Singapore")) == "Singapore"


def test_uae_and_missing_name_fallback():
    assert short_place_name(r("Dubai", "ae", "United Arab Emirates", "Dubai", "AE-DU")) == "Dubai, UAE"
    raw = {"name": "", "display_name": "Somewhere, Some State, India", "address": {"country_code": "in", "country": "India", "state": "Some State"}}
    assert short_place_name(raw) == "Somewhere, Some State, India"
