"""Every field TikTok's v1.3 entity endpoints return, asked for by name (`fields`).

Without `fields`, /campaign/get/, /adgroup/get/ and /ad/get/ return only a default set: no bid
type, optimization goal, attribution windows, targeting lists, Smart+ ids and more (Fivetran's
campaign_history, adgroup_history and ad_history have them). The lists are the values TikTok
itself names as valid for `fields` (its error for an unknown field lists them), 2026-12-17.

Types: ids and enums are strings; arrays and objects stay as TikTok sends them and load as JSON
text (as Fivetran stores them); booleans and numbers are typed.
"""

from typing import Dict, Iterable

from singer_sdk import typing as th

CAMPAIGN_FIELDS = [
    "advertiser_id", "campaign_id", "campaign_name", "campaign_type", "campaign_automation_type",
    "campaign_product_source", "campaign_app_profile_page_state", "objective", "objective_type",
    "virtual_objective_type", "sales_destination", "app_promotion_type", "app_id", "budget",
    "budget_mode", "budget_optimize_on", "bid_type", "bid_align_type", "deep_bid_type", "roas_bid",
    "optimization_goal", "operation_status", "secondary_status", "is_new_structure",
    "is_smart_performance_campaign", "is_search_campaign", "is_advanced_dedicated_campaign",
    "special_industries", "rf_campaign_type", "rta_id", "rta_bid_enabled",
    "rta_product_selection_enabled", "postback_window_mode", "disable_skan_campaign",
    "catalog_enabled", "po_number", "create_time", "modify_time",
]

ADGROUP_FIELDS = [
    "advertiser_id", "campaign_id", "campaign_name", "adgroup_id", "adgroup_name",
    "campaign_automation_type", "operation_status", "secondary_status", "is_new_structure",
    "is_smart_performance_campaign", "create_time", "modify_time",
    # budget, schedule and bidding
    "budget", "budget_mode", "scheduled_budget", "pre_discount_budget", "discount_type",
    "discount_amount", "discount_percentage", "schedule_type", "schedule_start_time",
    "schedule_end_time", "schedule_infos", "dayparting", "pacing", "billing_event", "bid_type",
    "bid_price", "bid_display_mode", "conversion_bid_price", "deep_bid_type", "deep_cpa_bid",
    "roas_bid", "vbo_window", "cpm", "pre_discount_cpm", "cpv_video_duration",
    "skip_learning_phase", "delivery_mode", "frequency", "frequency_schedule",
    # optimization and attribution
    "optimization_goal", "optimization_event", "secondary_optimization_event", "conversion_id",
    "custom_conversion_id", "pixel_id", "app_id", "app_type", "app_download_url", "app_config",
    "package", "conversion_window", "click_attribution_window", "view_attribution_window",
    "engaged_view_attribution_window", "attribution_event_count", "statistic_type",
    "next_day_retention", "deep_funnel_optimization_status", "deep_funnel_event_source",
    "deep_funnel_event_source_id", "deep_funnel_optimization_event", "message_event_set_id",
    "messaging_app_type", "messaging_app_account_id", "phone_number", "phone_region_code",
    "phone_region_calling_code",
    # promotion and placements
    "promotion_type", "promotion_target_type", "promotion_website_type", "placement_type",
    "placements", "tiktok_subplacements", "search_result_enabled", "automated_keywords_enabled",
    "search_keywords", "keywords", "inventory_filter_enabled", "brand_safety_type",
    "brand_safety_partner", "vertical_sensitivity_id", "blocked_pangle_app_ids",
    "included_pangle_audience_package_ids", "excluded_pangle_audience_package_ids",
    "comment_disabled", "share_disabled", "video_download_disabled", "creative_material_mode",
    "identity_id", "identity_type", "identity_authorized_bc_id", "store_id",
    "store_authorized_bc_id", "catalog_id", "catalog_authorized_bc_id", "product_set_id",
    "product_source", "shopping_ads_type", "shopping_ads_retargeting_type",
    "shopping_ads_retargeting_custom_audience_relation", "feed_type", "category_id",
    "adgroup_app_profile_page_state", "adgroup_app_profile_page_type", "minis_id",
    "is_lhf_compliance", "is_hfss",
    # targeting
    "audience_type", "audience_ids", "excluded_audience_ids", "audience_rule", "saved_audience_id",
    "smart_audience_enabled", "smart_interest_behavior_enabled", "auto_targeting_enabled",
    "targeting_expansion", "location_ids", "zipcode_ids", "languages", "gender", "age_groups",
    "spending_power", "household_income", "interest_category_ids", "interest_keyword_ids",
    "purchase_intention_keyword_ids", "actions", "included_custom_actions",
    "excluded_custom_actions", "category_exclusion_ids", "contextual_tag_ids",
    "operating_systems", "min_android_version", "min_ios_version", "ios14_targeting",
    "ios14_quota_type", "device_model_ids", "device_price_ranges", "network_types",
    "carrier_ids", "isp_ids",
    # reach and frequency, split tests
    "rf_purchased_type", "purchased_impression", "purchased_reach", "rf_estimated_cpr",
    "rf_estimated_frequency", "predict_impression", "topview_reach_range", "split_test_group_id",
    "split_test_status",
]

AD_FIELDS = [
    "advertiser_id", "campaign_id", "campaign_name", "adgroup_id", "adgroup_name", "ad_id",
    "ad_name", "smart_plus_ad_id", "campaign_automation_type", "operation_status",
    "secondary_status", "is_new_structure", "is_aco", "create_time", "modify_time",
    # creative
    "ad_format", "creative_type", "ad_text", "ad_texts", "video_id", "image_ids", "image_mode",
    "carousel_image_index", "carousel_image_labels", "music_id", "tiktok_item_id",
    "item_group_ids", "media_title_ids", "playable_url", "card_id", "end_card_cta",
    "call_to_action", "call_to_action_id", "display_name", "avatar_icon_web_uri",
    "profile_image_url", "identity_id", "identity_type", "identity_authorized_bc_id",
    "creative_authorized", "dark_post_status", "branded_content_disabled", "aigc_disclosure_type",
    "auto_disclaimer_types", "disclaimer_type", "disclaimer_text", "disclaimer_clickable_texts",
    "creative_auto_enhancement_strategy_list", "vertical_video_strategy",
    "promotional_music_disabled", "interactive_motion_id", "auto_message_id",
    "item_duet_status", "item_stitch_status", "comment_disabled", "share_disabled",
    "video_download_disabled",
    # destination
    "landing_page_url", "landing_page_urls", "page_id", "cpp_url", "tiktok_page_category",
    "deeplink", "deeplink_type", "deeplink_format_type", "deeplink_utm_params", "utm_params",
    "fallback_type", "dynamic_destination", "dynamic_format", "domain", "app_name",
    "phone_number", "phone_region_code", "phone_region_calling_code",
    # catalog and shopping
    "catalog_id", "product_set_id", "product_specific_type", "sku_ids", "product_info",
    "product_display_field_list", "showcase_products", "shopping_ads_video_package_id",
    "shopping_ads_deeplink_type", "shopping_ads_fallback_type", "vehicle_ids", "hotel_ids",
    "flight_ids", "destination_ids", "home_listing_ids",
    # tracking
    "optimization_event", "tracking_pixel_id", "tracking_app_id", "tracking_offline_event_set_ids",
    "tracking_message_event_set_id", "ad_ref_pixel_id", "impression_tracking_url",
    "click_tracking_url", "video_view_tracking_url", "viewability_postbid_partner",
    "viewability_vast_url", "brand_safety_postbid_partner", "brand_safety_vast_url",
    "vast_moat_enabled",
]

# Fields that are not text. Every other field is a string, or an array or object loaded as JSON.
BOOLEAN_FIELDS = {
    "budget_optimize_on", "is_new_structure", "is_smart_performance_campaign",
    "is_search_campaign", "is_advanced_dedicated_campaign", "rta_bid_enabled",
    "rta_product_selection_enabled", "disable_skan_campaign", "catalog_enabled",
    "skip_learning_phase", "search_result_enabled", "automated_keywords_enabled",
    "inventory_filter_enabled", "comment_disabled", "share_disabled", "video_download_disabled",
    "is_lhf_compliance", "is_hfss", "smart_audience_enabled", "smart_interest_behavior_enabled",
    "auto_targeting_enabled", "is_aco", "creative_authorized", "branded_content_disabled",
    "promotional_music_disabled", "vast_moat_enabled", "company_name_editable",
}
NUMBER_FIELDS = {
    "budget", "roas_bid", "scheduled_budget", "pre_discount_budget", "discount_amount",
    "discount_percentage", "bid_price", "conversion_bid_price", "deep_cpa_bid", "cpm",
    "pre_discount_cpm", "next_day_retention", "rf_estimated_cpr", "rf_estimated_frequency",
}
INTEGER_FIELDS = {
    "frequency", "frequency_schedule", "purchased_impression", "purchased_reach",
    "predict_impression", "carousel_image_index",
}
DATETIME_FIELDS = {"create_time", "modify_time"}


def field_type(name: str) -> th.JSONTypeHelper:
    if name in BOOLEAN_FIELDS:
        return th.BooleanType
    if name in NUMBER_FIELDS:
        return th.NumberType
    if name in INTEGER_FIELDS:
        return th.IntegerType
    if name in DATETIME_FIELDS:
        return th.DateTimeType
    return th.StringType


def with_fields(schema: Dict, fields: Iterable[str]) -> Dict:
    """The stream's schema plus every field it does not have yet. Its own properties (names
    TikTok's v1.2 API used, kept so no column goes away) are left as they are."""
    properties = dict(schema["properties"])
    for name in fields:
        if name not in properties:
            properties[name] = th.Property(name, field_type(name)).to_dict()[name]
    return {**schema, "properties": properties}


# Report metrics TikTok sends as text. Counts are integers (the metrics Fivetran's TikTok Ads tables
# type INTEGER in every table they appear in); every other metric (spend, costs, rates, values,
# ROAS) is a number. "-" (TikTok: no value, e.g. an onsite metric for a web campaign) is null.
INTEGER_METRICS = frozenset({
    "add_to_wishlist", "anchor_clicks", "app_event_add_to_cart", "checkout", "clicks",
    "clicks_on_hashtag_challenge", "clicks_on_music_disc", "comments", "complete_payment",
    "conversion", "cta_app_install", "cta_conversion", "cta_purchase", "cta_registration",
    "download_start", "duet_clicks", "engaged_view_through_conversions", "engagements",
    "evta_purchase", "evta_registration", "follows", "impressions", "initiate_checkout",
    "ix_video_views", "ix_video_views_p100", "ix_video_views_p25", "ix_video_views_p50",
    "ix_video_views_p75", "likes", "on_web_add_to_wishlist", "on_web_subscribe",
    "onsite_on_web_cart", "onsite_on_web_detail", "page_event_search", "paid_engaged_view",
    "paid_engagement_engaged_view", "product_details_page_browse", "profile_visits", "purchase",
    "reach", "real_time_conversion", "real_time_result", "registration", "result", "sales_lead",
    "shares", "skan_conversion", "skan_sales_lead", "skan_total_sales_lead",
    "sound_usage_clicks", "stitch_clicks", "total_add_to_wishlist",
    "total_app_event_add_to_cart", "total_checkout", "total_landing_page_view",
    "total_pageview", "total_purchase", "total_registration", "total_sales_lead",
    "total_view_content", "tt_playlist_visit", "user_registration", "video_play_actions",
    "video_views_p100", "video_views_p25", "video_views_p50", "video_views_p75",
    "video_watched_2s", "video_watched_6s", "view_content", "vta_app_install", "vta_conversion",
    "vta_purchase", "vta_registration", "web_event_add_to_cart",
})


def metric_property(name: str):
    """The schema property for one report metric: integer for counts, number otherwise."""
    from singer_sdk import typing as th

    return th.Property(name, th.IntegerType if name in INTEGER_METRICS else th.NumberType)


def metric_value(value, integer: bool):
    """A metric as TikTok sends it ("12", "3.45", "-", "") as a number, or None."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        number = value
    else:
        text = str(value).strip()
        if text in ("", "-"):
            return None
        number = float(text)
    if integer and float(number).is_integer():
        return int(number)
    return float(number)
