#!/command/with-contenv bashio

bashio::log.info "Starting SMA Sunny Beam (MQTT)"

export MQTT_HOST="$(bashio::services mqtt host)"
export MQTT_PORT="$(bashio::services mqtt port)"
export MQTT_USERNAME="$(bashio::services mqtt username)"
export MQTT_PASSWORD="$(bashio::services mqtt password)"

exec uv run --script /app/publisher.py
