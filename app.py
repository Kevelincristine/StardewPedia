"""Streamlit entry point for Stardew Pedia."""

import pandas as pd
import streamlit as st

from components import apply_styles, page_heading, render_image
from database import (
    DATABASE_PATH,
    get_character_gifts,
    get_character_relationships,
    get_characters,
    get_crops,
    get_counts,
    get_events,
    get_gift_preferences,
    get_gift_preferences_for_gift,
    get_gifts,
    get_location_characters,
    get_locations,
    get_seasons,
)


PAGES = [
    "Home",
    "Characters",
    "Gifts",
    "Crops",
    "Locations",
    "Seasons",
    "Events",
]
PAGE_ICONS = {
    "Home": "🏡",
    "Characters": "🧑‍🌾",
    "Gifts": "🎁",
    "Crops": "🌱",
    "Locations": "🗺️",
    "Seasons": "🍂",
    "Events": "🎪",
}
PREFERENCE_LABELS = {
    "loves": "Loves",
    "likes": "Likes",
    "dislikes": "Dislikes",
    "hates": "Hates",
}
PREFERENCE_OPTIONS = {
    "All preferences": "",
    "Loves": "loves",
    "Likes": "likes",
    "Dislikes": "dislikes",
    "Hates": "hates",
}

st.set_page_config(
    page_title="Stardew Pedia · Pelican Town Field Guide",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_styles()

if not DATABASE_PATH.is_file():
    st.error(f"The project database was not found at {DATABASE_PATH}.")
    st.stop()


def _birthday(character):
    if character["birthday_season"] and character["birthday_day"]:
        return f"{character['birthday_season']} {character['birthday_day']}"
    return "Not recorded"


def _records_frame(records, columns):
    return pd.DataFrame(
        [{label: record[key] for label, key in columns.items()} for record in records]
    )


def _navigate_to(page):
    st.session_state["active_page"] = page


def _show_sidebar():
    with st.sidebar:
        st.markdown(
            """
            <div class="brand-mark">
              <div class="pixel">A field guide to the valley</div>
              <div class="brand-name">🌱 Stardew Pedia</div>
              <div class="brand-subtitle">A little knowledge goes a long way.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.radio(
            "Explore the encyclopedia",
            PAGES,
            format_func=lambda page: f"{PAGE_ICONS[page]}  {page}",
            key="active_page",
            label_visibility="collapsed",
        )
        st.divider()
        st.caption("A cozy guide, grown from the Stardew Pedia database.")
    return st.session_state["active_page"]


def render_home():
    counts = get_counts()
    seasons = get_seasons()
    st.markdown(
        """
        <section class="hero-panel">
          <div class="hero-label">A field guide for Pelican Town & beyond</div>
          <h1>Welcome to Stardew Pedia</h1>
          <p>Keep the valley close at hand. Meet the neighbors, plan your crops,
             remember birthdays, and find the right gift — all from one cozy,
             searchable encyclopedia.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.write("")

    stat_columns = st.columns(4)
    for column, label, key in zip(
        stat_columns,
        ["Characters", "Crops", "Locations", "Events"],
        ["characters", "crops", "locations", "events"],
    ):
        column.metric(label, counts[key])

    st.write("")
    left, right = st.columns([1.5, 1], gap="large")
    with left:
        st.subheader("Choose your next stop")
        st.markdown(
            '<p class="small-note">Every entry below is read directly from the project database.</p>',
            unsafe_allow_html=True,
        )
        descriptions = {
            "Characters": "Find a neighbor, their birthday, and the gifts they love.",
            "Gifts": "Look up gifts and see how the valley's residents feel about them.",
            "Crops": "Compare growth times and the seasons for planting.",
            "Locations": "Explore familiar places and the people who live there.",
            "Seasons": "Browse each season's crops, birthdays, and festivals.",
            "Events": "Keep track of festival dates throughout the year.",
        }
        category_names = list(descriptions)
        for start in range(0, len(category_names), 2):
            columns = st.columns(2)
            for column, name in zip(columns, category_names[start : start + 2]):
                with column:
                    st.markdown(
                        f'<div class="paper-card"><strong>{PAGE_ICONS[name]} {name}</strong>'
                        f'<p class="small-note">{descriptions[name]}</p></div>',
                        unsafe_allow_html=True,
                    )
                    st.button(
                        f"Explore {name.lower()} →",
                        key=f"home_{name}",
                        on_click=_navigate_to,
                        args=(name,),
                    )
    with right:
        spring = next((season for season in seasons if season["name"] == "Spring"), None)
        st.subheader("A new season, a fresh start")
        if spring:
            render_image(spring["image_path"], spring["name"], "Spring · Pelican Town")
        else:
            st.info("No season records are available yet.")
        st.markdown(
            '<div class="paper-card"><strong>🌼 Make yourself at home</strong>'
            '<p class="small-note">Use the field guide to look up real records from the existing database.</p></div>',
            unsafe_allow_html=True,
        )


def render_characters():
    page_heading(
        "Neighbors & stories",
        "Characters",
        "Search the residents of the valley and open a profile for birthdays, gifts, and relationships.",
    )
    seasons = get_seasons()
    locations = get_locations()
    with st.container(border=True):
        controls = st.columns([1.4, 1, 1, 1])
        search = controls[0].text_input("Search by name", placeholder="Try Abigail")
        season = controls[1].selectbox(
            "Birthday season", ["All seasons"] + [row["name"] for row in seasons]
        )
        location = controls[2].selectbox(
            "Location", ["All locations"] + [row["name"] for row in locations]
        )
        marital_filter = controls[3].selectbox(
            "Marriageable",
            ["Everyone", "Marriageable", "Not marriageable"],
        )
    marriageable = {
        "Everyone": None,
        "Marriageable": True,
        "Not marriageable": False,
    }[marital_filter]
    characters = get_characters(
        search=search,
        season="" if season == "All seasons" else season,
        location="" if location == "All locations" else location,
        marriageable=marriageable,
    )
    st.caption(f"{len(characters)} character(s) match these filters.")
    if not characters:
        st.info("No characters match those filters.")
        return

    st.dataframe(
        _records_frame(
            [
                {
                    **character,
                    "birthday": _birthday(character),
                    "marriageable_label": "Yes" if character["marriageable"] else "No",
                }
                for character in characters
            ],
            {
                "Name": "name",
                "Birthday": "birthday",
                "Location": "location",
                "Marriageable": "marriageable_label",
            },
        ),
        hide_index=True,
        width="stretch",
    )
    options = {character["character_id"]: character["name"] for character in characters}
    selected_id = st.selectbox(
        "Open a character profile",
        list(options),
        format_func=lambda value: options[value],
        key="character_profile",
    )
    selected = next(row for row in characters if row["character_id"] == selected_id)
    st.divider()
    st.subheader(selected["name"])
    image_column, profile_column = st.columns([1, 2], gap="large")
    with image_column:
        render_image(selected["image_path"], selected["name"])
    with profile_column:
        st.write(selected["description"])
        details = st.columns(3)
        details[0].metric("Birthday", _birthday(selected))
        details[1].metric("Home", selected["location"] or "Not recorded")
        details[2].metric(
            "Marriageable", "Yes" if selected["marriageable"] else "No"
        )
    gift_column, relationship_column = st.columns(2, gap="large")
    with gift_column:
        st.markdown("#### 🎁 Gift preferences")
        preferences = get_character_gifts(selected_id)
        if preferences:
            st.dataframe(
                _records_frame(
                    [
                        {
                            **row,
                            "preference": PREFERENCE_LABELS[row["preference_type"]],
                        }
                        for row in preferences
                    ],
                    {"Gift": "gift", "Preference": "preference"},
                ),
                hide_index=True,
                width="stretch",
            )
        else:
            st.caption("No gift preferences are recorded for this character.")
    with relationship_column:
        st.markdown("#### 🧡 Valley connections")
        relationships = get_character_relationships(selected_id)
        if relationships:
            st.dataframe(
                _records_frame(
                    relationships,
                    {
                        "Character": "related_character",
                        "Relationship": "relationship_type",
                    },
                ),
                hide_index=True,
                width="stretch",
            )
        else:
            st.caption("No relationships are recorded for this character.")


def render_gifts():
    page_heading(
        "Thoughtful presents",
        "Gifts",
        "Browse the gift catalog or see the recorded likes and dislikes for any character.",
    )
    characters = get_characters()
    search_column, character_column, preference_column = st.columns([1.4, 1, 1])
    search = search_column.text_input("Find a gift", placeholder="Search by name")
    selected_character = character_column.selectbox(
        "Character",
        characters,
        format_func=lambda character: character["name"],
        key="gift_character",
    )
    preference_label = preference_column.selectbox(
        "Preference", list(PREFERENCE_OPTIONS)
    )
    preference_type = PREFERENCE_OPTIONS[preference_label]

    preferences = get_gift_preferences(
        selected_character["character_id"], preference_type, search
    )
    st.subheader(f"What {selected_character['name']} thinks")
    st.caption(f"{len(preferences)} matching preference(s) are recorded.")
    if preferences:
        st.dataframe(
            _records_frame(
                [
                    {
                        **row,
                        "preference": PREFERENCE_LABELS[row["preference_type"]],
                    }
                    for row in preferences
                ],
                {"Gift": "gift", "Preference": "preference"},
            ),
            hide_index=True,
            width="stretch",
        )
    else:
        st.info("No matching preference is recorded for this character.")

    st.divider()
    st.subheader("Gift catalog")
    gifts = get_gifts(search)
    st.caption(
        f"{len(gifts)} gift(s) found. The database contains no gift images, "
        "so this catalog is intentionally text-only."
    )
    if not gifts:
        st.info("No gifts match that search.")
        return
    st.dataframe(
        _records_frame(gifts, {"Gift": "name"}),
        hide_index=True,
        width="stretch",
        height=360,
    )
    gift_options = {gift["gift_id"]: gift["name"] for gift in gifts}
    selected_gift_id = st.selectbox(
        "Discover who likes a gift",
        list(gift_options),
        format_func=lambda value: gift_options[value],
        key="gift_lookup",
    )
    gift_preferences = get_gift_preferences_for_gift(selected_gift_id)
    if gift_preferences:
        st.dataframe(
            _records_frame(
                [
                    {
                        **row,
                        "preference": PREFERENCE_LABELS[row["preference_type"]],
                    }
                    for row in gift_preferences
                ],
                {"Character": "character", "Preference": "preference"},
            ),
            hide_index=True,
            width="stretch",
        )
    else:
        st.caption("No character preferences for this gift are recorded.")


def render_crops():
    page_heading(
        "Plan the farm",
        "Crops",
        "Find a crop, check its recorded growing seasons, and compare growth times.",
    )
    seasons = get_seasons()
    search_column, season_column = st.columns([1.5, 1])
    search = search_column.text_input("Search crops", placeholder="Try Blueberry")
    selected_season = season_column.selectbox(
        "Growing season", ["All seasons"] + [row["name"] for row in seasons]
    )
    crops = get_crops(
        search=search,
        season="" if selected_season == "All seasons" else selected_season,
    )
    st.caption(f"{len(crops)} crop(s) found.")
    if not crops:
        st.info("No crops match those filters.")
        return
    st.dataframe(
        _records_frame(
            [
                {
                    **crop,
                    "seasons_label": crop["seasons"] or "No season recorded",
                    "growth_label": f"{crop['growth_days']} days",
                }
                for crop in crops
            ],
            {"Crop": "name", "Growth time": "growth_label", "Season(s)": "seasons_label"},
        ),
        hide_index=True,
        width="stretch",
    )
    options = {crop["crop_id"]: crop["name"] for crop in crops}
    selected_id = st.selectbox(
        "View a crop",
        list(options),
        format_func=lambda value: options[value],
        key="crop_profile",
    )
    crop = next(row for row in crops if row["crop_id"] == selected_id)
    image_column, detail_column = st.columns([1, 2], gap="large")
    with image_column:
        render_image(crop["image_path"], crop["name"])
    with detail_column:
        st.subheader(crop["name"])
        st.metric("Growth time", f"{crop['growth_days']} days")
        st.write("Growing season(s): " + (crop["seasons"] or "No season recorded"))


def render_locations():
    page_heading(
        "Places around the valley",
        "Locations",
        "Explore the places in the database and see which characters are associated with each one.",
    )
    search = st.text_input("Search locations", placeholder="Try the Beach")
    locations = get_locations(search)
    st.caption(f"{len(locations)} location(s) found.")
    if not locations:
        st.info("No locations match that search.")
        return
    st.dataframe(
        _records_frame(locations, {"Location": "name", "Description": "description"}),
        hide_index=True,
        width="stretch",
        height=360,
    )
    options = {row["location_id"]: row["name"] for row in locations}
    selected_id = st.selectbox(
        "Open a location",
        list(options),
        format_func=lambda value: options[value],
        key="location_profile",
    )
    location = next(row for row in locations if row["location_id"] == selected_id)
    image_column, detail_column = st.columns([1, 2], gap="large")
    with image_column:
        render_image(location["image_path"], location["name"])
    with detail_column:
        st.subheader(location["name"])
        st.write(location["description"] or "No description is recorded.")
        residents = get_location_characters(selected_id)
        st.markdown("#### Residents listed here")
        if residents:
            st.write(", ".join(row["name"] for row in residents))
        else:
            st.caption("No characters are linked to this location in the database.")


def render_seasons():
    page_heading(
        "The turning year",
        "Seasons",
        "Each season connects its local artwork to crops, birthdays, and festivals in the database.",
    )
    seasons = get_seasons()
    if not seasons:
        st.info("No season records are available.")
        return
    tabs = st.tabs([season["name"] for season in seasons])
    for tab, season in zip(tabs, seasons):
        with tab:
            st.markdown(f"### {season['name']} in the valley")
            st.markdown('<div class="season-image">', unsafe_allow_html=True)
            render_image(season["image_path"], season["name"])
            st.markdown("</div>", unsafe_allow_html=True)
            crop_rows = get_crops(season=season["name"])
            birthday_rows = get_characters(season=season["name"])
            event_rows = get_events(season=season["name"])
            crop_column, birthday_column, event_column = st.columns(3)
            with crop_column:
                st.markdown("#### 🌱 Crops")
                if crop_rows:
                    st.dataframe(
                        _records_frame(
                            crop_rows,
                            {"Crop": "name", "Growth days": "growth_days"},
                        ),
                        hide_index=True,
                        width="stretch",
                    )
                else:
                    st.caption("No crops are linked to this season.")
            with birthday_column:
                st.markdown("#### 🎂 Birthdays")
                if birthday_rows:
                    st.dataframe(
                        _records_frame(
                            [
                                {
                                    **row,
                                    "birthday": _birthday(row),
                                }
                                for row in birthday_rows
                            ],
                            {"Character": "name", "Day": "birthday"},
                        ),
                        hide_index=True,
                        width="stretch",
                    )
                else:
                    st.caption("No birthdays are recorded for this season.")
            with event_column:
                st.markdown("#### 🎪 Events")
                if event_rows:
                    st.dataframe(
                        _records_frame(
                            [
                                {
                                    **row,
                                    "date": f"Day {row['day_of_season']}",
                                }
                                for row in event_rows
                            ],
                            {"Event": "name", "Date": "date"},
                        ),
                        hide_index=True,
                        width="stretch",
                    )
                else:
                    st.caption("No events are recorded for this season.")


def render_events():
    page_heading(
        "Mark your calendar",
        "Events",
        "Browse the festival calendar and open an event for its available image.",
    )
    seasons = get_seasons()
    selected_season = st.selectbox(
        "Filter by season",
        ["All seasons"] + [row["name"] for row in seasons],
    )
    events = get_events("" if selected_season == "All seasons" else selected_season)
    st.caption(f"{len(events)} event date(s) found.")
    if not events:
        st.info("No events are recorded for this filter.")
        return
    st.dataframe(
        _records_frame(
            [
                {**event, "day": f"Day {event['day_of_season']}"}
                for event in events
            ],
            {"Season": "season", "Day": "day", "Event": "name"},
        ),
        hide_index=True,
        width="stretch",
    )
    options = {event["event_id"]: event for event in events}
    selected_id = st.selectbox(
        "Open an event",
        list(options),
        format_func=lambda value: (
            f"{options[value]['season']} {options[value]['day_of_season']} · "
            f"{options[value]['name']}"
        ),
        key="event_profile",
    )
    event = options[selected_id]
    image_column, detail_column = st.columns([1, 2], gap="large")
    with image_column:
        render_image(event["image_path"], event["name"])
    with detail_column:
        st.subheader(event["name"])
        st.write(f"{event['season']} · Day {event['day_of_season']}")


def main():
    page = _show_sidebar()
    renderers = {
        "Home": render_home,
        "Characters": render_characters,
        "Gifts": render_gifts,
        "Crops": render_crops,
        "Locations": render_locations,
        "Seasons": render_seasons,
        "Events": render_events,
    }
    renderers[page]()


if __name__ == "__main__":
    main()
