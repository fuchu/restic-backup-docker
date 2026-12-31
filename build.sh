#!/bin/sh

docker build --rm \
  --build-arg "RESTIC_VERSION=${RESTIC_VERSION:-0.18.0}" \
  --build-arg "IMAGE_PREFIX=${IMAGE_PREFIX:-docker.io/}" \
  -t restic-backup .
