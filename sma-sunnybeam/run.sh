#!/command/with-contenv bashio

bashio::log.info "Starting SMA Sunny Beam"

args=()
if bashio::config.true 'verbose'; then args+=(--verbose); fi
if bashio::config.true 'today'; then args+=(--today); fi
if bashio::config.true 'month'; then args+=(--month); fi

exec uv tool run --from sma-sunnybeam \
    sunnybeam "${args[@]}"
