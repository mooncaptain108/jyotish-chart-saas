"""Geocode service — place name to lat/lng/timezone."""
from __future__ import annotations

import os
from datetime import datetime

from geopy.geocoders import Nominatim
from timezonefinder import TimezoneFinder

import pytz


# Nominatim's usage policy requires a User-Agent that identifies the
# application (a library's stock one won't do); it doesn't require an email.
# Default: app name + project URL. Set NOMINATIM_CONTACT (e.g. an email) on
# the server to put a contact in its place -- kept out of the public repo.
_UA_CONTACT = os.environ.get("NOMINATIM_CONTACT", "").strip() or "+https://github.com/mooncaptain108/jyotish-chart-saas"
_geolocator = Nominatim(user_agent=f"jyotish-chart-saas/1.0 ({_UA_CONTACT})")
_tf = TimezoneFinder()


def tz_offset_for_date(iana_tz: str, date_str: str) -> dict:
    """Return the historically correct UTC offset and DST status for an IANA timezone on a given date.

    Uses noon on the given date to avoid DST transition ambiguity at midnight.

    Args:
        iana_tz:  IANA timezone string (e.g. "America/Los_Angeles").
        date_str: ISO date string (e.g. "1948-07-02").

    Returns:
        Dict with 'offset' (decimal hours) and 'dst' (bool, True if DST active).
    """
    tz = pytz.timezone(iana_tz)
    dt = datetime.strptime(date_str, "%Y-%m-%d").replace(hour=12)
    localized = tz.localize(dt)
    offset_hours = localized.utcoffset().total_seconds() / 3600
    dst_active = localized.dst().total_seconds() != 0
    return {"offset": offset_hours, "dst": dst_active}


# Short-name rules (end-user/owner request 2026-12-06): "Portland, OR, USA".
# State/province as its postal code in these countries, full name elsewhere.
_STATE_CODE_COUNTRIES = {"us", "ca", "au"}
_SHORT_COUNTRY = {"United States": "USA", "United Kingdom": "UK", "United Arab Emirates": "UAE"}


def short_place_name(raw: dict) -> str:
    """Tidy, consistently capitalised name for an atlas entry, from a
    Nominatim result (requested in English with addressdetails):
    place, state/province, country -- county/district levels dropped.

    - place: the matched object's own name (Brooklyn stays Brooklyn, not
      its city New York); falls back to the first part of display_name
    - state: postal code for US/Canada/Australia (US-OR -> OR); otherwise
      the full name, left out when it only repeats the place
      ("Tehran Province" for Tehran)
    - country: USA / UK / UAE short forms; left out for a city-state
      (Singapore)
    """
    a = raw.get("address") or {}
    name = (raw.get("name") or "").strip() or (raw.get("display_name") or "").split(",")[0].strip()
    parts = [name]
    cc = (a.get("country_code") or "").lower()
    state = (a.get("state") or "").strip()
    iso = (a.get("ISO3166-2-lvl4") or "").strip()
    if cc in _STATE_CODE_COUNTRIES and "-" in iso:
        parts.append(iso.split("-", 1)[1])
    elif state and not state.lower().startswith(name.lower()):
        parts.append(state)
    country = (a.get("country") or "").strip()
    if country and country.lower() != name.lower():
        parts.append(_SHORT_COUNTRY.get(country, country))
    return ", ".join(p for p in parts if p)


def geocode_place(place: str) -> dict | None:
    """Geocode a place name to latitude, longitude, and timezone.

    Args:
        place: Place name string (e.g. "New Delhi, India").

    Returns:
        Dict with place (Nominatim's full English address), name (short
        atlas name, see short_place_name), osm, latitude, longitude,
        timezone, timezone_offset -- or None if not found.
    """
    # English names (otherwise some places come back in local script --
    # Arabic, Farsi, Hindi seen) and the address in parts, for short_place_name.
    location = _geolocator.geocode(place, language="en", addressdetails=True)
    if location is None:
        return None

    lat = location.latitude
    lng = location.longitude

    tz_name = _tf.timezone_at(lat=lat, lng=lng)
    if tz_name is None:
        tz_name = "UTC"

    # Compute current UTC offset as a reference default (no birth date context here)
    tz = pytz.timezone(tz_name)
    now = datetime.now(tz)
    offset_hours = now.utcoffset().total_seconds() / 3600

    return {
        "place": location.address,
        "name": short_place_name(location.raw),
        # Permanent OpenStreetMap identity of the matched place, e.g.
        # "relation/186579" -- the same place however the search was typed.
        "osm": f"{location.raw.get('osm_type', '')}/{location.raw.get('osm_id', '')}".strip("/"),
        "latitude": round(lat, 6),
        "longitude": round(lng, 6),
        "timezone": tz_name,
        "timezone_offset": offset_hours,
    }


def tz_names_for_points(points: list[tuple[float, float]]) -> list[str | None]:
    """IANA timezone name for each (lat, lon) point, offline via timezonefinder.

    Used by chart Import to give auto-created atlas entries a DST-aware
    tzName. None where no zone is found (e.g. open ocean) or the point is
    out of range.
    """
    out: list[str | None] = []
    for lat, lon in points:
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            out.append(None)
            continue
        out.append(_tf.timezone_at(lat=lat, lng=lon))
    return out
