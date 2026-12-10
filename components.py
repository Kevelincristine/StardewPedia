"""Reusable presentation helpers for Stardew Pedia."""

from html import escape
import logging
from pathlib import Path
import struct
from urllib.error import URLError
from urllib.request import Request, urlopen
import zlib

import streamlit as st

from database import DATABASE_PATH, PROJECT_ROOT


LOGGER = logging.getLogger(__name__)
MAX_IMAGE_BYTES = 5 * 1024 * 1024

STYLES = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Press+Start+2P&display=swap');
:root {
  --cream: #f7f1df;
  --paper: #fffaf0;
  --ink: #383b2d;
  --green: #526b3e;
  --green-dark: #354b32;
  --olive: #87935a;
  --wood: #9c6845;
  --line: #ded4b9;
}
.stApp {
  background:
    radial-gradient(ellipse at 90% 3%, rgba(201, 188, 132, .16), transparent 28rem),
    linear-gradient(180deg, #f8f3e5 0%, #f5efdf 100%);
  color: var(--ink);
  font-family: 'DM Sans', 'Segoe UI', sans-serif;
}
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"] { display: none; }
[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #354b32 0%, #42583a 100%);
  border-right: 4px solid #9c754a;
}
[data-testid="stSidebar"] * { color: #fff9e9; }
[data-testid="stSidebar"] [data-testid="stRadio"] label {
  border-radius: 12px;
  padding: .38rem .55rem;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
  background: rgba(255,255,255,.09);
}
[data-testid="stSidebar"] hr { border-color: rgba(255,255,255,.2); }
h1, h2, h3 {
  color: var(--green-dark);
  letter-spacing: -.025em;
}
h1 { font-weight: 800; }
h2 { font-weight: 750; }
.brand-mark {
  border: 1px solid rgba(255,255,255,.22);
  border-radius: 16px;
  background: rgba(255,255,255,.07);
  margin: .25rem 0 1.4rem;
  padding: 1rem .85rem;
}
.brand-mark .pixel {
  color: #f0d894;
  font: 9px 'Press Start 2P', monospace;
  line-height: 1.8;
}
.brand-mark .brand-name {
  color: #fff8e6;
  font-size: 1.45rem;
  font-weight: 800;
  margin-top: .55rem;
}
.brand-mark .brand-subtitle {
  color: #d7dfca;
  font-size: .82rem;
  margin-top: .15rem;
}
.eyebrow {
  color: var(--wood);
  font-size: .76rem;
  font-weight: 800;
  letter-spacing: .14em;
  margin: .25rem 0 .25rem;
  text-transform: uppercase;
}
.hero-panel {
  background:
    linear-gradient(105deg, rgba(42,65,41,.96), rgba(71,94,55,.94)),
    repeating-linear-gradient(0deg, transparent, transparent 7px, rgba(255,255,255,.025) 8px);
  border: 1px solid #8e7651;
  border-radius: 22px;
  box-shadow: 0 12px 30px rgba(67, 64, 43, .14);
  color: #fff8e8;
  padding: clamp(1.4rem, 4vw, 2.8rem);
}
.hero-panel h1 { color: #fff4d8; margin: .2rem 0 .8rem; }
.hero-panel p { color: #e6ead8; line-height: 1.75; max-width: 46rem; }
.hero-label {
  color: #e3c783;
  font: 9px 'Press Start 2P', monospace;
  line-height: 1.8;
  text-transform: uppercase;
}
.paper-card, [data-testid="stMetric"] {
  background: rgba(255,250,240,.88);
  border: 1px solid var(--line);
  border-radius: 16px;
  box-shadow: 0 5px 16px rgba(67, 64, 43, .055);
}
.paper-card { padding: 1.1rem 1.2rem; }
[data-testid="stMetric"] { padding: .85rem 1rem; }
[data-testid="stMetricLabel"] { color: #6b7058; }
[data-testid="stMetricValue"] { color: var(--green-dark); }
[data-testid="stImage"] img {
  border: 1px solid #d5c7a6;
  border-radius: 14px;
  image-rendering: auto;
}
.season-image img { image-rendering: pixelated; }
[data-testid="stButton"] button {
  background: #526b3e;
  border: 1px solid #3e5734;
  border-radius: 11px;
  color: #fff9e9;
  font-weight: 700;
  transition: transform .12s ease, background .12s ease;
}
[data-testid="stButton"] button:hover {
  background: #3e5734;
  border-color: #354b32;
  color: #fff9e9;
  transform: translateY(-1px);
}
[data-testid="stTextInput"] input, [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
  background: #fffdf7;
  border-color: #d8cdb2;
  border-radius: 10px;
}
[data-testid="stDataFrame"] {
  background: #fffaf0;
  border: 1px solid var(--line);
  border-radius: 12px;
}
[data-testid="stAlert"] { border-radius: 12px; }
.small-note { color: #74765f; font-size: .9rem; }
.section-divider { border-top: 1px solid var(--line); margin: 1.25rem 0; }
@media (max-width: 720px) {
  .brand-mark .pixel, .hero-label { font-size: 7px; }
  .hero-panel { border-radius: 16px; }
}
</style>
"""


@st.cache_data(ttl=3600, max_entries=128, show_spinner=False)
def _load_remote_image(url):
    request = Request(url, headers={"User-Agent": "StardewPedia/1.0"})
    try:
        with urlopen(request, timeout=5) as response:
            if not response.headers.get_content_type().startswith("image/"):
                LOGGER.warning("Image URL returned a non-image response: %s", url)
                return None
            image_data = response.read(MAX_IMAGE_BYTES + 1)
            if len(image_data) > MAX_IMAGE_BYTES:
                LOGGER.warning("Image exceeds the size limit: %s", url)
                return None
            return image_data
    except (OSError, TimeoutError, URLError, ValueError) as error:
        LOGGER.warning("Could not load image %s: %s", url, error)
        return None


def _load_local_image(image_path):
    path = Path(image_path)
    candidates = [path] if path.is_absolute() else [
        DATABASE_PATH.parent / path,
        PROJECT_ROOT / path,
    ]
    for candidate in candidates:
        try:
            if candidate.is_file():
                return candidate.read_bytes()
        except OSError as error:
            LOGGER.warning("Could not read local image %s: %s", candidate, error)
    return None


def _placeholder_image():
    width, height = 160, 90
    pixels = bytearray()
    for y in range(height):
        pixels.append(0)
        for x in range(width):
            color = (239, 229, 201)
            back_hill = 51 + ((x // 16 * 3) % 8)
            front_hill = 67 + ((x // 16 * 5) % 6)
            if y >= back_hill:
                color = (168, 177, 119)
            if y >= front_hill:
                color = (113, 134, 90)
            if 128 <= x < 144 and 9 <= y < 25:
                color = (241, 207, 119)
            if 59 <= x < 102 and 50 <= y < 77:
                color = (156, 104, 69)
            if 40 <= y < 51 and abs(x - 80) <= (y - 39) * 2:
                color = (112, 75, 52)
            if 66 <= x < 78 and 57 <= y < 69:
                color = (243, 217, 150)
            if 85 <= x < 96 and 57 <= y < 69:
                color = (243, 217, 150)
            pixels.extend(color)

    def png_chunk(name, data):
        checksum = zlib.crc32(name + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + name + data + struct.pack(">I", checksum)

    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", header)
        + png_chunk(b"IDAT", zlib.compress(pixels))
        + png_chunk(b"IEND", b"")
    )


def render_image(image_path, label, caption=None):
    """Render a database image path, falling back without interrupting the page."""
    image_data = None
    if image_path:
        if image_path.startswith(("http://", "https://")):
            image_data = _load_remote_image(image_path)
        else:
            image_data = _load_local_image(image_path)

    is_fallback = image_data is None
    if is_fallback:
        image_data = _placeholder_image()
    st.image(image_data, caption=caption or label, width="stretch")
    if is_fallback:
        st.caption("Image unavailable; showing the field-guide placeholder.")


def apply_styles():
    st.markdown(STYLES, unsafe_allow_html=True)


def page_heading(eyebrow, title, description):
    st.markdown(f'<p class="eyebrow">{escape(eyebrow)}</p>', unsafe_allow_html=True)
    st.title(title)
    st.markdown(f'<p class="small-note">{escape(description)}</p>', unsafe_allow_html=True)
