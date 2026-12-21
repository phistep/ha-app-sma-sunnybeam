#!/command/with-contenv bashio

bashio::log.info "Starting SMA Sunny Beam"

exec uv tool run --from sma-sunnybeam sunnybeam
