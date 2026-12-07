def preset(mode, source_channels):
    channels = source_channels
    bitrate = 192
    if mode == "Compact":
        channels = 1
        bitrate = 80
    return {"channels": channels, "kbps": bitrate}
