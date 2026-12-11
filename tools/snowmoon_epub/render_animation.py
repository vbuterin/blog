from io import BytesIO
import re

from PIL import Image
from playwright.sync_api import sync_playwright


def render_animation(source, output, chrome_executable=None):
    svg, = [
        svg for svg in re.findall(r"<svg\b.*?</svg>", source, flags=re.DOTALL)
        if "<animate " in svg
    ]
    intervals = {
        float(time) for times in re.findall(r'keyTimes="([^"]+)"', svg) for time in times.split(";")
    }
    key_times = sorted(intervals | {1.0})
    run_time = 11.0

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=chrome_executable, headless=True)
        page = browser.new_page(viewport={"width": 384, "height": 256})
        page.set_content('<!doctype html><style>body{margin:0}svg{display:block}</style>' + svg)
        image = page.locator("svg")
        image.evaluate("(svg) => svg.pauseAnimations()")
        frames = []
        durations = []
        for start, end in zip(key_times, key_times[1:]):
            image.evaluate("(svg, time) => svg.setCurrentTime(time)", run_time * (start + end) / 2)
            screenshot = page.screenshot()
            frames.append(Image.open(BytesIO(screenshot)).convert("RGB"))
            durations.append(10 * (round(end * run_time * 100) - round(start * run_time * 100)))
        browser.close()

    frames[0].save(
        output,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    with Image.open(output) as gif:
        total = 0
        for index in range(gif.n_frames):
            gif.seek(index)
            total += gif.info["duration"]
        if total != 11000 or gif.n_frames <= 30:
            raise ValueError(f"Unexpected Chapter 4 animation: {gif.n_frames} frames over {total} ms")
