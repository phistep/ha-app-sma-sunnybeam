# Home Assistant App for SMA Sunnybeam

Read SMA Sunny Beam solar monitoring data over USB


## Installation
1. [Get access to the local apps folder](https://contributors.home-assistant.io/apps/first-app/#1-get-access-to-the-local-apps-folder)
2. Upload `sma-sunnybeam-mqtt` to `/local_apps`. When using SSH, configer host `homeassistant` in `~/.ssh/config` and use `./upload.sh`

## Usage
Under _Config_ > _Apps_ > _SMA Sunny Beam (MQTT)_, press _Start_ to run the app. Now under _Config_ > _Connectivity_ > _MQTT_ > _Devices_ you should see the `SMA Sunny Beam`.

It exposes three sensors:
- `sensor.sma_sunny_beam_total_energy`: Total energy produced over the lifetime that should be displayed in `MWh`
- `sensor.sensor.sma_sunny_beam_energy_today`: Total energy produced today that should be displayed in `kWh`
- `sensor.sensor.sma_sunny_beam_power`: Current AC power that should be displayed in `W`.


## References

The SMA logo is retrieved from [_Wikimedia Commons_](https://commons.wikimedia.org/wiki/File:Logo_SMA.svg) and is rendered according to [_Presentation Guide_](https://contributors.home-assistant.io/apps/guides/presentation/#icon-and-logo).
