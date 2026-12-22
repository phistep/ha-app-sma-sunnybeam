# Home Assistant App for SMA Sunnybeam

![SMA Sunny Beam](https://raw.githubusercontent.com/phistep/ha-app-sma-sunnybeam/refs/tags/1.0.1/sma-sunnybeam/sunnybeam.jpg)

Read SMA Sunny Beam solar monitoring data over USB and publish via MQTT. 

It exposes three sensors:
- `sensor.sma_sunny_beam_total_energy`: Total energy produced over the lifetime.
- `sensor.sensor.sma_sunny_beam_energy_today`: Total energy produced today .
- `sensor.sensor.sma_sunny_beam_power_ac`: Current AC power.


## Installation
1. [Get access to the local apps folder](https://contributors.home-assistant.io/apps/first-app/#1-get-access-to-the-local-apps-folder)
2. Upload `sma-sunnybeam-mqtt` to `/local_apps`. When using SSH, configer host `homeassistant` in `~/.ssh/config` and use `./upload.sh`



## References

Based on [`phistep/sma-sunnybeam`](https://github.com/phistep/sma-sunnybeam).

The SMA logo is retrieved from [_Wikimedia Commons_](https://commons.wikimedia.org/wiki/File:Logo_SMA.svg) and is rendered according to [_Presentation Guide_](https://contributors.home-assistant.io/apps/guides/presentation/#icon-and-logo).

The Sunny Beam depiction was extracted from the [User Manual](https://files.sma.de/downloads/BeamBT11-BA-BEN112713.pdf)
