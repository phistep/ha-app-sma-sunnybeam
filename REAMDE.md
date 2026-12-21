# Home Assistant App for SMA Sunnybeam

Read SMA Sunny Beam solar monitoring data over USB


## Installation

1. [Get access to the local apps folder](https://contributors.home-assistant.io/apps/first-app/#1-get-access-to-the-local-apps-folder)
2. Upload `sma-sunnybeam` to `/local_apps`. When using SSH, configer host `homeassistant` in `~/.ssh/config` and use `./upload.sh`

## Usage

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


## References

Logo is retrieved from [_Wikimedia Commons_](https://commons.wikimedia.org/wiki/File:Logo_SMA.svg) and rendered according to [_Presentation Guide_](https://contributors.home-assistant.io/apps/guides/presentation/#icon-and-logo)
