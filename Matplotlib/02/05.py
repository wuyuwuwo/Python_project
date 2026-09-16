from matplotlib import font_manager

fonts = sorted({
    font.name
    for font in font_manager.fontManager.ttflist
})

for name in fonts:
    if any(word in name.lower() for word in [
        "yahei", "simhei", "noto", "cjk"
    ]):
        print(name)