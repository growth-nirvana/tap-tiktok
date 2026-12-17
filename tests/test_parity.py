"""Fivetran parity (v1.3.0-aria.2): every entity field, the extra metrics, and the ad group,
audience, hourly, lifetime, Smart+ and location streams. TikTok is mocked with the shapes its
v1.3 API returned on 2026-12-17."""

import io
import json
import re
from contextlib import redirect_stdout
from urllib.parse import parse_qs, urlparse

import pytest
import requests_mock

from tap_tiktok.fields import AD_FIELDS, ADGROUP_FIELDS, CAMPAIGN_FIELDS
from tap_tiktok.streams import HOURLY_METRICS
from tap_tiktok.tap import TapTikTok

ADVERTISER = "7363717811379847169"
API = "https://business-api.tiktok.com/open_api/v1.3"
REPORT = re.compile(r"^https://business-api.tiktok.com/open_api/v1.3/report/integrated/get/")


def _tap(**extra):
    config = {"access_token": "t", "advertiser_ids": ADVERTISER, "start_date": "2026-12-09T00:00:00Z",
              "end_date": "2026-12-10T00:00:00Z", "lookback": 0, "include_deleted": True, **extra}
    return TapTikTok(config=config, parse_env_config=False)


def _records(tap, stream_name):
    """Sync one stream; its RECORD messages' data."""
    stream = tap.streams[stream_name]
    for name, other in tap.streams.items():
        other.selected = name == stream_name
    out = io.StringIO()
    with redirect_stdout(out):
        stream.sync()
    messages = [json.loads(line) for line in out.getvalue().splitlines() if line.startswith("{")]
    return [m["record"] for m in messages if m["type"] == "RECORD"]


def _query(request):
    return {k: v[0] for k, v in parse_qs(urlparse(request.url).query).items()}


def _ok(rows, page=1, total_page=1, key="list"):
    return {"code": 0, "message": "OK", "request_id": "r", "data": {key: rows, "page_info": {"page": page, "total_page": total_page}}}


def test_entity_streams_ask_for_every_field_and_keep_them():
    campaign = {"campaign_id": "1884588017346561", "advertiser_id": ADVERTISER, "operation_status": "ENABLE",
                "secondary_status": "CAMPAIGN_STATUS_ENABLE", "budget_optimize_on": True, "bid_type": "BID_TYPE_NO_BID",
                "optimization_goal": "CLICK", "campaign_automation_type": "UPGRADED_SMART_PLUS", "special_industries": ["HOUSING"],
                "create_time": "2026-12-14 21:19:52", "modify_time": "2026-12-14 21:22:15", "budget": 945}
    tap = _tap()
    with requests_mock.Mocker() as m:
        m.get(f"{API}/campaign/get/", json=_ok([campaign]))
        rows = _records(tap, "campaigns")
        sent = _query(m.request_history[0])
    assert json.loads(sent["fields"]) == CAMPAIGN_FIELDS
    assert json.loads(sent["filtering"]) == {"primary_status": "STATUS_ALL"}
    row = rows[0]
    assert row["operation_status"] == "ENABLE" and row["secondary_status"] == "CAMPAIGN_STATUS_ENABLE"
    assert row["budget_optimize_on"] is True and row["optimization_goal"] == "CLICK"
    assert row["special_industries"] == ["HOUSING"]  # loads as JSON text
    for stream, fields in (("ad_groups", ADGROUP_FIELDS), ("ads", AD_FIELDS)):
        assert set(fields) <= set(tap.streams[stream].schema["properties"]), stream


def test_ads_keep_smart_plus_creatives():
    ad = {"ad_id": "1869557046148401", "smart_plus_ad_id": "1866989360837841", "advertiser_id": ADVERTISER,
          "campaign_automation_type": "UPGRADED_SMART_PLUS_CREATIVE", "image_ids": ["a"], "utm_params": [{"key": "utm_source", "value": "tiktok"}]}
    with requests_mock.Mocker() as m:
        m.get(f"{API}/ad/get/", json=_ok([ad]))
        rows = _records(_tap(), "ads")
    assert rows[0]["smart_plus_ad_id"] == "1866989360837841"
    assert rows[0]["utm_params"] == [{"key": "utm_source", "value": "tiktok"}]


def test_daily_metrics_include_the_fivetran_extras():
    def answer(request, context):
        q = _query(request)
        metrics = json.loads(q["metrics"])
        return _ok([{"dimensions": {"ad_id": "1", "stat_time_day": "2026-12-09 00:00:00"}, "metrics": {k: "0" for k in metrics}}])

    with requests_mock.Mocker() as m:
        m.get(REPORT, json=answer)
        rows = _records(_tap(), "ads_page_event_metrics_by_day")
        asked = json.loads(_query(m.request_history[0])["metrics"])
    assert "onsite_shopping" in asked and "total_on_web_subscribe_value" in asked
    assert rows[0]["onsite_initiate_checkout_count"] == 0.0


def test_hourly_asks_one_day_at_a_time_in_metric_chunks_joined_per_hour():
    def answer(request, context):
        q = _query(request)
        assert q["start_date"] == q["end_date"]  # one day per request
        assert json.loads(q["dimensions"]) == ["adgroup_id", "stat_time_hour"]
        assert q["data_level"] == "AUCTION_ADGROUP"
        metrics = json.loads(q["metrics"])
        assert len(metrics) <= 100
        return _ok([{"dimensions": {"adgroup_id": "9", "stat_time_hour": f"{q['start_date']} 16:00:00"}, "metrics": {k: "1" for k in metrics}}])

    with requests_mock.Mocker() as m:
        m.get(REPORT, json=answer)
        rows = _records(_tap(), "ad_groups_metrics_by_hour")
        days = sorted({_query(r)["start_date"] for r in m.request_history})
    assert days == ["2026-12-09", "2026-12-10"]
    assert len(rows) == 2
    assert set(HOURLY_METRICS) <= set(rows[0])  # every chunk joined into the one row


def test_lifetime_has_no_dates():
    def answer(request, context):
        q = _query(request)
        assert q["query_lifetime"] == "true" and "start_date" not in q and "end_date" not in q
        metrics = json.loads(q["metrics"])
        return _ok([{"dimensions": {"campaign_id": "5"}, "metrics": {k: "2" for k in metrics}}])

    with requests_mock.Mocker() as m:
        m.get(REPORT, json=answer)
        rows = _records(_tap(), "campaigns_lifetime_metrics")
    assert len(rows) == 1 and rows[0]["campaign_id"] == "5" and rows[0]["spend"] == 2.0


@pytest.mark.parametrize("stream,dims", [
    ("ads_age_gender_metrics_by_day", ["ad_id", "stat_time_day", "age", "gender"]),
    ("campaigns_country_metrics_by_day", ["campaign_id", "stat_time_day", "country_code"]),
    ("ads_language_metrics_by_day", ["ad_id", "stat_time_day", "language"]),
    ("campaigns_platform_metrics_by_day", ["campaign_id", "stat_time_day", "platform"]),
])
def test_audience_reports(stream, dims):
    def answer(request, context):
        q = _query(request)
        assert q["report_type"] == "AUDIENCE" and json.loads(q["dimensions"]) == dims
        return _ok([{"dimensions": {d: "x" for d in dims} | {"stat_time_day": "2026-12-09 00:00:00"}, "metrics": {"spend": "3"}}])

    with requests_mock.Mocker() as m:
        m.get(REPORT, json=answer)
        rows = _records(_tap(), stream)
    assert rows and rows[0]["spend"] == 3.0 and all(d in rows[0] for d in dims)


def test_smart_plus_ads_pages_of_100():
    ad = {"smart_plus_ad_id": "1884588173805873", "advertiser_id": ADVERTISER, "creative_list": [{"ad_material_id": "1"}],
          "ad_configuration": {"dark_post_status": "ON"}, "create_time": "2026-12-14 21:25:46"}
    with requests_mock.Mocker() as m:
        m.get(f"{API}/smart_plus/ad/get/", [{"json": _ok([ad], 1, 2)}, {"json": _ok([ad | {"smart_plus_ad_id": "2"}], 2, 2)}])
        rows = _records(_tap(), "smart_plus_ads")
        sizes = {_query(r)["page_size"] for r in m.request_history}
    assert sizes == {"100"} and [r["smart_plus_ad_id"] for r in rows] == ["1884588173805873", "2"]
    assert rows[0]["creative_list"] == [{"ad_material_id": "1"}]


def test_locations():
    region = {"area_type": "ADMIN", "level": "COUNTRY", "location_id": "3658394", "name": "Ecuador",
              "next_level_ids": ["3659852"], "parent_id": "0", "region_code": "EC", "support_below_18": True}
    with requests_mock.Mocker() as m:
        m.get(f"{API}/tool/region/", json={"code": 0, "message": "OK", "data": {"region_info": [region]}})
        rows = _records(_tap(), "locations")
    assert rows == [region | {"advertiser_id": ADVERTISER}]


def test_a_query_too_large_is_asked_again_for_fewer_days_then_fewer_metrics():
    """TikTok's 40067 ("Your query is too large") on ads_language_metrics_by_day over 30 days
    (UIDE, 2026-12-17): the stream halves the window down to one day, then the metrics, and every
    row comes out once with every metric."""
    def answer(request, context):
        q = _query(request)
        days = (int(q["end_date"][-2:]) - int(q["start_date"][-2:])) + 1
        metrics = json.loads(q["metrics"])
        if days > 2 or (q["start_date"] == "2026-12-03" and len(metrics) > 10):
            return {"code": 40067, "message": "Your query is too large", "request_id": "x", "data": {}}
        rows = []
        for d in range(int(q["start_date"][-2:]), int(q["end_date"][-2:]) + 1):
            rows.append({"dimensions": {"ad_id": "1", "language": "es", "stat_time_day": f"2026-12-{d:02d} 00:00:00"},
                         "metrics": {m: "1" for m in metrics}})
        return _ok(rows)

    tap = _tap(start_date="2026-12-01T00:00:00Z", end_date="2026-12-08T00:00:00Z")
    with requests_mock.Mocker() as m:
        m.get(REPORT, json=answer)
        rows = _records(tap, "ads_language_metrics_by_day")
    days = sorted(r["stat_time_day"][:10] for r in rows)
    assert days == [f"2026-12-{d:02d}" for d in range(1, 9)]  # each day once
    metrics = set(tap.streams["ads_language_metrics_by_day"].tiktok_metrics)
    dec3 = next(r for r in rows if r["stat_time_day"].startswith("2026-12-03"))
    assert metrics <= {k for k, v in dec3.items() if v is not None}


def test_other_refusals_still_fail_the_stream():
    with requests_mock.Mocker() as m:
        m.get(REPORT, json={"code": 40002, "message": "bad param", "request_id": "x", "data": {}})
        with pytest.raises(Exception, match="40002"):
            _records(_tap(), "ads_language_metrics_by_day")


def test_report_metrics_are_numbers_and_dash_is_null():
    """TikTok sends every metric as text; counts load as integers, the rest as numbers, "-" as null."""
    tap = _tap()
    props = tap.streams["ads_basic_data_metrics_by_day"].schema["properties"]
    assert "integer" in props["clicks"]["type"] and "integer" in props["impressions"]["type"]
    assert "number" in props["spend"]["type"] and "number" in props["ctr"]["type"]
    row = {"dimensions": {"ad_id": "1", "stat_time_day": "2026-12-09 00:00:00"},
           "metrics": {"spend": "12.34", "clicks": "7", "impressions": "1000", "ctr": "0.7",
                       "secondary_goal_result": "-", "cost_per_secondary_goal_result": "-"}}
    with requests_mock.Mocker() as m:
        m.get(REPORT, json=_ok([row]))
        rows = _records(tap, "ads_basic_data_metrics_by_day")
    r = rows[0]
    assert r["spend"] == 12.34 and r["clicks"] == 7 and isinstance(r["clicks"], int) and r["impressions"] == 1000
    assert r["secondary_goal_result"] is None and r["cost_per_secondary_goal_result"] is None
    for name in ("ads_metrics_by_hour", "ads_lifetime_metrics", "ads_age_gender_metrics_by_day", "ad_groups_basic_data_metrics_by_day"):
        p = tap.streams[name].schema["properties"]
        assert "integer" in p["impressions"]["type"] or "number" in p["impressions"]["type"], name
