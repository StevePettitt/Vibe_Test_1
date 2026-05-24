"""
About Us Dialog
===============
Page Object for the About Us modal (#videoModal).
Triggered by the "About us" link in the navbar.

The modal contains an embedded video.js player streaming from:
  https://hls.demoblaze.com/index.m3u8

Fields confirmed from scraped HTML:
  <div id="example-video" class="video-js ...">
  <button class="vjs-big-play-button">Play Video</button>
  <button type="button" class="btn btn-secondary" data-dismiss="modal">Close</button>
"""

from playwright.sync_api import Page
from pages.base_page import BasePage


class AboutDialog(BasePage):
    # ------------------------------------------------------------------
    # Selectors
    # ------------------------------------------------------------------

    MODAL           = "#videoModal"
    MODAL_OPEN      = "#videoModal.show"
    VIDEO_PLAYER    = "#example-video"
    PLAY_BUTTON     = ".vjs-big-play-button"
    CLOSE_BUTTON    = "#videoModal .btn-secondary"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ------------------------------------------------------------------
    # Dialog lifecycle
    # ------------------------------------------------------------------

    def wait_for_open(self, timeout: int = 8_000) -> None:
        self.wait_for_visible(self.MODAL_OPEN, timeout=timeout)

    def close(self) -> None:
        self.page.locator(self.CLOSE_BUTTON).click()
        self.wait_for_hidden(self.MODAL_OPEN)

    # ------------------------------------------------------------------
    # Video player helpers
    # ------------------------------------------------------------------

    def is_video_player_visible(self) -> bool:
        return self.page.locator(self.VIDEO_PLAYER).is_visible()

    def click_play(self) -> None:
        self.page.locator(self.PLAY_BUTTON).click()
