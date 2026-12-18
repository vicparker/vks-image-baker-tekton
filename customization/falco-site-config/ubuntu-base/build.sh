#!/bin/sh
# Build the Ubuntu base image and push it to the registry on the build host. Run it ON the build host (as a user in the docker group):
#   sh falco-site-config/ubuntu-base/build.sh 24.04-falco-3
# It needs two folders of the project, laid out as in the repository: falco-site-config/ubuntu-base/ and files/kernel-tuning/.
# The Image Baker pulls localhost:5000/ubuntu-falco-base:<tag>. Start the registry once with:
#   docker run -d --name local-registry --restart unless-stopped -p 127.0.0.1:5000:5000 registry:2
set -eu
TAG="${1:?usage: build.sh <tag>}"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
docker build -f "$ROOT/falco-site-config/ubuntu-base/Dockerfile" -t "localhost:5000/ubuntu-falco-base:$TAG" "$ROOT"
docker push "localhost:5000/ubuntu-falco-base:$TAG"
docker run --rm "localhost:5000/ubuntu-falco-base:$TAG" sh -c 'command -v apt-get; cat /usr/lib/systemd/system/falco-modern-bpf.service.d/10-after-containerd.conf /etc/sysctl.d/99-vks-kernel-tuning.conf /etc/modules-load.d/99-vks-kernel-modules.conf /usr/lib/systemd/system/vks-sysctl-apply.service'
