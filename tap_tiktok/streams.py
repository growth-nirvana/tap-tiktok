"""Stream type classes for tap-tiktok."""
import json
import datetime
from dateutil import parser as dateutil_parser
import requests
from typing import Any, Dict, Iterable, Optional

from singer_sdk.helpers.jsonpath import extract_jsonpath
from singer_sdk import typing as th  # JSON Schema typing helpers

from tap_tiktok.client import PAGE_SIZE, TOO_LARGE_CODE, TikTokAPIError, TikTokStream
from tap_tiktok.client import TikTokReportsStream
from tap_tiktok.fields import AD_FIELDS, ADGROUP_FIELDS, CAMPAIGN_FIELDS, with_fields


class AdAccountsStream(TikTokStream):
    name = "ad_accounts"
    path = "/advertiser/info/"
    primary_keys = ["advertiser_id"]
    records_jsonpath = "$.data.list[*]"
    replication_key = None
    schema = th.PropertiesList(
        th.Property("advertiser_id", th.StringType),
        th.Property("name", th.StringType),
        th.Property("company", th.StringType),
        th.Property("contacter", th.StringType),
        th.Property("promotion_area", th.StringType),
        th.Property("balance", th.NumberType),
        th.Property("license_province", th.StringType),
        th.Property("currency", th.StringType),
        th.Property("promotion_center_city", th.StringType),
        th.Property("display_timezone", th.StringType),
        th.Property("email", th.StringType),
        th.Property("telephone", th.StringType),
        th.Property("phonenumber", th.StringType),
        th.Property("language", th.StringType),
        th.Property("industry", th.StringType),
        th.Property("create_time", th.IntegerType),
        th.Property("address", th.StringType),
        th.Property("role", th.StringType),
        th.Property("reason", th.StringType),
        th.Property("promotion_center_province", th.StringType),
        th.Property("timezone", th.StringType),
        th.Property("license_url", th.StringType),
        th.Property("country", th.StringType),
        th.Property("status", th.StringType),
        th.Property("brand", th.StringType),
        th.Property("license_city", th.StringType),
        th.Property("description", th.StringType),
        th.Property("license_no", th.StringType),
        th.Property("owner_bc_id", th.StringType),
    ).to_dict()

    def get_url_params(
        self, context: Optional[dict], next_page_token: Optional[Any]
    ) -> Dict[str, Any]:
        params: dict = {
            "advertiser_ids": json.dumps([str(self._advertiser_id_for(context))])
        }
        if next_page_token:
            params["page"] = next_page_token
        return params

    def get_next_page_token(
        self, response: requests.Response, previous_token: Optional[Any]
    ) -> Optional[Any]:
        return None


class CampaignsStream(TikTokStream):
    name = "campaigns"
    path = "/campaign/get/"
    primary_keys = ["campaign_id"]
    replication_key = None
    schema = th.PropertiesList(
        th.Property("campaign_id", th.StringType),
        th.Property("campaign_name", th.StringType),
        th.Property("campaign_type", th.StringType),
        th.Property("objective", th.StringType),
        th.Property("objective_type", th.StringType),
        th.Property("advertiser_id", th.StringType),
        th.Property("budget_mode", th.StringType),
        th.Property("deep_bid_type", th.StringType),
        th.Property("status", th.StringType),
        th.Property("create_time", th.DateTimeType),
        th.Property("modify_time", th.DateTimeType),
        th.Property("opt_status", th.StringType),
        th.Property("is_new_structure", th.BooleanType),
        th.Property("split_test_variable", th.StringType),
        th.Property("budget", th.NumberType),
        th.Property("roas_bid", th.NumberType),
    ).to_dict()


class AdGroupsStream(TikTokStream):
    name = "ad_groups"
    path = "/adgroup/get/"
    primary_keys = ["adgroup_id"]
    replication_key = None
    schema = th.PropertiesList(
        th.Property("adgroup_id", th.StringType),
        th.Property("age", th.ArrayType(th.StringType)),
        th.Property("display_mode", th.StringType),
        th.Property("operation_system", th.ArrayType(th.StringType)),
        th.Property("creative_material_mode", th.StringType),
        th.Property("excluded_audience", th.ArrayType(th.IntegerType)),
        th.Property("optimize_goal", th.StringType),
        th.Property("budget_mode", th.StringType),
        th.Property("brand_safety_partner", th.StringType),
        th.Property("enable_inventory_filter", th.BooleanType),
        th.Property("conversion_bid", th.NumberType),
        th.Property("interest_keywords", th.ArrayType(th.NumberType)),
        th.Property("scheduled_budget", th.NumberType),
        th.Property("deep_external_action", th.StringType),
        th.Property("modify_time", th.DateTimeType),
        th.Property("placement_type", th.StringType),
        th.Property("is_comment_disable", th.IntegerType),
        th.Property("audience", th.ArrayType(th.IntegerType)),
        th.Property("schedule_end_time", th.DateTimeType),
        th.Property("brand_safety", th.StringType),
        th.Property("daily_retention_ratio", th.NumberType),
        th.Property("languages", th.ArrayType(th.StringType)),
        th.Property("rf_predict_cpr", th.NumberType),
        th.Property("deep_bid_type", th.StringType),
        th.Property("skip_learning_phase", th.BooleanType),
        th.Property("rf_predict_frequency", th.NumberType),
        th.Property("external_type", th.StringType),
        th.Property("gender", th.StringType),
        th.Property("category", th.IntegerType),
        th.Property("pixel_id", th.StringType),
        th.Property("frequency_schedule", th.IntegerType),
        th.Property("keywords", th.ArrayType(th.NumberType)),
        th.Property("enable_search_result", th.BooleanType),
        th.Property("bid", th.NumberType),
        th.Property("app_type", th.StringType),
        th.Property("app_download_url", th.StringType),
        th.Property("create_time", th.DateTimeType),
        th.Property("frequency", th.IntegerType),
        th.Property("include_custom_actions", th.ArrayType(th.StringType)),
        th.Property("ios14_quota_type", th.StringType),
        th.Property("bid_type", th.StringType),
        th.Property("app_id", th.IntegerType),
        th.Property("split_test_adgroup_ids", th.ArrayType(th.StringType)),
        th.Property("advertiser_id", th.StringType),
        th.Property("buy_reach", th.IntegerType),
        th.Property("dayparting", th.StringType),
        th.Property("buy_impression", th.IntegerType),
        th.Property("automated_targeting", th.StringType),
        th.Property("pacing", th.StringType),
        th.Property("statistic_type", th.StringType),
        th.Property("is_hfss", th.BooleanType),
        th.Property("conversion_id", th.IntegerType),
        th.Property("campaign_name", th.StringType),
        th.Property("rf_buy_type", th.StringType),
        th.Property("device_models", th.ArrayType(th.IntegerType)),
        th.Property("campaign_id", th.StringType),
        th.Property("device_price", th.ArrayType(th.NumberType)),
        th.Property("schedule_start_time", th.DateTimeType),
        th.Property("placement", th.ArrayType(th.StringType)),
        th.Property("opt_status", th.StringType),
        th.Property("status", th.StringType),
        th.Property("external_action", th.StringType),
        th.Property("conversion_window", th.IntegerType),
        th.Property("adgroup_name", th.StringType),
        th.Property("billing_event", th.StringType),
        th.Property("location", th.ArrayType(th.IntegerType)),
        th.Property("budget", th.NumberType),
        th.Property("video_download", th.StringType),
        th.Property("deep_cpabid", th.NumberType),
        th.Property("is_share_disable", th.BooleanType),
        th.Property("feed_type", th.StringType),
        th.Property("schedule_infos", th.StringType),
        th.Property("exclude_custom_actions", th.ArrayType(th.StringType)),
        th.Property("action_v2", th.ArrayType(
            th.ObjectType(
                th.Property("action_categories", th.ArrayType(th.IntegerType)),
                th.Property("action_period", th.IntegerType),
                th.Property("action_scene", th.StringType),
                th.Property("user_actions", th.ArrayType(th.StringType)),
            ))
        ),
        th.Property("is_new_structure", th.BooleanType),
        th.Property("schedule_type", th.StringType),
        th.Property("interest_category_v2", th.ArrayType(th.IntegerType)),
        th.Property("connection_type", th.ArrayType(th.StringType)),
    ).to_dict()


class AdsStream(TikTokStream):
    name = "ads"
    path = "/ad/get/"
    primary_keys = ["ad_id"]
    replication_key = None
    schema = th.PropertiesList(
        th.Property("ad_id", th.StringType),
        th.Property("ad_format", th.StringType),
        th.Property("campaign_name", th.StringType),
        th.Property("external_action", th.StringType),
        th.Property("identity_type", th.StringType),
        th.Property("campaign_id", th.StringType),
        th.Property("impression_tracking_url", th.StringType),
        th.Property("brand_safety_postbid_partner", th.StringType),
        th.Property("ad_name", th.StringType),
        th.Property("avatar_icon_web_uri", th.StringType),
        th.Property("ad_texts", th.StringType),
        th.Property("vast_moat", th.BooleanType),
        th.Property("is_creative_authorized", th.BooleanType),
        th.Property("adgroup_id", th.StringType),
        th.Property("image_ids", th.ArrayType(th.StringType)),
        th.Property("product_ids", th.ArrayType(th.IntegerType)),
        th.Property("call_to_action_id", th.StringType),
        th.Property("video_id", th.StringType),
        th.Property("adgroup_name", th.StringType),
        th.Property("advertiser_id", th.StringType),
        th.Property("open_url_type", th.StringType),
        th.Property("creative_type", th.StringType),
        th.Property("landing_page_url", th.StringType),
        th.Property("modify_time", th.DateTimeType),
        th.Property("profile_image", th.StringType),
        th.Property("call_to_action", th.StringType),
        th.Property("identity_id", th.StringType),
        th.Property("page_id", th.NumberType),
        th.Property("display_name", th.StringType),
        th.Property("opt_status", th.StringType),
        th.Property("playable_url", th.StringType),
        th.Property("is_new_structure", th.BooleanType),
        th.Property("click_tracking_url", th.StringType),
        th.Property("ad_text", th.StringType),
        th.Property("landing_page_urls", th.StringType),
        th.Property("is_aco", th.BooleanType),
        th.Property("open_url", th.StringType),
        th.Property("app_name", th.StringType),
        th.Property("status", th.StringType),
        th.Property("create_time", th.DateTimeType),
        th.Property("card_id", th.StringType),
        th.Property("fallback_type", th.StringType),
    ).to_dict()


# Every field TikTok's v1.3 endpoints return, asked for by name (tap_tiktok.fields). The v1.2
# names these schemas began with (status, opt_status, optimize_goal, ...) stay as columns.
CampaignsStream.api_fields = CAMPAIGN_FIELDS
CampaignsStream.schema = with_fields(CampaignsStream.schema, CAMPAIGN_FIELDS)
AdGroupsStream.api_fields = ADGROUP_FIELDS
AdGroupsStream.schema = with_fields(AdGroupsStream.schema, ADGROUP_FIELDS)
AdsStream.api_fields = AD_FIELDS
AdsStream.schema = with_fields(AdsStream.schema, AD_FIELDS)
# /advertiser/info/ returns these by default (a `fields` list there drops the others).
AdAccountsStream.schema = with_fields(
    AdAccountsStream.schema,
    ["advertiser_account_type", "cellphone_number", "telephone_number", "rejection_reason", "industry_id", "company_name_editable"],
)


DATE_FORMAT = "%Y-%m-%d"
STEP_NUM_DAYS = 30

AD_METRICS_BASE_PROPERTIES = [
    th.Property("advertiser_id", th.StringType),
    th.Property("ad_id", th.StringType),
    th.Property("stat_time_day", th.DateTimeType),
]

CAMPAIGN_METRICS_BASE_PROPERTIES = [
    th.Property("advertiser_id", th.StringType),
    th.Property("campaign_id", th.StringType),
    th.Property("stat_time_day", th.DateTimeType),
]


class AdsMetricsByDayStream(TikTokReportsStream):
    """A daily report (report/integrated/get, BASIC), one advertiser per partition.

    Each run asks for every day from the stream's start to its end, in windows of at most
    STEP_NUM_DAYS + 1 days, every page of each window. The start is the bookmark less `lookback`
    days (TikTok restates conversions inside its attribution windows), never before
    `start_date`; the end is `end_date`, else today (UTC). So a run returns every (ad, day) row
    TikTok has for the advertiser over a contiguous range, and a loader can replace that range.

    A stream whose metrics TikTok won't take in one request (`metric_chunks`) asks once per
    chunk and joins the rows of a window by their dimensions before yielding them.
    """

    tiktok_metrics: list = []
    # None: one request per page with tiktok_metrics. Else: one per chunk of metrics.
    metric_chunks: Optional[list] = None
    data_level = "AUCTION_AD"
    dimensions = ["ad_id", "stat_time_day"]
    # BASIC, or AUDIENCE for the age/gender, country, language and platform breakdowns.
    report_type = "BASIC"
    # Days after a window's first day it may span: 30 for daily reports, 0 for hourly ones
    # (TikTok: "max time span is 1 day when use stat_time_hour").
    step_days = STEP_NUM_DAYS

    status_field = "ad_status"

    def _range(self, context: Optional[dict]) -> "tuple[datetime.date, datetime.date]":
        """The first and last day this run asks TikTok for, for this advertiser."""
        utc = datetime.timezone.utc
        today = datetime.datetime.now(tz=utc).date()
        config_start = dateutil_parser.isoparse(self.config["start_date"])
        if config_start.tzinfo is None:
            config_start = config_start.replace(tzinfo=utc)
        start = self.get_starting_timestamp(context) or config_start
        if start.tzinfo is None:
            start = start.replace(tzinfo=utc)
        lookback = int(self.config.get("lookback", 14) or 0)
        if lookback > 0:
            # Re-pull the lookback window (TikTok restates recent days), never before start_date.
            start = max(min(start, datetime.datetime.now(tz=utc) - datetime.timedelta(days=lookback)), config_start)
        end = today
        if self.config.get("end_date"):
            end = min(dateutil_parser.isoparse(self.config["end_date"]).date(), today)
        return start.date(), end

    @classmethod
    def windows(cls, start: datetime.date, end: datetime.date) -> "list[tuple[datetime.date, datetime.date]]":
        """[start, end] cut into windows of at most step_days + 1 days (TikTok's limit for
        daily reports is a 30 day span, for hourly ones one day), contiguous and in order."""
        out = []
        while start <= end:
            last = min(start + datetime.timedelta(days=cls.step_days), end)
            out.append((start, last))
            start = last + datetime.timedelta(days=1)
        return out

    def get_url_params(
        self, context: Optional[dict], next_page_token: Optional[Any]
    ) -> Dict[str, Any]:
        """One page of one window: next_page_token is {"start_date", "end_date", "page", "metrics"}."""
        token = next_page_token or {}
        if not token.get("start_date"):
            start, end = self._range(context)
            token = {"start_date": start.strftime(DATE_FORMAT), "end_date": end.strftime(DATE_FORMAT), **token}
        params: dict = {
            "page_size": PAGE_SIZE,
            "page": token.get("page") or 1,
            "advertiser_id": self._advertiser_id_for(context),
            "service_type": "AUCTION",
            "report_type": self.report_type,
            "data_level": self.data_level,
            "dimensions": json.dumps(self.dimensions),
            "metrics": json.dumps(token.get("metrics") or self.tiktok_metrics),
            "start_date": token["start_date"],
            "end_date": token["end_date"],
            "filtering": json.dumps([
                {
                    'field_name': self.status_field,
                    'filter_type': 'IN',
                    'filter_value': json.dumps(["STATUS_ALL" if self.config.get("include_deleted") else "STATUS_NOT_DELETE"]),
                }
            ])
        }
        return params

    @staticmethod
    def _get_page_info(json_path, json):
        page_matches = extract_jsonpath(json_path, json)
        return next(iter(page_matches), None)

    def _pages(self, context: Optional[dict], decorated_request, token: dict) -> Iterable[dict]:
        """Every row of one window (and metric chunk), page by page."""
        page = 1
        while True:
            prepared_request = self.prepare_request(context, next_page_token={**token, "page": page})
            resp = decorated_request(prepared_request, context)
            yield from self.parse_response(resp)
            body = resp.json()
            total_pages = self._get_page_info("$.data.page_info.total_page", body) or 0
            if page >= total_pages:
                return
            page += 1

    def _window_rows(self, context: Optional[dict], decorated_request, start: datetime.date, end: datetime.date,
                     metrics: list) -> list:
        """Every row of [start, end] with these metrics. TikTok refuses a query it finds too large
        (40067): ask again for half the days, and at one day for half the metrics, merging the
        halves' metrics by row. Rows are kept until the window is whole, so a refusal part way
        through never sends a row twice."""
        token = {"start_date": start.strftime(DATE_FORMAT), "end_date": end.strftime(DATE_FORMAT), "metrics": metrics}
        try:
            return list(self._pages(context, decorated_request, token))
        except TikTokAPIError as error:
            if error.code != TOO_LARGE_CODE:
                raise
            if end > start:
                middle = start + datetime.timedelta(days=(end - start).days // 2)
                self.logger.warning(
                    "tiktok: %s %s..%s too large for TikTok (40067): asking for %s..%s and %s..%s",
                    self.name, start, end, start, middle, middle + datetime.timedelta(days=1), end,
                )
                return (self._window_rows(context, decorated_request, start, middle, metrics)
                        + self._window_rows(context, decorated_request, middle + datetime.timedelta(days=1), end, metrics))
            if len(metrics) > 1:
                half = len(metrics) // 2
                self.logger.warning(
                    "tiktok: %s %s too large for TikTok (40067) with %s metrics: asking for %s and %s",
                    self.name, start, len(metrics), half, len(metrics) - half,
                )
                return self._merge([self._window_rows(context, decorated_request, start, end, metrics[:half]),
                                    self._window_rows(context, decorated_request, start, end, metrics[half:])])
            raise

    def _merge(self, parts: list) -> list:
        """Rows of the same dimensions from several metric chunks, as one row with every metric."""
        rows: dict = {}
        for part in parts:
            for row in part:
                key = tuple(row["dimensions"][name] for name in self.dimensions)
                if key in rows:
                    rows[key]["metrics"] = {**rows[key]["metrics"], **row["metrics"]}
                else:
                    rows[key] = row
        return list(rows.values())

    def request_records(self, context: Optional[dict]) -> Iterable[dict]:
        """Every window from the run's start to its end, every page of each: a window that
        returns no rows does not end the stream (the SDK's default stops at an empty page)."""
        start, end = self._range(context)
        advertiser = self._advertiser_id_for(context)
        decorated_request = self.request_decorator(self._request)
        chunks = self.metric_chunks or [self.tiktok_metrics]
        total = 0
        for window_start, window_end in self.windows(start, end):
            parts = [self._window_rows(context, decorated_request, window_start, window_end, list(m)) for m in chunks]
            rows = parts[0] if len(parts) == 1 else self._merge(parts)
            yield from rows
            total += len(rows)
            self.logger.info(
                "tiktok: %s advertiser %s %s..%s: %s rows", self.name, advertiser,
                window_start.strftime(DATE_FORMAT), window_end.strftime(DATE_FORMAT), len(rows),
            )
        self.logger.info(
            "tiktok: %s advertiser %s done, %s..%s (lookback %s days): %s rows",
            self.name, advertiser, start, end, self.config.get("lookback", 14), total,
        )


class CampaignMetricsByDayStream(AdsMetricsByDayStream):
    data_level = "AUCTION_CAMPAIGN"
    dimensions = ["campaign_id", "stat_time_day"]
    status_field = "campaign_status"

ATTRIBUTE_METRICS = [
    "campaign_name", "objective_type", "campaign_id", "adgroup_name", "placement", "adgroup_id", "ad_name", "ad_text",
    "tt_app_id", "tt_app_name", "mobile_app_id", "promotion_type", "dpa_target_audience_type"
]


class AdsAttributeMetricsStream(AdsMetricsByDayStream):
    name = "ads_attribute_metrics"
    tiktok_metrics = ATTRIBUTE_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "ad_id"]
    replication_key = None
    properties = [
        th.Property("advertiser_id", th.StringType),
        th.Property("ad_id", th.StringType),
    ]
    properties += [th.Property(metric, th.StringType if metric in ["campaign_id", "adgroup_id"] else th.StringType) for metric in ATTRIBUTE_METRICS]
    schema = th.PropertiesList(*properties).to_dict()
    # One request per page (no date windows): the SDK's own paging.
    request_records = TikTokReportsStream.request_records

    def get_url_params(
        self, context: Optional[dict], next_page_token: Optional[Any]
    ) -> Dict[str, Any]:
        """Return a dictionary of values to be used in URL parameterization."""
        params: dict = {
            "page_size": PAGE_SIZE,
            "advertiser_id": self._advertiser_id_for(context),
            "service_type": "AUCTION",
            "report_type": "BASIC",
            "data_level": "AUCTION_AD",
            "dimensions": json.dumps(["ad_id", "stat_time_day"]),
            "metrics": json.dumps(self.tiktok_metrics)
        }
        if next_page_token:
            params["page"] = next_page_token["page"]
        return params

    def get_next_page_token(
        self, response: requests.Response, previous_token: Optional[Any]
    ) -> Optional[Any]:
        """Return a token for identifying next page or None if no more pages."""
        current_page = self._get_page_info("$.data.page_info.page", response.json()) or 0
        total_pages = self._get_page_info("$.data.page_info.total_page", response.json()) or 0
        if current_page < total_pages:
            return {"page": current_page + 1}
        return None


class CampaignsAttributeMetricsStream(CampaignMetricsByDayStream):
    name = "campaigns_attribute_metrics"
    status_field = "campaign_status"
    tiktok_metrics = ATTRIBUTE_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "campaign_id"]
    replication_key = None
    properties = [
        th.Property("advertiser_id", th.StringType),
        th.Property("campaign_id", th.IntegerType),
    ]
    properties += [th.Property(metric, th.StringType if metric in ["campaign_id", "adgroup_id"] else th.StringType) for metric in ATTRIBUTE_METRICS]
    schema = th.PropertiesList(*properties).to_dict()
    # One request per page (no date windows): the SDK's own paging.
    request_records = TikTokReportsStream.request_records

    def get_url_params(
        self, context: Optional[dict], next_page_token: Optional[Any]
    ) -> Dict[str, Any]:
        """Return a dictionary of values to be used in URL parameterization."""
        params: dict = {
            "page_size": PAGE_SIZE,
            "advertiser_id": self._advertiser_id_for(context),
            "service_type": "AUCTION",
            "report_type": "BASIC",
            "data_level": "AUCTION_CAMPAIGN",
            "dimensions": json.dumps(["campaign_id", "stat_time_day"]),
            "metrics": json.dumps(self.tiktok_metrics)
        }
        if next_page_token:
            params["page"] = next_page_token["page"]
        return params

    def get_next_page_token(
        self, response: requests.Response, previous_token: Optional[Any]
    ) -> Optional[Any]:
        """Return a token for identifying next page or None if no more pages."""
        current_page = self._get_page_info("$.data.page_info.page", response.json()) or 0
        total_pages = self._get_page_info("$.data.page_info.total_page", response.json()) or 0
        if current_page < total_pages:
            return {"page": current_page + 1}
        return None


BASIC_DATA_METRICS = [
    "spend",
    # "cash_spend", "voucher_spend", # unsupported
    "cpc", "cpm", "impressions", "clicks", "ctr", "reach", "cost_per_1000_reached",
    "conversion", "cost_per_conversion", "conversion_rate", "real_time_conversion", "real_time_cost_per_conversion",
    "real_time_conversion_rate", "result", "cost_per_result", "result_rate", "real_time_result", "real_time_cost_per_result",
    "real_time_result_rate", "secondary_goal_result", "cost_per_secondary_goal_result", "secondary_goal_result_rate",
    "frequency",
    # Conversion rate (v2), landing page and page views (Fivetran's ad_report_daily has them).
    "conversion_rate_v2", "real_time_conversion_rate_v2",
    "total_landing_page_view", "landing_page_view_rate", "cost_per_landing_page_view",
    "total_pageview", "pageview_rate", "cost_per_pageview", "avg_value_per_pageview", "total_value_per_pageview"
]


class AdsBasicDataMetricsByDayStream(AdsMetricsByDayStream):
    name = "ads_basic_data_metrics_by_day"
    tiktok_metrics = BASIC_DATA_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "ad_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(AD_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in BASIC_DATA_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


class CampaignsBasicDataMetricsByDayStream(CampaignMetricsByDayStream):
    name = "campaigns_basic_data_metrics_by_day"
    status_field = "campaign_status"
    tiktok_metrics = BASIC_DATA_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "campaign_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(CAMPAIGN_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in BASIC_DATA_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


VIDEO_PLAY_METRICS = [
    "video_play_actions", "video_watched_2s", "video_watched_6s", "average_video_play", "average_video_play_per_user",
    "video_views_p25", "video_views_p50", "video_views_p75", "video_views_p100",
    # Interactive add-on video views and paid engaged views.
    "ix_video_views", "ix_video_views_p25", "ix_video_views_p50", "ix_video_views_p75", "ix_video_views_p100",
    "ix_average_video_play", "paid_engaged_view", "paid_engagement_engaged_view"
]


class AdsVideoPlayMetricsByDayStream(AdsMetricsByDayStream):
    name = "ads_video_play_metrics_by_day"
    tiktok_metrics = VIDEO_PLAY_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "ad_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(AD_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in VIDEO_PLAY_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


class CampaignsVideoPlayMetricsByDayStream(CampaignMetricsByDayStream):
    name = "campaigns_video_play_metrics_by_day"
    status_field = "campaign_status"
    tiktok_metrics = VIDEO_PLAY_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "campaign_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(CAMPAIGN_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in VIDEO_PLAY_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


ENGAGEMENT_METRICS = [
    "profile_visits", "profile_visits_rate", "likes", "comments", "shares", "follows", "clicks_on_music_disc",
    "engagements", "engagement_rate", "anchor_clicks", "anchor_click_rate", "duet_clicks", "stitch_clicks",
    "sound_usage_clicks", "clicks_on_hashtag_challenge", "tt_playlist_visit", "tt_playlist_visit_rate",
    "ix_page_duration_avg", "ix_page_viewrate_avg"
]


class AdsEngagementMetricsByDayStream(AdsMetricsByDayStream):
    name = "ads_engagement_metrics_by_day"
    tiktok_metrics = ENGAGEMENT_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "ad_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(AD_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in ENGAGEMENT_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


class CampaignsEngagementMetricsByDayStream(CampaignMetricsByDayStream):
    name = "campaigns_engagement_metrics_by_day"
    status_field = "campaign_status"
    tiktok_metrics = ENGAGEMENT_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "campaign_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(CAMPAIGN_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in ENGAGEMENT_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


ATTRIBUTION_METRICS = [
    "vta_app_install", "vta_conversion", "cost_per_vta_conversion", "vta_registration", "cost_per_vta_registration",
    "vta_purchase", "cost_per_vta_purchase", "cta_app_install", "cta_conversion", "cost_per_cta_conversion",
    "cta_registration", "cost_per_cta_registration", "cta_purchase", "cost_per_cta_purchase",
    # Engaged-view-through attribution.
    "engaged_view_through_conversions", "cost_per_engaged_view_through_conversion",
    "evta_purchase", "cost_per_evta_purchase", "evta_registration", "cost_per_evta_registration"
]


class AdsAttributionMetricsByDayStream(AdsMetricsByDayStream):
    name = "ads_attribution_metrics_by_day"
    tiktok_metrics = ATTRIBUTION_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "ad_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(AD_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in ATTRIBUTION_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


class CampaignsAttributionMetricsByDayStream(CampaignMetricsByDayStream):
    name = "campaigns_attribution_metrics_by_day"
    status_field = "campaign_status"
    tiktok_metrics = ATTRIBUTION_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "campaign_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(CAMPAIGN_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in ATTRIBUTION_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


PAGE_EVENT_METRICS = [
    "complete_payment_roas",  # Complete Payment ROAS
    "complete_payment", "cost_per_complete_payment", "complete_payment_rate", "value_per_complete_payment", "total_complete_payment_rate",  # Complete Payment
    "page_browse_view", "cost_per_page_browse_view", "page_browse_view_rate", "total_page_browse_view_value", "value_per_page_browse_view",  # Page View
    "button_click", "cost_per_button_click", "button_click_rate", "value_per_button_click", "total_button_click_value",  # Click Button
    "online_consult", "cost_per_online_consult", "online_consult_rate", "value_per_online_consult", "total_online_consult_value",  # Contact
    "user_registration", "cost_per_user_registration", "user_registration_rate", "value_per_user_registration", "total_user_registration_value",  # Complete Registration
    "product_details_page_browse", "cost_per_product_details_page_browse", "product_details_page_browse_rate", "value_per_product_details_page_browse", "total_product_details_page_browse_value",  # View Content
    "web_event_add_to_cart", "cost_per_web_event_add_to_cart", "web_event_add_to_cart_rate", "value_per_web_event_add_to_cart", "total_web_event_add_to_cart_value",  # Add to Cart
    "on_web_order", "cost_per_on_web_order", "on_web_order_rate", "value_per_on_web_order", "total_on_web_order_value",  # Place an Order
    "initiate_checkout", "cost_per_initiate_checkout", "initiate_checkout_rate", "value_per_initiate_checkout", "total_initiate_checkout_value",  # Initiate Checkout
    "add_billing", "cost_per_add_billing", "add_billing_rate", "value_per_add_billing", "total_add_billing_value",  # Add Payment Info
    "page_event_search", "cost_per_page_event_search", "page_event_search_rate", "value_per_page_event_search", "total_page_event_search_value",  # Search
    "form", "cost_per_form", "form_rate", "value_per_form", "total_form_value",  # Submit Form
    "download_start", "cost_per_download_start", "download_start_rate", "value_per_download_start", "total_download_start_value",  # Download
    "on_web_add_to_wishlist", "cost_per_on_web_add_to_wishlist", "on_web_add_to_wishlist_per_click", "value_per_on_web_add_to_wishlist", "total_on_web_add_to_wishlist_value",  # Add to Wishlist
    "on_web_subscribe", "cost_per_on_web_subscribe", "on_web_subscribe_per_click", "value_per_on_web_subscribe", "total_on_web_subscribe_value",  # Subscribe
    # TikTok Shop / onsite events
    "onsite_shopping", "onsite_shopping_rate", "onsite_shopping_roas", "cost_per_onsite_shopping", "value_per_onsite_shopping", "total_onsite_shopping_value",
    "onsite_initiate_checkout_count", "onsite_initiate_checkout_count_rate", "cost_per_onsite_initiate_checkout_count", "value_per_onsite_initiate_checkout_count", "total_onsite_initiate_checkout_count_value",
    "onsite_on_web_cart", "onsite_on_web_cart_rate", "cost_per_onsite_on_web_cart", "value_per_onsite_on_web_cart", "total_onsite_on_web_cart_value",
    "onsite_on_web_detail", "onsite_on_web_detail_rate", "cost_per_onsite_on_web_detail", "value_per_onsite_on_web_detail", "total_onsite_on_web_detail_value"
]


class AdsPageEventMetricsByDayStream(AdsMetricsByDayStream):
    name = "ads_page_event_metrics_by_day"
    tiktok_metrics = PAGE_EVENT_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "ad_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(AD_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in PAGE_EVENT_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


class CampaignsPageEventMetricsByDayStream(CampaignMetricsByDayStream):
    name = "campaigns_page_event_metrics_by_day"
    status_field = "campaign_status"
    tiktok_metrics = PAGE_EVENT_METRICS
    path = "/"
    primary_keys = ["advertiser_id", "campaign_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(CAMPAIGN_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in PAGE_EVENT_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


IN_APP_EVENT_METRICS = [
    "real_time_app_install", "real_time_app_install_cost",  # Real-time App Install
    "app_install", "cost_per_app_install",  # App Install
    "registration", "cost_per_registration", "registration_rate", "total_registration", "cost_per_total_registration",  # Registration
    "purchase", "cost_per_purchase", "purchase_rate", "total_purchase", "cost_per_total_purchase", "value_per_total_purchase", "total_purchase_value", "total_active_pay_roas",  # Purchase
    "app_event_add_to_cart", "cost_per_app_event_add_to_cart", "app_event_add_to_cart_rate", "total_app_event_add_to_cart", "cost_per_total_app_event_add_to_cart", "value_per_total_app_event_add_to_cart", "total_app_event_add_to_cart_value",  # Add to Cart
    "checkout", "cost_per_checkout", "checkout_rate", "total_checkout", "cost_per_total_checkout", "value_per_checkout", "total_checkout_value",  # Checkout
    "view_content", "cost_per_view_content", "view_content_rate", "total_view_content", "cost_per_total_view_content", "value_per_total_view_content", "total_view_content_value",  # View Content
    "next_day_open", "cost_per_next_day_open", "next_day_open_rate", "total_next_day_open", "cost_per_total_next_day_open",  # Day 2 Retention
    "add_payment_info", "cost_per_add_payment_info", "add_payment_info_rate", "total_add_payment_info", "cost_total_add_payment_info",  # Add Payment Info
    "add_to_wishlist", "cost_per_add_to_wishlist", "add_to_wishlist_rate", "total_add_to_wishlist", "cost_per_total_add_to_wishlist", "value_per_total_add_to_wishlist", "total_add_to_wishlist_value",  # Add to Wishlist
    "launch_app", "cost_per_launch_app", "launch_app_rate", "total_launch_app", "cost_per_total_launch_app",  # Launch App
    "complete_tutorial", "cost_per_complete_tutorial", "complete_tutorial_rate", "total_complete_tutorial", "cost_per_total_complete_tutorial", "value_per_total_complete_tutorial", "total_complete_tutorial_value",  # Complete Tutorial
    "create_group", "cost_per_create_group", "create_group_rate", "total_create_group", "cost_per_total_create_group", "value_per_total_create_group", "total_create_group_value",  # Create Group
    "join_group", "cost_per_join_group", "join_group_rate", "total_join_group", "cost_per_total_join_group", "value_per_total_join_group", "total_join_group_value",  # Join Group
    "create_gamerole", "cost_per_create_gamerole", "create_gamerole_rate", "total_create_gamerole", "cost_per_total_create_gamerole", "value_per_total_create_gamerole", "total_create_gamerole_value",  # Create Role
    "spend_credits", "cost_per_spend_credits", "spend_credits_rate", "total_spend_credits", "cost_per_total_spend_credits", "value_per_total_spend_credits", "total_spend_credits_value",  # Spend Credit
    "achieve_level", "cost_per_achieve_level", "achieve_level_rate", "total_achieve_level", "cost_per_total_achieve_level", "value_per_total_achieve_level", "total_achieve_level_value",  # Achieve Level
    "unlock_achievement", "cost_per_unlock_achievement", "unlock_achievement_rate", "total_unlock_achievement", "cost_per_total_unlock_achievement", "value_per_total_unlock_achievement", "total_unlock_achievement_value",  # Unlock Achievement
    "sales_lead", "cost_per_sales_lead", "sales_lead_rate", "total_sales_lead", "cost_per_total_sales_lead", "value_per_total_sales_lead", "total_sales_lead_value",  # Generate Lead
    "in_app_ad_click", "cost_per_in_app_ad_click", "in_app_ad_click_rate", "total_in_app_ad_click", "cost_per_total_in_app_ad_click", "value_per_total_in_app_ad_click", "total_in_app_ad_click_value",  # In-App Ad Click
    "in_app_ad_impr", "cost_per_in_app_ad_impr", "in_app_ad_impr_rate", "total_in_app_ad_impr", "cost_per_total_in_app_ad_impr", "value_per_total_in_app_ad_impr", "total_in_app_ad_impr_value",  # In-App Ad Impression
    "loan_apply", "cost_per_loan_apply", "loan_apply_rate", "total_loan_apply", "cost_per_total_loan_apply",  # Loan Apply
    "loan_credit", "cost_per_loan_credit", "loan_credit_rate", "total_loan_credit", "cost_per_total_loan_credit",  # Loan Approval
    "loan_disbursement", "cost_per_loan_disbursement", "loan_disbursement_rate", "total_loan_disbursement", "cost_per_total_loan_disbursement",  # Loan Disbursal
    "login", "cost_per_login", "login_rate", "total_login", "cost_per_total_login",  # Login
    "ratings", "cost_per_ratings", "ratings_rate", "total_ratings", "cost_per_total_ratings", "value_per_total_ratings", "total_ratings_value",  # Rate
    "search", "cost_per_search", "search_rate", "total_search", "cost_per_total_search",  # Search
    "start_trial", "cost_per_start_trial", "start_trial_rate", "total_start_trial", "cost_per_total_start_trial",  # Start Trial
    "subscribe", "cost_per_subscribe", "subscribe_rate", "total_subscribe", "cost_per_total_subscribe", "value_per_total_subscribe", "total_subscribe_value",  # Subscribe
    # SKAdNetwork (iOS)
    "skan_conversion", "skan_cost_per_conversion", "skan_sales_lead", "skan_total_sales_lead", "skan_total_sales_lead_value"
]


class AdsInAppEventMetricsByDayStream(AdsMetricsByDayStream):
    name = "ads_in_app_event_metrics_by_day"
    path = "/"
    tiktok_metrics = IN_APP_EVENT_METRICS
    # TikTok refuses all 174 in one request: two halves, joined per (id, day).
    metric_chunks = [IN_APP_EVENT_METRICS[: len(IN_APP_EVENT_METRICS) // 2], IN_APP_EVENT_METRICS[len(IN_APP_EVENT_METRICS) // 2 :]]
    primary_keys = ["advertiser_id", "ad_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(AD_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in IN_APP_EVENT_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


class CampaignsInAppEventMetricsByDayStream(CampaignMetricsByDayStream):
    name = "campaigns_in_app_event_metrics_by_day"
    status_field = "campaign_status"
    path = "/"
    tiktok_metrics = IN_APP_EVENT_METRICS
    # TikTok refuses all 174 in one request: two halves, joined per (id, day).
    metric_chunks = [IN_APP_EVENT_METRICS[: len(IN_APP_EVENT_METRICS) // 2], IN_APP_EVENT_METRICS[len(IN_APP_EVENT_METRICS) // 2 :]]
    primary_keys = ["advertiser_id", "campaign_id", "stat_time_day"]
    replication_key = "stat_time_day"
    properties = list(CAMPAIGN_METRICS_BASE_PROPERTIES)
    properties += [th.Property(metric, th.StringType) for metric in IN_APP_EVENT_METRICS]
    schema = th.PropertiesList(*properties).to_dict()


# --- Ad group daily reports -----------------------------------------------------------------
# The same six metric groups at ad group level (Fivetran's adgroup_report_daily).


class AdGroupMetricsByDayStream(AdsMetricsByDayStream):
    data_level = "AUCTION_ADGROUP"
    dimensions = ["adgroup_id", "stat_time_day"]
    status_field = "adgroup_status"
    path = "/"
    primary_keys = ["advertiser_id", "adgroup_id", "stat_time_day"]
    replication_key = "stat_time_day"


ADGROUP_METRICS_BASE_PROPERTIES = [
    th.Property("advertiser_id", th.StringType),
    th.Property("adgroup_id", th.StringType),
    th.Property("stat_time_day", th.DateTimeType),
]


def _metrics_schema(base: list, metrics: list) -> dict:
    return th.PropertiesList(*base, *[th.Property(metric, th.StringType) for metric in metrics]).to_dict()


def _halves(metrics: list) -> list:
    return [metrics[: len(metrics) // 2], metrics[len(metrics) // 2 :]]


class AdGroupsBasicDataMetricsByDayStream(AdGroupMetricsByDayStream):
    name = "ad_groups_basic_data_metrics_by_day"
    tiktok_metrics = BASIC_DATA_METRICS
    schema = _metrics_schema(ADGROUP_METRICS_BASE_PROPERTIES, BASIC_DATA_METRICS)


class AdGroupsVideoPlayMetricsByDayStream(AdGroupMetricsByDayStream):
    name = "ad_groups_video_play_metrics_by_day"
    tiktok_metrics = VIDEO_PLAY_METRICS
    schema = _metrics_schema(ADGROUP_METRICS_BASE_PROPERTIES, VIDEO_PLAY_METRICS)


class AdGroupsEngagementMetricsByDayStream(AdGroupMetricsByDayStream):
    name = "ad_groups_engagement_metrics_by_day"
    tiktok_metrics = ENGAGEMENT_METRICS
    schema = _metrics_schema(ADGROUP_METRICS_BASE_PROPERTIES, ENGAGEMENT_METRICS)


class AdGroupsAttributionMetricsByDayStream(AdGroupMetricsByDayStream):
    name = "ad_groups_attribution_metrics_by_day"
    tiktok_metrics = ATTRIBUTION_METRICS
    schema = _metrics_schema(ADGROUP_METRICS_BASE_PROPERTIES, ATTRIBUTION_METRICS)


class AdGroupsPageEventMetricsByDayStream(AdGroupMetricsByDayStream):
    name = "ad_groups_page_event_metrics_by_day"
    tiktok_metrics = PAGE_EVENT_METRICS
    schema = _metrics_schema(ADGROUP_METRICS_BASE_PROPERTIES, PAGE_EVENT_METRICS)


class AdGroupsInAppEventMetricsByDayStream(AdGroupMetricsByDayStream):
    name = "ad_groups_in_app_event_metrics_by_day"
    tiktok_metrics = IN_APP_EVENT_METRICS
    metric_chunks = _halves(IN_APP_EVENT_METRICS)
    schema = _metrics_schema(ADGROUP_METRICS_BASE_PROPERTIES, IN_APP_EVENT_METRICS)


# --- Audience reports (report_type AUDIENCE) ------------------------------------------------
# Delivery and engagement by age and gender, country, language and platform, per ad or campaign
# and day: Fivetran's ad_/campaign_ age_gender, country, language and platform reports.

AUDIENCE_METRICS = [
    "spend", "impressions", "clicks", "ctr", "cpc", "cpm", "reach", "frequency",
    "conversion", "cost_per_conversion", "conversion_rate", "conversion_rate_v2",
    "real_time_conversion", "real_time_cost_per_conversion", "real_time_conversion_rate", "real_time_conversion_rate_v2",
    "result", "cost_per_result", "result_rate", "real_time_result", "real_time_cost_per_result", "real_time_result_rate",
    "likes", "comments", "shares", "follows", "profile_visits", "profile_visits_rate", "clicks_on_music_disc",
    "total_landing_page_view", "landing_page_view_rate", "cost_per_landing_page_view",
]

# The audience a breakdown adds to (id, stat_time_day), and its columns.
AUDIENCE_BREAKDOWNS = {
    "age_gender": ["age", "gender"],
    "country": ["country_code"],
    "language": ["language"],
    "platform": ["platform"],
}


def _audience_stream(level: str, breakdown: str) -> type:
    """ads_<breakdown>_metrics_by_day or campaigns_<breakdown>_metrics_by_day."""
    id_column = {"ads": "ad_id", "campaigns": "campaign_id"}[level]
    extra = AUDIENCE_BREAKDOWNS[breakdown]
    base = [
        th.Property("advertiser_id", th.StringType),
        th.Property(id_column, th.StringType),
        th.Property("stat_time_day", th.DateTimeType),
        *[th.Property(column, th.StringType) for column in extra],
    ]
    return type(
        "".join(part.capitalize() for part in f"{level}_{breakdown}_metrics_by_day_stream".split("_")),
        (AdsMetricsByDayStream,),
        {
            "name": f"{level}_{breakdown}_metrics_by_day",
            "report_type": "AUDIENCE",
            "data_level": {"ads": "AUCTION_AD", "campaigns": "AUCTION_CAMPAIGN"}[level],
            "status_field": {"ads": "ad_status", "campaigns": "campaign_status"}[level],
            "dimensions": [id_column, "stat_time_day", *extra],
            "tiktok_metrics": AUDIENCE_METRICS,
            "path": "/",
            "primary_keys": ["advertiser_id", id_column, "stat_time_day", *extra],
            "replication_key": "stat_time_day",
            "schema": _metrics_schema(base, AUDIENCE_METRICS),
        },
    )


AUDIENCE_STREAMS = [_audience_stream(level, breakdown) for level in ("ads", "campaigns") for breakdown in AUDIENCE_BREAKDOWNS]


# --- Hourly reports -----------------------------------------------------------------------------
# Every metric of the daily groups but the in-app events (Fivetran's ad_/adgroup_/campaign_
# report_hourly), one row per id and hour. TikTok takes one day per request and about 100
# metrics, so each day is asked for in chunks joined per (id, hour).

HOURLY_METRICS = (
    BASIC_DATA_METRICS + VIDEO_PLAY_METRICS + ENGAGEMENT_METRICS + ATTRIBUTION_METRICS + PAGE_EVENT_METRICS
)
METRIC_CHUNK_SIZE = 95


def _chunks(metrics: list, size: int = METRIC_CHUNK_SIZE) -> list:
    return [metrics[i : i + size] for i in range(0, len(metrics), size)]


def _hourly_stream(level: str) -> type:
    id_column, data_level, status_field = {
        "ads": ("ad_id", "AUCTION_AD", "ad_status"),
        "ad_groups": ("adgroup_id", "AUCTION_ADGROUP", "adgroup_status"),
        "campaigns": ("campaign_id", "AUCTION_CAMPAIGN", "campaign_status"),
    }[level]
    base = [
        th.Property("advertiser_id", th.StringType),
        th.Property(id_column, th.StringType),
        th.Property("stat_time_hour", th.DateTimeType),
    ]
    return type(
        "".join(part.capitalize() for part in f"{level}_metrics_by_hour_stream".split("_")),
        (AdsMetricsByDayStream,),
        {
            "name": f"{level}_metrics_by_hour",
            "data_level": data_level,
            "status_field": status_field,
            "dimensions": [id_column, "stat_time_hour"],
            "step_days": 0,
            "tiktok_metrics": HOURLY_METRICS,
            "metric_chunks": _chunks(HOURLY_METRICS),
            "path": "/",
            "primary_keys": ["advertiser_id", id_column, "stat_time_hour"],
            "replication_key": "stat_time_hour",
            "schema": _metrics_schema(base, HOURLY_METRICS),
        },
    )


HOURLY_STREAMS = [_hourly_stream(level) for level in ("ads", "ad_groups", "campaigns")]


# --- Lifetime reports ---------------------------------------------------------------------------
# Each ad's, ad group's and campaign's totals over its whole life (query_lifetime), every
# hourly metric: Fivetran's ad_/adgroup_/campaign_report_lifetime. Pulled whole on every run.


class LifetimeMetricsStream(AdsMetricsByDayStream):
    path = "/"
    replication_key = None
    tiktok_metrics = HOURLY_METRICS
    metric_chunks = _chunks(HOURLY_METRICS)

    def _range(self, context: Optional[dict]) -> "tuple[datetime.date, datetime.date]":
        today = datetime.datetime.now(tz=datetime.timezone.utc).date()
        return today, today

    @classmethod
    def windows(cls, start: datetime.date, end: datetime.date) -> "list[tuple[datetime.date, datetime.date]]":
        return [(start, end)]  # one pass: the lifetime report has no dates

    def get_url_params(self, context: Optional[dict], next_page_token: Optional[Any]) -> Dict[str, Any]:
        params = super().get_url_params(context, next_page_token)
        params.pop("start_date", None)
        params.pop("end_date", None)
        params["query_lifetime"] = "true"
        return params


def _lifetime_stream(level: str) -> type:
    id_column, data_level, status_field = {
        "ads": ("ad_id", "AUCTION_AD", "ad_status"),
        "ad_groups": ("adgroup_id", "AUCTION_ADGROUP", "adgroup_status"),
        "campaigns": ("campaign_id", "AUCTION_CAMPAIGN", "campaign_status"),
    }[level]
    base = [th.Property("advertiser_id", th.StringType), th.Property(id_column, th.StringType)]
    return type(
        "".join(part.capitalize() for part in f"{level}_lifetime_metrics_stream".split("_")),
        (LifetimeMetricsStream,),
        {
            "name": f"{level}_lifetime_metrics",
            "data_level": data_level,
            "status_field": status_field,
            "dimensions": [id_column],
            "primary_keys": ["advertiser_id", id_column],
            "schema": _metrics_schema(base, HOURLY_METRICS),
        },
    )


LIFETIME_STREAMS = [_lifetime_stream(level) for level in ("ads", "ad_groups", "campaigns")]


# --- Smart+ ads ---------------------------------------------------------------------------------


class SmartPlusAdsStream(TikTokStream):
    """Smart+ ads (/smart_plus/ad/get/): one row per Smart+ ad, its creatives, texts, calls to
    action, landing pages and tracking as TikTok nests them (Fivetran's smart_plus_ad_history,
    smart_plus_ad_creative_info and smart_plus_ad_utm_param). The ads stream has each creative
    of a Smart+ ad as an ad (its smart_plus_ad_id); the daily reports are per creative."""

    name = "smart_plus_ads"
    path = "/smart_plus/ad/get/"
    primary_keys = ["smart_plus_ad_id"]
    replication_key = None
    # TikTok: "page_size: number must be most 100".
    page_size = 100
    schema = th.PropertiesList(
        th.Property("smart_plus_ad_id", th.StringType),
        th.Property("advertiser_id", th.StringType),
        th.Property("campaign_id", th.StringType),
        th.Property("campaign_name", th.StringType),
        th.Property("adgroup_id", th.StringType),
        th.Property("adgroup_name", th.StringType),
        th.Property("ad_name", th.StringType),
        th.Property("operation_status", th.StringType),
        th.Property("secondary_status", th.StringType),
        th.Property("create_time", th.DateTimeType),
        th.Property("modify_time", th.DateTimeType),
        # Lists and objects, as JSON.
        th.Property("creative_list", th.StringType),
        th.Property("ad_text_list", th.StringType),
        th.Property("call_to_action_list", th.StringType),
        th.Property("landing_page_url_list", th.StringType),
        th.Property("deeplink_list", th.StringType),
        th.Property("page_list", th.StringType),
        th.Property("auto_message_list", th.StringType),
        th.Property("interactive_add_on_list", th.StringType),
        th.Property("custom_product_page_list", th.StringType),
        th.Property("ad_configuration", th.StringType),
        th.Property("utm_params", th.StringType),
        th.Property("product_info", th.StringType),
        th.Property("product_ids", th.StringType),
    ).to_dict()

    def get_url_params(self, context: Optional[dict], next_page_token: Optional[Any]) -> Dict[str, Any]:
        params = super().get_url_params(context, next_page_token)
        params["page_size"] = self.page_size
        return params


# --- Locations ------------------------------------------------------------------------------------


class LocationsStream(TikTokStream):
    """Every region TikTok can target (/tool/region/, all levels) with its id, name, level and
    parent: what ad groups' location_ids mean (Fivetran's location)."""

    name = "locations"
    path = "/tool/region/"
    primary_keys = ["advertiser_id", "location_id"]
    replication_key = None
    records_jsonpath = "$.data.region_info[*]"
    schema = th.PropertiesList(
        th.Property("advertiser_id", th.StringType),
        th.Property("location_id", th.StringType),
        th.Property("name", th.StringType),
        th.Property("level", th.StringType),
        th.Property("region_code", th.StringType),
        th.Property("parent_id", th.StringType),
        th.Property("area_type", th.StringType),
        th.Property("support_below_18", th.BooleanType),
        th.Property("next_level_ids", th.StringType),
    ).to_dict()

    def get_url_params(self, context: Optional[dict], next_page_token: Optional[Any]) -> Dict[str, Any]:
        return {
            "advertiser_id": self._advertiser_id_for(context),
            "placements": json.dumps(["PLACEMENT_TIKTOK"]),
            "objective_type": "TRAFFIC",
            "level_range": "ALL",
        }

    def get_next_page_token(self, response: requests.Response, previous_token: Optional[Any]) -> Optional[Any]:
        return None  # one answer holds every region

    def post_process(self, row: dict, context: Optional[dict] = None) -> Optional[dict]:
        return {**row, "advertiser_id": self._advertiser_id_for(context)}
