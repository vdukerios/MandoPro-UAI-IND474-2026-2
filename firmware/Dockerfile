FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends git cmake ninja-build build-essential gcc-arm-none-eabi libnewlib-arm-none-eabi libstdc++-arm-none-eabi-newlib python3 python3-venv python3-pip nodejs npm ca-certificates && rm -rf /var/lib/apt/lists/*
RUN git clone --depth 1 --branch 2.3.1 https://github.com/raspberrypi/pico-sdk /pico-sdk && cd /pico-sdk && git submodule update --init --depth 1
