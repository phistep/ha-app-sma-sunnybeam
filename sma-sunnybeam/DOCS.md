# SMA Sunnybeam

To learn more about the SMA Sunny Beam, refer to the [User Manual](https://files.sma.de/downloads/BeamBT11-BA-BEN112713.pdf).

## Prerequisites

The Sunny Beam must be connected to the Home Assistant server via USB.


## Usage

Under _Config_ > _Apps_ > _SMA Sunny Beam (MQTT)_, press _Start_ to run the app. Now under _Config_ > _Connectivity_ > _MQTT_ > _Devices_ you should see the `SMA Sunny Beam`.

It exposes three sensors:
- `sensor.sma_sunny_beam_total_energy`: Total energy produced over the lifetime that should be displayed in `MWh`
- `sensor.sensor.sma_sunny_beam_energy_today`: Total energy produced today that should be displayed in `kWh`
- `sensor.sensor.sma_sunny_beam_power_ac`: Current AC power that should be displayed in `W`.


## Options

- **Log Level**: How much detail to write to the log:
  - `INFO` for basic messages
  - `DEBUG` for detailed USB communication logs
- **Interval**: Time between individual measurements in seconds. Defaults to `60.0`
