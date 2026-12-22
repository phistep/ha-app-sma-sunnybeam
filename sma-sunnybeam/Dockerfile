FROM ghcr.io/home-assistant/base:3.24

RUN apk add --no-cache \
    python3 \
    libusb \
    libusb-dev \
    gcc \
    musl-dev \
    uv \
    git

COPY publisher.py /app/
RUN uv tool install git+https://github.com/phistep/sma-sunnybeam.git

COPY run.sh /
RUN chmod a+x /run.sh

CMD ["/run.sh"]
