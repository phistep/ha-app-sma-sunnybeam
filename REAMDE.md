# Home Assistant App for SMA Sunnybeam

Read SMA Sunny Beam solar monitoring data over USB


## Manual
### Installation

1. [Get access to the local apps folder](https://contributors.home-assistant.io/apps/first-app/#1-get-access-to-the-local-apps-folder)
2. Upload `sma-sunnybeam` to `/local_apps`. When using SSH, configer host `homeassistant` in `~/.ssh/config` and use `./upload.sh`

### Usage

Under _Config_ > _Apps_ > _SMA Sunny Beam_, press _Start_ to run the app, then switch to the _Log_ tab and check the reading 

```
[16:07:48] INFO: Starting SMA Sunny Beam
Dev #5: 1587 - 002D - SMA Technologie AG
Serial Number: 00021181
pac: 0.00 W
e-today: 1.79 kWh
e-total: 86826.95 kWh
```

The app will stop afterwards. Just start the app again to get a new reading.

## MQTT Publisher
1. [Get access to the local apps folder](https://contributors.home-assistant.io/apps/first-app/#1-get-access-to-the-local-apps-folder)
2. Upload `sma-sunnybeam-mqtt` to `/local_apps`. When using SSH, configer host `homeassistant` in `~/.ssh/config` and use `./upload.sh`

### Usage
Under _Config_ > _Apps_ > _SMA Sunny Beam (MQTT)_, press _Start_ to run the app. Now under _Config_ > _Connectivity_ > _MQTT_ > _Devices_ you should see the `SMA Sunny Beam`.

It exposes three sensors:
- `sensor.sma_sunny_beam_total_energy`: Total energy produced over the lifetime that should be displayed in `MWh`
- `sensor.sensor.sma_sunny_beam_energy_today`: Total energy produced today that should be displayed in `kWh`
- `sensor.sensor.sma_sunny_beam_power`: Current AC power that should be displayed in `W`.


## References

The SMA logo is retrieved from [_Wikimedia Commons_](https://commons.wikimedia.org/wiki/File:Logo_SMA.svg).

The MQTT logo from [`MQTT.org`](https://mqtt.org/assets/downloads/mqtt-ver.png).

They are rendered according to [_Presentation Guide_](https://contributors.home-assistant.io/apps/guides/presentation/#icon-and-logo).
