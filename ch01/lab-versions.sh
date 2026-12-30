#!/usr/bin/env bash
# lab-versions.sh: print the versions that a measurement depends on.
echo "date:    $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "host:    $(hostname)"
echo "os:      $(. /etc/os-release && echo "$PRETTY_NAME")"
if [ -r /etc/dgx-release ]; then
  grep -E '^DGX_(SWBUILD|OTA)_VERSION' /etc/dgx-release \
    | tail -n 1 | sed 's/^/dgx-os:  /'
fi
echo "kernel:  $(uname -r) ($(uname -m))"
if command -v nvidia-smi >/dev/null 2>&1; then
  nvidia-smi --query-gpu=index,name,driver_version --format=csv,noheader \
    | sed 's/^/gpu:     /'
fi
nvcc_bin=$(command -v nvcc || echo /usr/local/cuda/bin/nvcc)
if [ -x "$nvcc_bin" ]; then
  echo "cuda:    $("$nvcc_bin" --version | grep -o 'release.*')"
fi
if command -v docker >/dev/null 2>&1; then
  echo "docker:  $(docker --version)"
fi
if command -v ollama >/dev/null 2>&1; then
  ollama --version | sed 's/^/ollama:  /'
fi
